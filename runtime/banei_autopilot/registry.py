"""ばんえい版 改善の仕組み（Owner 2026-11-21 22:43「絶えず改善しなさい／改善する仕組みを作りなさい」、自動昇格を承認）。

情報→点数の変換、指数の式、合成、券面の規則を「設定（config）」として持ち、本番（production）と影の候補式（candidates）を
同じ未知のレースで並べて比べ続ける。状態は KM_BAN_OUT/challenger_registry.json（データブランチ）に保存し、毎日の反省会の後に
step() が次を行う。

1. 昇格: 候補が本番より良いと「事前に決めた条件」（PROMOTE）を満たしたら、自動で本番に切り替える（版を1つ上げる）。
   切り替えた直前の本番は 'PREV' として影で走らせ続ける。
2. 戻す: 昇格後、PREV が新しい本番に同じ条件で勝ったら、自動で元に戻す。
3. 引退: RETIRE_AT レースを過ぎても昇格条件を満たさない候補は RETIRED（記録は残す）。
4. 新しい候補: 影の候補が MAX_ACTIVE 未満になったら、本番の設定の「近傍」（NEIGHBORS）から未試行のものを自動登録する。
   P1仮説から作る候補は毎晩の作業が add() で登録する。
統計: 勝ち馬の評価順位の差（候補−本番、小さいほど良い）を対にして、ブートストラップ（seed固定）の片側信頼区間で判定。
同時に走る候補数で有意水準を割る（Bonferroni）。結果を見てから条件を変えない（PROMOTE は登録日つきで固定）。
"""
import copy
import json
import random
from datetime import datetime, timedelta, timezone
from pathlib import Path
from statistics import mean

import challengers

JST = timezone(timedelta(hours=9))
PROMOTE = {'registered_at': '2026-11-21T22:50+09:00',
           'min_races': 100,                 # 少なくともこのレース数（同じ本番のもとで）
           'alpha': 0.05,                    # 片側・候補数で割る
           'rank_metric': 'winner_win_rank',  # 勝ち馬の評価順位（小さいほど良い）
           'top3_tol': 0.05,                 # 3着内馬の複順位5位内の平均が本番より 0.05 以上悪くない
           'pfs_ex_top1_tol': 5.0,           # 最高1本を除いた回収率が本番より 5 ポイント以上悪くない
           'boot': 2000}
# Owner 2026-12-07 決定8: 昇格条件「2場以上」の読み替え。ばんえいは帯広1場なので「2場以上」は満たせず、これまでは
# PROMOTE の 100R 条件だけで運用していた。これを「2開催期間以上 かつ 水分帯2つ以上」と読み替え、PROMOTE の条件に加える
# （PROMOTE の登録済みの数値 min_races 100 等は変えない。この追加条件は別の定数として登録日つきで固定）。
# - 開催期間＝楽天の開催コード（queue.json の meeting、例 2026112103041701）の場コード 03 の後の4桁（'0417'＝第17回）。
#   同じ開催回の日（例 11/21〜23・11/28〜30＝0417、12/04〜06＝0418）を1つの開催期間と数える。暦の月ではない。
# - 水分帯＝engine.moisture_band（DRY ≤1.5%・MID <2.6%・WET ≥2.6%）。UNKNOWN（水分なし）は数えない。
# 数えるのは、昇格の比較に入った（_pairs を通った）レースの開催期間と水分帯だけ。
PROMOTE_SPREAD = {'registered_at': '2026-12-07T10:00:00+09:00', 'decided': 'Owner 2026-12-07 決定8',
                  'reads': '2場以上', 'min_meetings': 2, 'min_moisture_bands': 2,
                  'meeting': 'queue.meeting[10:14]（楽天の開催コードの開催回）', 'moisture_band': 'engine.moisture_band（UNKNOWN 除く）'}
# 昇格前の本番（PREV、guard_of）を元に戻す「資金の安全弁」（ChatGPT 司令部 2026-12-14：PREV は昇格と同じ条件＝勝ち馬の
# 順位の改善でしか戻れず、回収で大きく上回っても戻らない）。昇格は勝ち馬の順位（ばらつきの小さい物差し）で決め、戻すときは
# お金の物差しでも戻せるようにする。開催日ごとの払戻の差を開催日の塊でブートストラップし、片側で PREV が上回り、
# 最高1本を除いた回収でも上回るときだけ戻す。100R・2開催期間・水分帯2つの条件は昇格と同じ。
ROLLBACK_MONEY = {'registered_at': '2026-12-14T23:50:00+09:00', 'min_races': 100, 'alpha': 0.05, 'boot': 2000,
                  'metric': 'net'}   # 2026-12-15 00:0x：払戻の差 → 純収支の差（払戻−投資）に直した（ChatGPT 司令部の合成反例）
RETIRE_AT = 300
# Owner 2026-12-18「２揃ったものだけ」（OD-BAN-20261209-STRICT-FORWARD）：影の候補の昇格・引退は、発走前の証跡がそろったレース
# （STRICT＝事前登録 ≤ 凍結 < 発走 をオフセット付き日時で満たし、候補・本番とも設定の指紋が一致）だけで数える。足りない記録
# （LEGACY）は消さず件数を別に残す。数える条件を厳しくする方向だけの変更。資金の安全弁（PREV、guard_of）は昇格ではなく
# 元の本番へ戻す判定なので従来の数え方のまま。元に戻すときは enabled を False にする。
STRICT_PROMOTE = {'enabled': True, 'decided_at': '2026-12-18', 'decision_id': 'OD-BAN-20261209-STRICT-FORWARD'}
# Owner 2026-12-15 22時台「2a」決定（OD-BAN-20261208-OBJECTIVE-CLASS）：影の候補を目的別（勝ち順位／2・3着の捕捉／券面）に
# 分け、目的ごとに事前に固定した主要評価と悪化しない条件で昇格・引退を判定する。100R・2開催期間・水分帯2つ・事前登録・
# 候補数での多重補正（alpha / 候補数）は弱めない。比較中の候補に結果を見た後で新しい基準を当てないため、目的別の判定は
# この登録時刻より後に発走したレースだけで数える（それまでの比較は従来の勝ち順位の判定のまま続く）。
# 目的は候補の config の、本番と違うキーで機械的に決める（候補の登録時に objective があればそれを使う）：
# - TICKET（券面）：変更が tickets の tpatch だけ。主要評価＝純収支（払戻−投資）の差の開催日ブロック・ブートストラップの
#   下側（alpha/候補数）> 0。悪化しない条件＝勝ち順位の平均差 ≤ +0.10、3着内捕捉差 ≥ −0.05、最高1本除き回収率 ≥ 本番。
# - PLACE（2・3着の捕捉）：変更が 2・3着の列だけに効く engine のキー（PLACE_KEYS）と tpatch だけ。主要評価＝3着内捕捉
#   （top3_in_place5）の差のブートストラップ下側（alpha/候補数）> 0。悪化しない条件＝勝ち順位の平均差 ≤ +0.10、
#   最高1本除き回収率 ≥ 本番 − 5 ポイント。
# - WINNER_RANK（勝ち順位）：それ以外。従来の PROMOTE のまま（変更なし）。
# 引退：TICKET・PLACE は目的別の判定に数えたレースが RETIRE_AT に達して昇格しなければ引退（従来の数え方の R では引退させない）。
OBJECTIVE_CLASS = {'registered_at': '2026-12-15T23:00:00+09:00',
                   'decided': 'Owner 2026-12-15 22時台「2a」（OD-BAN-20261208-OBJECTIVE-CLASS）',
                   'place_keys': ('SECOND_EVAL', 'MARKET_W_PLACE'),
                   'TICKET': {'rank_tol': 0.10, 'top3_tol': 0.05, 'pfs_ex_top1_tol': 0.0},
                   'PLACE': {'rank_tol': 0.10, 'pfs_ex_top1_tol': 5.0, 'top3_tol': 0.05,
                             'primary': 'place_capture_excess', 'primary_registered_at': '2026-12-16T01:00:00+09:00'},
                   'boot': 2000}
# 司令部3 2026-12-16 P0-2：PLACE の主要評価を top3_in_place5（複勝順位上位5頭）から place_capture_excess に替えた。
# SECOND_SPLIT は複勝順位を変えず 2着・3着の列だけを並べ替えるので、top3_in_place5 は全レースで本番と同じ（影の記録で確認）＝
# PLACE の候補が構造的に昇格できなかった。place_capture_excess＝(実2着∈P2 − |P2|/頭数)+(実3着∈P3 − |P3|/頭数)（review.place_split_metrics）
# は頭数を増やすだけでは上がらない（同じ頭数で比べる）。top3_in_place5 は悪化しない条件（−0.05 まで）に残す。
# 目的別の判定の登録（12/15 23:00）から替えるまでに発走したレースは0R（結果を見て基準を選んだものではない）。
# 役割の集合を凍結し始めたのは primary_registered_at 以降の影の記録なので、PLACE はそれより後のレースだけで数える。
# 欠測（回収率が計算できない、roles が無い）は合格にしない（司令部3 P0-3）。
MAX_ACTIVE = 16
# 本番の数値設定の近傍（新しい候補の自動生成）。キー: (設定の場所, 名前) -> 候補を作る関数
NEIGHBORS = [
    ('patch', 'SBO_SHARE', lambda v: [round(min(1.0, (v if v is not None else 0.30) + d), 2) for d in (-0.15, 0.15)]),
    ('patch', 'MARKET_W', lambda v: [round(min(0.8, max(0.0, (v or 0.0) + d)), 2) for d in (-0.15, 0.15)]),
    ('patch', 'PICKS_W', lambda v: [round(max(0.0, (v or 0.0) + d), 2) for d in (-0.75, 0.75)]),
    ('tpatch', 'FORCE_TRIO_AXIS', lambda v: [None if v else 2]),
    # 合成式の係数（根拠が最も薄い所: PROVENANCE 弱点2）
    ('patch', 'SCORE', lambda v: [_score(v, win_brs=x) for x in (0.0, 1.0)] + [_score(v, win_bta=x) for x in (0.0, 1.0)]),
    # BSI の重み（近走/馬場/平均）
    ('patch', 'BSI_W', lambda v: [_bsi(v, d) for d in (('recent', 'track'), ('track', 'recent'), ('avg', 'recent'))]),
]


def _score(v, **kw):
    import engine
    base = copy.deepcopy(v or engine.SCORE)
    base.update(kw)
    return base


def _bsi(v, d):
    import engine
    w = dict(v or engine.BSI_W)
    up, down = d
    step = 0.05 if w[down] >= 0.1 else 0.0
    w[up] = round(w[up] + step, 2)
    w[down] = round(w[down] - step, 2)
    return w


def _now():
    return datetime.now(JST).isoformat(timespec='minutes')


def path(root):
    return Path(root) / 'challenger_registry.json'


QUEUE = Path(__file__).with_name('candidates_queue.json')     # 毎晩の作業が P1 仮説から追加する候補（main に PR で）


def _merge_queue(reg):
    """candidates_queue.json の候補を registry に取り込む（同じIDや同じ設定は取り込まない）。"""
    try:
        q = json.loads(QUEUE.read_text()) if QUEUE.exists() else {}
    except ValueError:
        q = {}
    for cid, c in (q.get('candidates') or {}).items():
        add(reg, cid, c.get('what', ''), c.get('config') or {}, c.get('why', 'queue'))
        r = reg['candidates'].get(cid)
        if r is not None:                                     # B5（ChatGPT 2026-11-29 帯広反省）: 事前登録の時刻を別に持つ
            for k in ('queued_at', 'queued_commit'):
                if c.get(k) and not r.get(k):
                    r[k] = c[k]
    return reg


def _ts(v):
    try:
        t = datetime.fromisoformat(str(v))
        return t if t.tzinfo else t.replace(tzinfo=JST)
    except (TypeError, ValueError):
        return None


def prereg_times(revs, reg):
    """候補ごとの「事前登録の時刻」を3つに分けて記録する（証拠のみ。比較の数え方は counts_forward）。
    queued_at: candidates_queue.json に入った main の commit 時刻（PR のマージ時刻）。
    registered: registry に取り込まれた時刻（夜の反省会の後になることがあり、事前登録の時刻としては読まない）。
    first_shadow_frozen_at: その候補の影の券が初めて発走前に凍結された時刻。
    forward_from: queued_at（分からなければ first_shadow_frozen_at）。これより前に凍結された影は前向き比較に数えない。
    shadow_rows_without_frozen_at: 凍結時刻を持たない古い影の記録の数（その分は従来の規則：設定の指紋の一致、指紋も無ければ登録より後に発走したレース）。"""
    first, nofz = {}, {}
    for x in revs:
        for cid, row in ((x.get('shadow') or {}).items()):
            if not isinstance(row, dict) or 'error' in row:
                continue
            t = _ts(row.get('frozen_at'))
            if t is None:
                nofz[cid] = nofz.get(cid, 0) + 1                  # 凍結時刻を持たない古い記録（11/30 より前の反省の形式）
            elif cid not in first or t < first[cid]:
                first[cid] = t
    out = {}
    for cid, c in reg['candidates'].items():
        q, f = _ts(c.get('queued_at')), first.get(cid)
        ff = q or f                                               # queue の commit 時刻が分かればそれ、無ければ最初の影の凍結
        rec = {'queued_at': c.get('queued_at'), 'queued_commit': c.get('queued_commit'), 'registered': c.get('registered'),
               'first_shadow_frozen_at': f.isoformat(timespec='seconds') if f else None,
               'forward_from': ff.isoformat(timespec='seconds') if ff else None,
               'shadow_rows_without_frozen_at': nofz.get(cid, 0)}
        rg = _ts(c.get('registered'))
        rec['registered_after_first_shadow'] = bool(rg and f and rg > f)
        out[cid] = rec
        if f and not c.get('first_shadow_frozen_at'):
            c['first_shadow_frozen_at'] = rec['first_shadow_frozen_at']
    return out


# Owner の採否（registry の自動規則の外で Owner が決めたもの）。記録は消さず status だけを変える（試して落とした候補も残す）。
OWNER_DECISIONS = {
    'FD_MAJORITY': {'status': 'REJECTED', 'at': '2026-12-05T00:30+09:00',
                    'reason': 'KAG-BAN Purple 自動裁定（2026-12-05、P0）。12/04 11R の◎選びの不連続（全頭禁止なら勝ち順位1位、9頭なら'
                              '残った勝ち順位10位）は結果を使わない構造の欠陥なので、影の比較を待たず本番の P0 修正として取り込んだ'
                              '（engine.NO_HONMEI_MAJORITY_IGNORE=True、算式の版が変わる）。本番と同じ券になったので候補は閉じる'},
    'EXACT_BY_W': {'status': 'REJECTED', 'at': '2026-11-28T23:10+09:00',
                   'reason': 'Owner 2026-11-28「不採用とします」。W3頭以上で三連単を外したあと三連複を足さず 2〜7点しか買わない'
                             '（24R中22R）ため同じ30点の比較になっていない（KAG-BAN Purple REJECT-WITH-REASON）。狙いどおりの版は EXACT_BY_W_FILL'},
    'AXIS2_EXACT_BY_W': {'status': 'REJECTED', 'at': '2026-11-28T23:10+09:00',
                         'reason': 'Owner 2026-11-28「不採用とします」。EXACT_BY_W と同じ欠陥で 11〜24点しか買わず同じ30点の比較になっていない'},
    'EXACT_UNIV': {'status': 'REJECTED', 'at': '2026-11-29T23:30+09:00',
                   'reason': 'KAG-BAN Purple 自動裁定（2026-11-29 反省会、RED-5）。三連単の点数は本番と同じでも、三連単が同じ3頭の'
                             '並べ替えに寄るため三連複の閉包が減り、合計が 20〜30点（11/23・28・29 の79券面で平均 22.6点、本番 28.2点）'
                             'しか買わない。24R の比較は同じ30点の比較になっていない（KSP-03）。狙いどおりの版は EXACT_UNIV_FILL'},
    'EXACT_BY_W_FILL': {'status': 'REJECTED', 'at': '2026-12-02T19:30+09:00',
                        'reason': 'KAG-BAN Purple 自動裁定（2026-12-02 開催の無い日の作業、RED-5）。三連複の足し込みが役割馬3頭の組で'
                                  '尽きる（役割馬6頭なら20組）ため、11/29・30 の24R中16R が27点未満・平均24.5点（本番 28.4点）しか買わず、'
                                  '同じ30点の比較になっていない（KSP-03、EXACT_BY_W・EXACT_UNIV と同じ欠陥）。三連単の頭の狙いは'
                                  ' EXACT_2HEAD・EXACT_UNIV_FILL・SINGLE_A/B/C（いずれも30点）で比較を続ける'},
    'NEP_TRIM': {'status': 'REJECTED', 'at': '2026-12-14T23:30+09:00',
                 'reason': 'KAG-BAN Purple 自動裁定（2026-12-14 反省会、RED-5）。12/12〜12/14 の影 36R 中 35R が本番と同じ券'
                           '（MKT50 のもとの 24R は全て同じ、違ったのは 12/12 5R の1回だけ）。否定的な厩舎・公式コメント（cci<0・'
                           'comment_weak）の馬がほとんど役割に入らないため効いておらず、勝ち順位も本番と同じで今の昇格条件では'
                           '動かない構造。同じ30点の比較として情報が無いので閉じる（記録は残す）'},
    'HONMEI_NO_BAN': {'status': 'REJECTED', 'at': '2026-12-30T23:30+09:00',
                      'reason': 'KAG-BAN Purple 自動裁定（2026-12-30 反省会、RED-5）。12/28〜12/30 の影 35R 中 33R が本番と同じ券'
                                '（違ったのは 12/28 3R・5R の2回だけで、その2R も払戻は本番と同じ 0円、勝ち馬の勝ち順位も同じ）、'
                                '35R の払戻の差は 0円。◎だけを替える設定で勝ち順位は本番と同じ（改善の状況の表でも「勝ち順位不変'
                                '（今の条件では昇格できない構造）」）ため、今の昇格条件では動かない。30R 以上ほぼ本番と同じ券のままで'
                                '同じ30点の比較として情報が無いので閉じる（記録は残す。NEP_TRIM と同じ扱い）'},
}


def _apply_owner_decisions(reg):
    for cid, d in OWNER_DECISIONS.items():
        c = reg['candidates'].get(cid)
        if c and c.get('status') == 'SHADOW':
            c.update(status=d['status'], decided_at=d['at'], decision_reason=d['reason'])
            reg.setdefault('history', []).append({'at': d['at'], 'event': 'OWNER_' + d['status'], 'candidate': cid,
                                                  'evidence': {'reason': d['reason']}})
    return reg


def load(root):
    p = path(root)
    if p.exists():
        return _apply_owner_decisions(_merge_queue(json.loads(p.read_text())))
    cands = {cid: {'what': c['what'], 'config': challengers.config_of(c), 'status': c['status'],
                   'registered': c.get('registered', challengers.PREREG['registered_at'])}
             for cid, c in challengers.PREREG['candidates'].items()}
    return _apply_owner_decisions(_merge_queue({'production': {'id': 'BASE', 'version': 'KM-BAN-v4.0-static-r1', 'config': {}, 'since': None},
                                                'candidates': cands, 'history': [], 'promote_rule': PROMOTE}))


def save(root, reg):
    p = path(root)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(reg, ensure_ascii=False, indent=1, default=str))


def add(reg, cid, what, config, why):
    """新しい候補を登録（毎晩の作業・自動生成）。同じ設定の候補が既にあれば登録しない。"""
    if cid in reg['candidates'] or any(c.get('config') == config for c in reg['candidates'].values()):
        return False
    reg['candidates'][cid] = {'what': what, 'config': config, 'status': 'SHADOW', 'registered': _now(), 'why': why}
    return True


def _later(a, b):
    """a が b より後か（BAN020 2026-12-26 P0-1：ISO 時刻を表記でなく同じ時点として比べる。記録のみ）。
    両方がオフセット付きで読めるときは時点で比べ、そうでなければ従来どおり文字列で比べる。
    判定（counts_forward・逐次補正・資金の安全弁の「登録後」）は従来の文字列比較のまま（Owner 2026-12-18
    「counts_forward は不変」）。clock_audit で両者のずれを数えて記録するだけ。"""
    ta, tb = _ts_strict(a), _ts_strict(b)
    if ta is not None and tb is not None:
        return ta > tb
    return str(a) > str(b)


def clock_audit(Q, ref):
    """BAN020 P0-1（記録のみ）：登録時刻 ref より後に発走したレースの数を、文字列比較（判定に使う従来の方式）と
    同じ時点としての比較で数え、ずれたレースの発走時刻を返す。+09:00 で揃った記録では mismatch は 0。"""
    s_after = i_after = 0
    diff = []
    for item in Q:
        x = item[-1] if isinstance(item, tuple) else item
        post = (x or {}).get('post', '') or ''
        a, b = post > ref, _later(post, ref)
        s_after += a
        i_after += b
        if a != b:
            diff.append(post)
    return {'ref': ref, 'string_after': s_after, 'instant_after': i_after, 'mismatch': len(diff), 'mismatch_posts': diff[:10]}


def counts_forward(x, row, cand_sha, registered, queued_at=None):
    """厳格な前向き比較に数えてよいレースか（ChatGPT 2026-11-29 帯広反省：「候補の登録が当日 20:27 なので、
    その日のレースを事前登録済みの前向き比較と認めるには追加の監査が要る」への対応）。
    - 影の券が発走前に凍結されていること（frozen_at < 発走時刻）。
    - 設定の指紋（config_sha）があれば、登録した設定と同じであること。指紋が無い古い記録は、
      登録時刻より後に発走したレースだけを数える（登録前のレースを後から数えない）。"""
    post, fz = x.get('post'), row.get('frozen_at')
    if post and fz and fz >= post:
        return False
    if queued_at and fz:                                          # B5: queue の main commit より前に凍結された影は数えない
        q, f = _ts(queued_at), _ts(fz)
        if q and f and f < q:
            return False
    if row.get('config_sha'):
        return cand_sha is None or row['config_sha'] == cand_sha
    return not (registered and post and post <= registered)


def _ts_strict(v):
    """厳密な前向き比較用：UTC オフセット付きの日時だけを受け付ける（無い・読めない・オフセット無しは None）。"""
    try:
        t = datetime.fromisoformat(str(v))
    except (TypeError, ValueError):
        return None
    return t if t.tzinfo else None


def strict_forward_reasons(x, row, expected_sha, prereg_at):
    """司令部3 2026-12-09（Drive q-1149）§3 の厳密な前向き比較の検収（昇格・引退の判定に使う、Owner 2026-12-18。counts_forward は変えない）。
    counts_forward は凍結・発走の時刻が両方あるときだけ文字列で比べ、config_sha が一致すれば凍結が無くても数える。
    ここでは「事前登録（queue の commit 時刻、無ければ registry 登録）≤ 凍結 < 発走」をオフセット付きの日時として比べ、
    期待する設定の指紋と行の指紋の一致も求める。満たさない理由のリストを返す（空なら STRICT）。
    Git 履歴・原本署名との結合はここでは証明しない（STRICT は時刻と指紋の整合だけを意味する）。"""
    why = []
    post, fz, pr = _ts_strict(x.get('post')), _ts_strict(row.get('frozen_at')), _ts_strict(prereg_at)
    if post is None:
        why.append('no_post')
    if fz is None:
        why.append('no_frozen_at')
    if pr is None:
        why.append('no_preregistration')
    if expected_sha is None:
        why.append('no_expected_sha')
    elif not row.get('config_sha'):
        why.append('no_row_sha')
    elif row['config_sha'] != expected_sha:
        why.append('sha_mismatch')
    if fz is not None and post is not None and not fz < post:
        why.append('frozen_not_before_post')
    if fz is not None and pr is not None and fz < pr:
        why.append('frozen_before_preregistration')
    return why


def pair_receipt_reasons(b, c, x, seen=None):
    """司令部3 2026-12-10（Drive q-1151）§5：strict_forward_reasons は BASE 行と候補行を別々に検査し、対としての
    同一レース・同一有効Rev・同一凍結・同一算式版・同一入力・重複を照合しない。その対の結びつきを検査する（記録のみ）。
    満たさない理由のリストを返す（空なら対の Receipt が整合）。seen は呼び出し側で持つ（同じレース×候補の重複検出）。
    原本の実在・Git 履歴・署名の認証は外部の責務で、ここでは証明しない。"""
    why = []
    rid = f"{x.get('day')}:{x.get('key')}" if x.get('day') and x.get('key') else None
    if rid is None:
        why.append('no_race_id')
    if seen is not None and rid is not None:
        if rid in seen:
            why.append('duplicate')
        seen.add(rid)
    for f, miss, diff in (('race_id', 'no_race_binding', 'race_mismatch'), ('shadow_revision', 'no_rev_binding', 'rev_mismatch'),
                          ('formula_sha', 'no_formula_sha', 'formula_mismatch'), ('input_sha', 'no_input_sha', 'input_mismatch')):
        vb, vc = b.get(f), c.get(f)
        if vb is None or vc is None:
            why.append(miss)
        elif vb != vc:
            why.append(diff)
    if rid is not None and b.get('race_id') is not None and c.get('race_id') == b.get('race_id') and b['race_id'] != rid:
        why.append('race_mismatch')
    if x.get('revision') is not None and b.get('shadow_revision') is not None and c.get('shadow_revision') == b.get('shadow_revision') \
            and b['shadow_revision'] != x['revision']:
        why.append('rev_mismatch')
    fb, fc = _ts_strict(b.get('frozen_at')), _ts_strict(c.get('frozen_at'))
    if fb is not None and fc is not None and fb != fc:
        why.append('frozen_mismatch')
    return why


def pair_strict_reasons(b, c, x, cand_sha, base_sha, prereg):
    """BASE 行と候補行の両方の strict_forward_reasons（空なら STRICT）。"""
    w = ['cand:' + r for r in strict_forward_reasons(x, c, cand_sha, prereg)]
    return w + ['base:' + r for r in strict_forward_reasons(x, b, base_sha, prereg) if r != 'frozen_before_preregistration']


def _strict_keys(cand, base_cfg):
    import challengers
    return (challengers.config_sha(challengers.effective_config(cand, base_cfg)) if cand and 'config' in cand else None,
            challengers.config_sha(base_cfg) if base_cfg is not None else None,
            (cand or {}).get('queued_at') or (cand or {}).get('registered'))


def strict_only(P3, cand, base_cfg):
    """昇格・引退の判定に数えるレース（STRICT_PROMOTE）：STRICT の対だけを残す。"""
    k = _strict_keys(cand, base_cfg)
    return [(b, c, x) for b, c, x in P3 if not pair_strict_reasons(b, c, x, *k)]


def strict_forward_summary(P3, cand, base_cfg):
    """compare に入ったレース（従来の counts_forward で数えたもの）を STRICT と LEGACY（時刻・指紋の証跡が足りない）に分ける。"""
    from collections import Counter
    cand_sha, base_sha, prereg = _strict_keys(cand, base_cfg)
    n_strict, reasons = 0, Counter()
    n_receipt, r_reasons, seen = 0, Counter(), set()
    for b, c, x in P3:
        w = pair_strict_reasons(b, c, x, cand_sha, base_sha, prereg)
        if w:
            reasons.update(set(w))
        else:
            n_strict += 1
            pr = pair_receipt_reasons(b, c, x, seen)          # 司令部3 2026-12-10：STRICT のうち対の Receipt まで整合したもの（記録のみ）
            if pr:
                r_reasons.update(set(pr))
            else:
                n_receipt += 1
    return {'strict_forward_n': n_strict, 'legacy_forward_n': len(P3) - n_strict, 'legacy_reasons': dict(sorted(reasons.items())),
            'pair_receipt_n': n_receipt, 'pair_receipt_reasons': dict(sorted(r_reasons.items()))}


def meeting_id(code):
    """楽天の開催コード（16桁、例 2026112103041701）→ 開催期間の id（'0417'）。無い・形が違えば None。"""
    code = str(code or '')
    return code[10:14] if len(code) >= 14 and code[:14].isdigit() and code[8:10] == '03' else None


def spread(revs_used):
    """比較に入ったレースの開催期間・水分帯の広がり（PROMOTE_SPREAD）。"""
    meetings = sorted({x.get('meeting') for x in revs_used if x.get('meeting')})
    bands = sorted({x.get('moisture_band') for x in revs_used if x.get('moisture_band') not in (None, 'UNKNOWN')})
    ok = len(meetings) >= PROMOTE_SPREAD['min_meetings'] and len(bands) >= PROMOTE_SPREAD['min_moisture_bands']
    return {'meetings': meetings, 'moisture_bands': bands, 'spread_ok': ok}


def _pairs(revs, cid, since, cand=None, base_cfg=None, with_rev=False):
    import challengers
    out = []
    cand_sha = challengers.config_sha(challengers.effective_config(cand, base_cfg)) if cand and 'config' in cand else None
    base_sha = challengers.config_sha(base_cfg) if base_cfg is not None else None
    reg_at = (cand or {}).get('registered')
    for x in revs:
        sh = x.get('shadow') or {}
        b, c = sh.get('BASE'), sh.get(cid)
        if not b or not c or 'error' in b or 'error' in c:
            continue
        if since and (x.get('day') or '') < since:
            continue
        if cand is not None and not (counts_forward(x, c, cand_sha, reg_at, (cand or {}).get('queued_at')) and counts_forward(x, b, base_sha, None)):
            continue
        if b.get('winner_win_rank') is None or c.get('winner_win_rank') is None:
            continue
        out.append((b, c, x) if with_rev else (b, c))
    return out


def pair_clock_audit(revs, cid, since):
    """BAN021 2026-12-27 P0（Drive 精読 n471、記録のみ）：_pairs は counts_forward の「凍結 < 発走」を文字列で比べるので、
    同じ時点でも表記（+09:00 と UTC）が違うと行が比較前に消え、後段の clock_audit からは見えない（n=0 なら compare が
    早期終了する）。両側の順位がある行を出発点に、文字列比較と同じ時点としての比較で凍結・発走の判定がずれる行と、
    時刻が読めない行を数える。判定（_pairs・counts_forward）は変えない。"""
    elig = unknown = diff = missing = 0
    posts = []
    for x in revs:
        sh = x.get('shadow') or {}
        b, c = sh.get('BASE'), sh.get(cid)
        if not b or not c or 'error' in b or 'error' in c:
            continue
        if since and (x.get('day') or '') < since:
            continue
        if b.get('winner_win_rank') is None or c.get('winner_win_rank') is None:
            continue
        elig += 1
        post = x.get('post')
        unk = dif = mis = False
        for row in (b, c):
            fz = row.get('frozen_at')
            if not (post and fz):
                mis = True          # GUARD03（2026-12-27）：空の時刻は判定が飛ばされる＝既知の時刻ではないので別に数える
                continue
            tp, tf = _ts_strict(post), _ts_strict(fz)
            if tp is None or tf is None:
                unk = True
                continue
            if (str(fz) >= str(post)) != (tf >= tp):
                dif = True
        unknown += unk
        diff += dif
        missing += mis
        if dif:
            posts.append(post)
    return {'eligible': elig, 'clock_unknown': unknown, 'string_vs_instant_diff': diff, 'diff_posts': posts[:10],
            'clock_missing': missing}


def compare(revs, cid, since, n_active, cand=None, base_cfg=None):
    """BASE（今の本番）と候補 cid の対比較。昇格条件を満たしたかと、その数字を返す。"""
    P3 = _pairs(revs, cid, since, cand, base_cfg, with_rev=True)
    P_all = P3
    strict = bool(STRICT_PROMOTE['enabled'] and cand is not None and not cand.get('guard_of'))
    if strict:                                                  # Owner 2026-12-18：証跡がそろったレースだけで判定する
        P3 = strict_only(P_all, cand, base_cfg)
    P = [(b, c) for b, c, _ in P3]
    n = len(P)
    res = {'n': n}
    try:                                                        # n471（記録のみ）：比較前に消えた対を数える
        res['pair_clock_audit'] = dict(pair_clock_audit(revs, cid, since), passed=len(P_all))
    except Exception as e:
        res['pair_clock_audit'] = {'error': type(e).__name__}
    if cand is not None:
        res.update(strict_forward_summary(P_all, cand, base_cfg), n_counts_forward=len(P_all),
                   decision_basis='STRICT' if strict else 'COUNTS_FORWARD')
    if n == 0:
        return res
    sp = spread([x for _, _, x in P3])
    d = [c['winner_win_rank'] - b['winner_win_rank'] for b, c in P]
    rng = random.Random(0)
    boots = sorted(mean(rng.choice(d) for _ in d) for _ in range(PROMOTE['boot']))
    a = PROMOTE['alpha'] / max(1, n_active)
    upper = boots[min(len(boots) - 1, int((1 - a) * len(boots)))]
    t3 = mean(c['top3_in_place5'] - b['top3_in_place5'] for b, c in P)

    def pfs_ex(side):
        st = sum(p[side]['stake'] for p in P)
        rt = sorted((p[side]['return'] for p in P), reverse=True)
        top_stake = next((p[side]['stake'] for p in P if p[side]['return'] == rt[0]), 0) if rt else 0
        return 100 * (sum(rt) - (rt[0] if rt else 0)) / (st - top_stake) if st - top_stake > 0 else None
    pb, pc = pfs_ex(0), pfs_ex(1)
    res.update(mean_rank_diff=round(mean(d), 3), upper=round(upper, 3), alpha=round(a, 4), top3_diff=round(t3, 3),
               pfs_ex_top1_base=round(pb, 1) if pb is not None else None,
               pfs_ex_top1_cand=round(pc, 1) if pc is not None else None)
    base_ok = bool(n >= PROMOTE['min_races'] and upper < 0 and t3 >= -PROMOTE['top3_tol']
                   and pb is not None and pc is not None and pc >= pb - PROMOTE['pfs_ex_top1_tol'])   # 欠測は合格にしない（司令部3 P0-3）
    res['pfs_missing'] = pb is None or pc is None
    res['strength'] = _strength(-upper, boots)
    # 司令部3 2026-12-08（Drive q-1147）§3：勝ち順位を変えない候補（SECOND_SPLIT・券面だけの候補など）は d が全件0で upper=0、
    # 今の昇格条件（upper<0）を構造的に満たせない。判定は変えず、その事実を記録・表示するだけ（OD-BAN-20261208-OBJECTIVE-CLASS）。
    res['winner_rank_invariant'] = all(x == 0 for x in d)
    if cand is None:
        res.update(strict_forward_summary(P_all, cand, base_cfg))
    res.update(sp, promote_without_spread=base_ok)               # 100R 等の従来の条件だけの判定（比較用に残す）
    res['promote'] = bool(base_ok and sp['spread_ok'])           # Owner 2026-12-07 決定8：2開催期間以上かつ水分帯2つ以上
    if not (cand or {}).get('guard_of'):                        # Owner 2026-12-15「2a」：目的別の判定（登録後のレースのみ）
        oe = objective_eval(P3, objective_of(cand, base_cfg), n_active)
        res['objective_eval'] = oe
        res['objective'] = oe['objective']
        if not res['promote'] and oe.get('promote_class'):
            res['promote'] = True
            res['promote_reason'] = 'OBJECTIVE_' + oe['objective']
            res['strength'] = oe.get('strength')
        elif res['promote']:
            res['promote_reason'] = 'WINNER_RANK'
    if (cand or {}).get('guard_of') and not res['promote']:     # 昇格前の本番を戻す、資金の安全弁
        mg = money_guard(P3)
        res['money_guard'] = mg
        res['promote'] = bool(mg.get('ok'))                      # 登録後のレースだけで 100R・広がり・最高1本除き回収率も判定
        res['promote_reason'] = 'MONEY_GUARD' if res['promote'] else None
        if res['promote']:
            res['strength'] = mg.get('strength')
    return res


def _changed_keys(cfg, base_cfg):
    out = {}
    for where, d in (cfg or {}).items():
        if not isinstance(d, dict):
            continue
        b = (base_cfg or {}).get(where) or {}
        ks = {k for k, v in d.items() if b.get(k) != v}
        if ks:
            out[where] = ks
    return out


def objective_of(cand, base_cfg=None):
    """候補の目的（TICKET / PLACE / WINNER_RANK）。登録時の objective があればそれ、無ければ本番と違う設定のキーで決める。"""
    if (cand or {}).get('objective') in ('TICKET', 'PLACE', 'WINNER_RANK'):
        return cand['objective']
    ch = _changed_keys((cand or {}).get('config') or {}, base_cfg)
    if not ch:
        return 'WINNER_RANK'
    if set(ch) == {'tpatch'}:
        return 'TICKET'
    if set(ch) <= {'patch', 'tpatch'} and (ch.get('patch') or set()) <= set(OBJECTIVE_CLASS['place_keys']):
        return 'PLACE'
    return 'WINNER_RANK'


def _after_objective_registration(x):
    p, r = _ts_strict((x or {}).get('post')), _ts_strict(OBJECTIVE_CLASS['registered_at'])
    return bool(p and r and p > r)


def objective_eval(P3, objective, n_active):
    """目的別の判定（OBJECTIVE_CLASS）。P3 は (BASE 行, 候補行, レース)。登録時刻より後に発走したレースだけを使う。"""
    Q = [(b, c, x) for b, c, x in P3 if _after_objective_registration(x)]
    if objective == 'PLACE':
        r0 = _ts_strict(OBJECTIVE_CLASS['PLACE']['primary_registered_at'])
        Q = [(b, c, x) for b, c, x in Q if _ts_strict((x or {}).get('post')) and _ts_strict(x['post']) > r0
             and b.get('place_capture_excess') is not None and c.get('place_capture_excess') is not None]
    n = len(Q)
    out = {'objective': objective, 'n_class': n}
    if objective == 'WINNER_RANK' or n == 0:
        return out
    rule = OBJECTIVE_CLASS[objective]
    a = PROMOTE['alpha'] / max(1, n_active)
    rank = mean(c['winner_win_rank'] - b['winner_win_rank'] for b, c, _ in Q)
    t3d = [c['top3_in_place5'] - b['top3_in_place5'] for b, c, _ in Q]

    def pfs_ex(side):
        st = sum(p[side]['stake'] for p in Q)
        rt = sorted((p[side]['return'] for p in Q), reverse=True)
        top_stake = next((p[side]['stake'] for p in Q if p[side]['return'] == rt[0]), 0) if rt else 0
        return 100 * (sum(rt) - (rt[0] if rt else 0)) / (st - top_stake) if st - top_stake > 0 else None
    pb, pc = pfs_ex(0), pfs_ex(1)
    rng = random.Random(2)
    if objective == 'PLACE':
        pdiff = [c['place_capture_excess'] - b['place_capture_excess'] for b, c, _ in Q]
        boots = sorted(mean(rng.choice(pdiff) for _ in pdiff) for _ in range(OBJECTIVE_CLASS['boot']))
        primary = 'place_capture_excess_diff'
        out.update(place_split_class=_place_split_summary(Q))
    else:
        sq = _sequential_info(Q)
        if sq['applied']:
            a = a / SEQUENTIAL['looks_div']
        by_day = {}
        for b, c, x in Q:
            by_day[(x or {}).get('day') or ''] = by_day.get((x or {}).get('day') or '', 0) + \
                (c['return'] - c['stake']) - (b['return'] - b['stake'])
        diffs = list(by_day.values())
        boots = sorted(sum(rng.choice(diffs) for _ in diffs) for _ in range(OBJECTIVE_CLASS['boot'])) if len(diffs) >= 2 else []
        primary = 'net_diff_by_day'
    lower = boots[int(a * len(boots))] if boots else None
    ok_primary = lower is not None and lower > 0
    ok_rank = rank <= rule['rank_tol']
    ok_pfs = pb is not None and pc is not None and pc >= pb - rule['pfs_ex_top1_tol']     # 欠測は合格にしない（司令部3 P0-3）
    ok_t3 = mean(t3d) >= -rule['top3_tol']
    sp = spread([x for _, _, x in Q])
    ok = bool(n >= PROMOTE['min_races'] and ok_primary and ok_rank and ok_pfs and ok_t3 and sp['spread_ok'])
    if objective == 'TICKET':
        sq = _sequential_info(Q)
        if sq['applied']:
            sc = _sequential_checks(Q, a)
            sq.update(sc)
            ok = bool(ok and sc['ex_top'] and sc['equal_stake'])
        out['sequential'] = sq
    out.update(primary=primary, lower=None if lower is None else round(lower, 3), alpha=round(a, 4),
               rank_diff_class=round(rank, 3), top3_diff_class=round(mean(t3d), 3),
               pfs_ex_top1_base_class=None if pb is None else round(pb, 1),
               pfs_ex_top1_cand_class=None if pc is None else round(pc, 1),
               meetings_class=sp['meetings'], moisture_bands_class=sp['moisture_bands'],
               checks={'primary': ok_primary, 'rank': ok_rank, 'pfs': ok_pfs, 'top3': ok_t3, 'spread': sp['spread_ok']},
               pfs_missing=pb is None or pc is None, strength=_strength(lower, boots),
               promote_class=ok)
    return out


# (n) 昇格制度の反証（開催の無い日 2026-12-16、seqtest_sim.py）：毎晩の step が同じ候補を 100R〜300R の間に約17回判定する
# ことと、開催日ブロックのブートストラップ（100R＝9開催日前後と塊が少なく、払戻の裾が重い）の下側が甘くなることで、
# 本当の差が0の合成データでも、券面（TICKET）の候補が 3〜9%、資金の安全弁（PREV を戻す）が 22〜41% の割合で 300R までの
# どこかで誤って合格した（勝ち順位・PLACE は 0.5〜2% で補正不要）。合格を厳しくする方向だけの補正を、この登録時刻より後に
# 発走したレースを含む判定から当てる（TICKET の目的別判定は 12/15 23:00、安全弁は 12/14 23:50 より後のレースだけで数え、
# その数はこの登録時点で0R＝結果を見た後で当てるものではない）：
#   1. 有意水準を判定の回数（100R〜300R の開催日の数 17）で割る（見る回数の Bonferroni）
#   2. 最高1本（本番・候補の払戻の大きい方が最大のレース）を除いた純収支の差でも下側 > 0
#   3. 同額換算の差（候補の払戻を本番の投資にそろえる）でも下側 > 0（点数を減らして平時の節約で勝つ形を通さない）
SEQUENTIAL = {'registered_at': '2026-12-16T21:30:00+09:00', 'applies_to': ('TICKET', 'MONEY_GUARD'),
              'looks_div': 17, 'ex_top': True, 'equal_stake': True,
              'study': 'seqtest_sim.py（IMPROVEMENT_LOG.md「(n) 昇格制度の反証」）'}


def _sequential_info(Q):
    """逐次補正（SEQUENTIAL）を当てるか：登録時刻より後に発走したレースを含む判定に当てる。"""
    after = sum(1 for _, _, x in Q if (x or {}).get('post', '') > SEQUENTIAL['registered_at'])
    return {'applied': after > 0, 'races_after': after, 'looks_div': SEQUENTIAL['looks_div'],
            'registered_at': SEQUENTIAL['registered_at'], 'clock_audit': clock_audit(Q, SEQUENTIAL['registered_at'])}


def _day_lower(Q, value, alpha, seed):
    """(BASE 行, 候補行, レース) ごとの値 value(b, c) を開催日で足し、開催日ブロック・ブートストラップの下側を返す。"""
    by_day = {}
    for b, c, x in Q:
        k = (x or {}).get('day') or ''
        by_day[k] = by_day.get(k, 0) + value(b, c)
    v = list(by_day.values())
    if len(v) < 2:
        return None
    rng = random.Random(seed)
    boots = sorted(sum(rng.choice(v) for _ in v) for _ in range(OBJECTIVE_CLASS['boot']))
    return boots[int(alpha * len(boots))]


def _sequential_checks(Q, alpha):
    """最高1本を除いた純収支の差・同額換算の差の下側（alpha は looks_div で割った後の値）。"""
    top = max(range(len(Q)), key=lambda i: max(Q[i][0]['return'], Q[i][1]['return'])) if Q else None
    Qx = [q for i, q in enumerate(Q) if i != top]
    ex = _day_lower(Qx, lambda b, c: (c['return'] - c['stake']) - (b['return'] - b['stake']), alpha, 3)
    eq = _day_lower(Q, lambda b, c: (c['return'] * b['stake'] / c['stake'] if c['stake'] else 0) - b['return'], alpha, 4)
    return {'ex_top_lower': None if ex is None else round(ex), 'equal_stake_lower': None if eq is None else round(eq),
            'ex_top': ex is not None and ex > 0, 'equal_stake': eq is not None and eq > 0}


def _sd(xs):
    if len(xs) < 2:
        return None
    m = sum(xs) / len(xs)
    return (sum((x - m) ** 2 for x in xs) / (len(xs) - 1)) ** 0.5


def _strength(margin, boots):
    """合格の強さ：境界を越えた幅をブートストラップの標準偏差で割った値（目的が違う候補を同じ尺度で並べるための暫定の物差し、
    司令部3 2026-12-16 P0-1）。計算できなければ None。"""
    sd = _sd(boots or [])
    if margin is None or sd is None:
        return None
    if sd == 0:                                   # ばらつきが無い（全開催日が同じ差）：越えていれば上限の 99
        return 99.0 if margin > 0 else 0.0
    return round(min(99.0, margin / sd), 3)


def _place_split_summary(Q):
    """PLACE の内訳（記録のみ）：2着∈P2・3着∈P3 の率、P2/P3 の平均頭数、条件付き順位の平均（本番・候補）。"""
    def side(i):
        rows = [q[i] for q in Q]
        def avg(k):
            v = [r[k] for r in rows if r.get(k) is not None]
            return round(mean(v), 3) if v else None
        return {'second_in_p2': avg('second_in_p2'), 'third_in_p3': avg('third_in_p3'), 'p2_size': avg('p2_size'),
                'p3_size': avg('p3_size'), 'second_rank_cond': avg('second_rank_cond'), 'third_rank_cond': avg('third_rank_cond')}
    return {'base': side(0), 'cand': side(1)}


def _money_block(Q, seed=1, alpha=None):
    """(BASE 行, 候補行, レース) の組の開催日ブロック・ブートストラップ（純収支の差、同額換算の差、最高1本を除いた差）。"""
    by_day, eq_day = {}, {}
    for b, c, x in Q:
        day = (x or {}).get('day') or ''
        by_day[day] = by_day.get(day, 0) + (c['return'] - c['stake']) - (b['return'] - b['stake'])
        # 同額換算：候補の払戻を本番の投資額にそろえる（点数の違う候補の「投資を増やしただけの差」と「資金効率の差」を分ける）
        eq = (c['return'] * b['stake'] / c['stake'] if c['stake'] else 0) - b['return']
        eq_day[day] = eq_day.get(day, 0) + eq
    per_race = [((c['return'] - c['stake']) - (b['return'] - b['stake']), max(c['return'], b['return'])) for b, c, _ in Q]
    ex_top = sum(d for d, _ in per_race) - (max(per_race, key=lambda r: r[1])[0] if per_race else 0)
    out = {'days': len(by_day), 'races': len(Q), 'sum_net_diff': sum(by_day.values()),
           'sum_equal_stake_diff': round(sum(eq_day.values())), 'net_diff_ex_top_race': ex_top}
    if len(by_day) < 2:
        return out, None, []
    rng = random.Random(seed)
    diffs, eqs = list(by_day.values()), list(eq_day.values())
    boots = sorted(sum(rng.choice(diffs) for _ in diffs) for _ in range(ROLLBACK_MONEY['boot']))
    eboots = sorted(sum(rng.choice(eqs) for _ in eqs) for _ in range(ROLLBACK_MONEY['boot']))
    a = ROLLBACK_MONEY['alpha'] if alpha is None else alpha
    lower = boots[int(a * len(boots))]
    out.update(lower=lower, equal_stake_lower=round(eboots[int(a * len(eboots))]))
    return out, lower, boots


def money_guard(P3):
    """昇格前の本番（PREV）を戻す資金の安全弁。開催日ごとの純収支の差（候補−本番）を開催日の塊でブートストラップし、
    片側 ROLLBACK_MONEY['alpha'] で候補が上回るかを返す。
    司令部3 2026-12-16 P0-3：判定は安全弁の登録（registered_at）より後に発走したレースだけで行う（登録前の比較＝
    安全弁を作るときに見えていたデータは all_period に参考として残し、判定に使わない）。100R・2開催期間・水分帯2つ・
    最高1本除き回収率で PREV が上回ることも登録後のレースで判定する。同額換算の差と最高1本を除いた差を併記する（記録のみ）。"""
    after = [(b, c, x) for b, c, x in P3 if (x or {}).get('post', '') > ROLLBACK_MONEY['registered_at']]
    ref, _, _ = _money_block(P3)
    sq = _sequential_info(after)
    a = ROLLBACK_MONEY['alpha'] / (SEQUENTIAL['looks_div'] if sq['applied'] else 1)
    cur, lower, boots = _money_block(after, alpha=a)
    if sq['applied']:
        sq.update(_sequential_checks(after, a))

    def pfs_ex(side):
        st = sum(p[side]['stake'] for p in after)
        rt = sorted((p[side]['return'] for p in after), reverse=True)
        top_stake = next((p[side]['stake'] for p in after if p[side]['return'] == rt[0]), 0) if rt else 0
        return 100 * (sum(rt) - (rt[0] if rt else 0)) / (st - top_stake) if st - top_stake > 0 else None
    pb, pc = pfs_ex(0), pfs_ex(1)
    sp = spread([x for _, _, x in after])
    checks = {'races': len(after) >= ROLLBACK_MONEY['min_races'], 'primary': lower is not None and lower > 0,
              'spread': sp['spread_ok'], 'pfs_ex_top1': pb is not None and pc is not None and pc > pb,
              'ex_top': sq.get('ex_top', True) if sq['applied'] else True,
              'equal_stake': sq.get('equal_stake', True) if sq['applied'] else True}
    return dict(cur, ok=all(checks.values()), checks=checks, races_after_registration=len(after),
                pfs_ex_top1_base=None if pb is None else round(pb, 1), pfs_ex_top1_cand=None if pc is None else round(pc, 1),
                strength=_strength(lower, boots), all_period=ref, decision_basis='after_registration_only', sequential=sq,
                clock_audit=clock_audit(P3, ROLLBACK_MONEY['registered_at']))


# KCP-BAN（Owner 2026-11-26 21:25「KCP は永続的に実施」）: 指数の成分の識別力（review.component_auc）を毎晩集計し、
# 事前に固定した条件を満たした成分について「その成分の重みを0にする」影の候補を自動で登録する。比較・昇格・戻す・
# 引退はほかの候補と同じ PROMOTE の条件で行う（本番の数値は手で変えない）。
KCP = {'registered_at': '2026-11-26T21:40:00+09:00', 'min_races': 100, 'auc_top3_below': 0.55, 'max_active': 3,
       'components': {'bta': 'bta', 'mpa': 'mpa', 'brs': 'brs', 'wda': 'wda', 'front_bonus': 'front', 'jbr': 'jbr',
                      'adf': 'adf', 'bwl': 'bwl', 'cci': 'cci', 'cpu': 'cpu'}}


KCP_DIRECT_SCORE = {'brs': 'win_brs', 'bta': 'win_bta'}   # TPI とは別に win_score に直接足している成分


def kcp_candidates(revs, prod_cfg):
    """条件を満たした成分 → 影の候補 {cid: (what, config)}。成分の AUC は全期間の発走前凍結の記録から。"""
    import review, engine
    s = review.component_auc_summary(revs) or {}
    out = {}
    base_w = dict(engine.COMP_W, **(((prod_cfg or {}).get('patch') or {}).get('COMP_W') or {}))
    for comp, knob in KCP['components'].items():
        d = s.get(comp) or {}
        if (d.get('races') or 0) < KCP['min_races'] or d.get('auc_top3') is None or d['auc_top3'] >= KCP['auc_top3_below']:
            continue
        if base_w.get(knob) == 0.0:
            continue
        cfg = copy.deepcopy(prod_cfg or {})
        cfg.setdefault('patch', {})['COMP_W'] = dict(base_w, **{knob: 0.0})
        out[f'KCP_ABLATE_{knob}'] = (f"KCP-BAN: 成分 {comp} の重みを0（{d['races']}R で 3着内 AUC {d['auc_top3']}）", cfg)
        direct = KCP_DIRECT_SCORE.get(knob)          # TPI の外で勝ち点数に直接足している経路も外した「完全除外」も並べる
        if direct:                                   # （ChatGPT 2026-12-06：KCP_ABLATE_brs は TPI の分だけで win_brs が残る）
            full = copy.deepcopy(cfg)
            base_score = dict(engine.SCORE, **(((prod_cfg or {}).get('patch') or {}).get('SCORE') or {}))
            full['patch']['SCORE'] = dict(base_score, **{direct: 0.0})
            out[f'KCP_ABLATE_{knob}_FULL'] = (f"KCP-BAN: 成分 {comp} を TPI と勝ち点数（{direct}）の両方から外す完全除外", full)
    return out


def kcp_table(revs):
    import review
    return review.component_auc_summary(revs) or {}


def _all_reviews(root):
    revs = []
    for d in sorted(p for p in Path(root).iterdir() if (p / 'review').is_dir()):
        try:
            qd = json.loads((d / 'queue.json').read_text())
            posts = {k: r.get('post') for k, r in qd['races'].items()}
            meet = meeting_id(qd.get('meeting'))
        except (OSError, ValueError, KeyError, AttributeError):
            posts, meet = {}, None
        for f in sorted((d / 'review').glob('R*.review.json')):
            try:
                x = json.loads(f.read_text())
            except ValueError:
                continue
            x['day'] = d.name
            x.setdefault('post', posts.get(str(x.get('key'))))
            x.setdefault('meeting', meet)                         # 開催期間（PROMOTE_SPREAD）
            revs.append(x)
    return revs


# Owner 2026-11-28 23:33「改善は承認無しで進めて欲しい」：Owner の承認による止めは無し。
# ただし本番でまだ扱えない券種を使う候補は、本番の対応（オッズ・券面・精算・FORMAL）が入るまで昇格を待つ。
# 待っている間は NEEDS_PRODUCTION_SUPPORT を1回記録し、毎晩の反省会がその対応を実装して旗を True にする。
PRODUCTION_SUPPORT = (('tpatch', 'SINGLE_MODE', 'EXACTA_PRODUCTION_READY'),)


# 司令部3 2026-12-16 P0-1：同じ夜に複数の候補が昇格条件を満たしたときの選び方。以前は勝ち順位の平均差だけで並べていたため、
# 目的別（PLACE・TICKET）や資金の安全弁（PREV）で合格した候補が、勝ち順位で少し良い候補に負けていた。
#   1. 資金の安全弁で合格した PREV（昇格前の本番へ戻す）を最優先（守りの判定を後回しにしない）
#   2. 残りは合格の強さ（各目的の主要評価の境界を越えた幅÷ブートストラップの標準偏差）の大きい順
#   3. 同じなら勝ち順位の平均差の小さい順、最後に候補名
# 選ばれなかった合格候補は co_winners として記録し、新しい本番のもとで比べ直す（従来どおり）。
SELECTION = {'registered_at': '2026-12-16T01:00:00+09:00',
             'rule': 'MONEY_GUARD_FIRST > strength desc > mean_rank_diff asc > cid'}


def select_winner(table, reg):
    """昇格条件を満たし本番で扱える候補を、SELECTION の順に並べて返す [(並べ順の鍵, cid), ...]。"""
    out = []
    for cid, t in table.items():
        if not t.get('promote') or needs_support(reg['candidates'][cid].get('config')):
            continue
        st = t.get('strength')
        out.append(((0 if t.get('promote_reason') == 'MONEY_GUARD' else 1,
                     -(st if st is not None else float('-inf')),
                     t.get('mean_rank_diff') if t.get('mean_rank_diff') is not None else float('inf'), cid), cid))
    return sorted(out)


def needs_support(cfg):
    """本番でまだ扱えない設定を使う候補なら、足りない旗の名前を返す（無ければ None）。"""
    import tickets as T
    for where, key, flag in PRODUCTION_SUPPORT:
        if (cfg or {}).get(where, {}).get(key) is not None and not getattr(T, flag, False):
            return flag
    return None


def formality_split(revs, active, since, base_cfg):
    """正式（FORMAL）と参考（REFERENCE-RENDERED：キンタロー欠落など）を分けた集計（記録のみ、昇格・引退・戻す判定は変えない）。
    12/29・12/30 は Mac の停止でクラウドの代わりのランナーが情報源の無いまま予想し、16R が参考扱いで比較に入った（司令部 12/30 P0-08・P0-10）。"""
    out = {'production': {}, 'candidates': {}}
    cur = [x for x in revs if not since or (x.get('day') or '') > since]
    for x in cur:
        d = out['production'].setdefault(x.get('formality') or 'UNKNOWN', {'races': 0, 'stake': 0, 'return': 0, 'trio_hit': 0, 'exact_hit': 0})
        d['races'] += 1
        d['stake'] += x.get('stake') or 0
        d['return'] += x.get('return') or 0
        d['trio_hit'] += bool(x.get('trio_hit'))
        d['exact_hit'] += bool(x.get('exact_hit'))
    for d in out['production'].values():
        d['pfs'] = round(100 * d['return'] / d['stake'], 1) if d['stake'] else None
    formal = [x for x in revs if x.get('formality') == 'FORMAL']
    keep = ('n', 'mean_rank_diff', 'top3_diff', 'pfs_ex_top1_base', 'pfs_ex_top1_cand', 'promote')
    for cid, c in active.items():
        t = compare(formal, cid, max(since or '', (c.get('registered') or '')[:10]), len(active), cand=c, base_cfg=base_cfg)
        out['candidates'][cid] = {k: t.get(k) for k in keep}
    return out


def step(root, log=lambda *a: None):
    """毎日の反省会の後に呼ぶ。昇格・戻す・引退・新候補の生成を行い、registry と improvement_status.md を書く。"""
    reg = load(root)
    revs = _all_reviews(root)
    since = reg['production'].get('since')
    active = {k: v for k, v in reg['candidates'].items() if v['status'] == 'SHADOW' and k != 'BASE'}
    table = {cid: compare(revs, cid, max(since or '', (c.get('registered') or '')[:10]), len(active),
                          cand=c, base_cfg=reg['production'].get('config') or {})
             for cid, c in active.items()}
    try:
        split = formality_split(revs, active, since, reg['production'].get('config') or {})
        split['all_promote'] = {cid: bool(t.get('promote')) for cid, t in table.items()}
    except Exception as e:                                        # 記録の集計は本処理を止めない
        split = {'error': f'{type(e).__name__}:{str(e)[:120]}'}
    events = []
    for cid, t in table.items():                                  # 本番の対応待ち（承認待ちではない）
        c = reg['candidates'][cid]
        flag = needs_support(c.get('config'))
        if t.get('promote') and flag and not c.get('support_needed_at'):
            c['support_needed_at'] = _now()
            events.append(('NEEDS_PRODUCTION_SUPPORT', cid, dict(t, flag=flag)))
    winners = select_winner(table, reg)
    if winners:
        cid = winners[0][1]
        table[cid] = dict(table[cid], co_winners=[w[1] for w in winners[1:]],
                          selection_rule=SELECTION['rule'])
        prev = reg['production']
        c = reg['candidates'][cid]
        ver = prev['version'].split('+')[0] + f"+{cid}@{datetime.now(JST):%Y%m%d}"
        reg['candidates']['PREV'] = {'what': f"昇格前の本番（{prev['version']}）", 'config': prev.get('config') or {},
                                     'status': 'SHADOW', 'registered': _now(), 'guard_of': cid}
        import challengers
        new_cfg = challengers.effective_config(c, prev.get('config') or {})   # 本番の上に候補の差分（PREV は絶対設定）
        reg['production'] = {'id': cid, 'version': ver, 'config': new_cfg, 'since': datetime.now(JST).strftime('%Y-%m-%d'),
                             'promoted_from': prev['version'], 'evidence': table[cid]}
        c['status'] = 'PRODUCTION'
        if cid == 'PREV':                                         # 戻す（ロールバック）
            events.append(('ROLLBACK', cid, table[cid]))
        else:
            events.append(('PROMOTED', cid, table[cid]))
        for k, v in reg['candidates'].items():                    # 新しい本番のもとで比べ直す
            if v['status'] == 'SHADOW' and k not in ('PREV',):
                v['registered'] = _now()
    for cid, t in table.items():                                  # 引退
        n_ret = t.get('n', 0) if t.get('objective', 'WINNER_RANK') == 'WINNER_RANK' else (t.get('objective_eval') or {}).get('n_class', 0)
        if reg['candidates'][cid]['status'] == 'SHADOW' and n_ret >= RETIRE_AT and not t.get('promote'):
            reg['candidates'][cid]['status'] = 'RETIRED'
            events.append(('RETIRED', cid, t))
    # 新しい候補（本番の近傍）
    prod_cfg = reg['production'].get('config') or {}
    n_active = sum(1 for v in reg['candidates'].values() if v['status'] == 'SHADOW')
    for where, name, gen in NEIGHBORS:
        if n_active >= MAX_ACTIVE:
            break
        cur = (prod_cfg.get(where) or {}).get(name)
        mod = __import__('engine' if where == 'patch' else 'tickets')
        eff = cur if cur is not None else getattr(mod, name, None)          # 本番で実際に効いている値
        for v in gen(cur):
            if v == cur or v == eff:
                continue
            cfg = copy.deepcopy(prod_cfg)
            if v is None:
                (cfg.get(where) or {}).pop(name, None)
            else:
                cfg.setdefault(where, {})[name] = v
            tag = v if not isinstance(v, dict) else '_'.join(f"{k}{x}" for k, x in v.items()
                                                             if not isinstance(x, dict) and x != (getattr(__import__('engine'), name).get(k)
                                                                                                    if isinstance(getattr(__import__('engine'), name), dict) else None))
            cid = f"AUTO_{name}_{tag}"
            if add(reg, cid, f"本番の近傍: {name}={json.dumps(v, ensure_ascii=False)}", cfg, 'auto-neighbor'):
                events.append(('REGISTERED', cid, {}))
                n_active += 1
                if n_active >= MAX_ACTIVE:
                    break
    # KCP-BAN: 識別力の低い成分を外す候補（近傍とは別枠で最大 KCP['max_active'] 本）
    try:
        kcp_active = sum(1 for k, v in reg['candidates'].items() if k.startswith('KCP_') and v['status'] == 'SHADOW')
        for cid, (what, cfg) in kcp_candidates(revs, reg['production'].get('config') or {}).items():
            if kcp_active >= KCP['max_active']:
                break
            if add(reg, cid, what, cfg, 'kcp-ban'):
                events.append(('REGISTERED', cid, {}))
                kcp_active += 1
        reg['kcp'] = {'at': _now(), 'rule': KCP, 'component_auc': kcp_table(revs)}
        import review as _rv
        reg['kiep'] = {'at': _now(), **_rv.kiep_summary(revs)}
        import governance
        reg['kag'] = {'at': _now(), 'summary': governance.summary(revs), 'meta': governance.meta(reg, revs)}
        import intel
        reg['kdp_ksp_kap'] = {'at': _now(), 'structure': intel.structure_summary(revs), 'risk': intel.risk_summary(revs),
                              'drift': intel.drift_summary(revs),
                              'rules': {'structure': intel.STRUCTURE, 'risk': intel.RISK, 'drift': intel.DRIFT}}
    except Exception as e:                                        # 較正の集計は本処理を止めない
        reg['kcp'] = {'at': _now(), 'error': f'{type(e).__name__}:{str(e)[:120]}'}
    # KIEP-BAN P0: Formula Ledger を毎晩書き、算式の SHA が変わった日を履歴に残す
    try:
        import formula_ledger
        led = formula_ledger.build()
        (Path(root) / 'formula_ledger.json').write_text(json.dumps(led, ensure_ascii=False, indent=1) + '\n')
        fh = reg.setdefault('formula_history', [])
        if not fh or fh[-1]['formula_sha'] != led['formula_sha']:
            fh.append({'at': _now(), 'formula_sha': led['formula_sha'], 'production': reg['production']['version'],
                       'implementation_sha16': led['implementation_sha16']})
    except Exception as e:
        reg['formula_ledger_error'] = f'{type(e).__name__}:{str(e)[:120]}'
    reg['history'] += [{'at': _now(), 'event': e, 'candidate': c, 'evidence': t} for e, c, t in events]
    reg['last_step'] = {'at': _now(), 'table': table}
    reg['formality_split'] = {'at': _now(), 'since': since, **split}
    try:
        reg['prereg_times'] = prereg_times(revs, reg)
    except Exception as e:                                        # 記録の集計は本処理を止めない
        reg['prereg_times'] = {'error': f'{type(e).__name__}:{str(e)[:120]}'}
    save(root, reg)
    _status_md(root, reg, table)
    for e, c, t in events:
        log('IMPROVE', e, c, json.dumps(t, ensure_ascii=False)[:200])
    return events


_OBJ_JA = {'TICKET': '券面', 'PLACE': '2・3着の捕捉', 'WINNER_RANK': '勝ち順位'}


def _cond_text(t):
    oe = t.get('objective_eval') or {}
    obj = oe.get('objective') or t.get('objective')
    head = f"[{_OBJ_JA.get(obj, obj)}] " if obj else ''
    if t.get('promote'):
        return head + ('満たす（目的別）' if str(t.get('promote_reason') or '').startswith('OBJECTIVE_') else '満たす')
    if obj in ('TICKET', 'PLACE'):
        return head + f"目的別 {oe.get('n_class', 0)}R"
    if t.get('promote_without_spread'):
        return head + '広がり不足'
    return head + ('勝ち順位不変（今の条件では昇格できない構造）' if t.get('winner_rank_invariant') else '')


def _status_md(root, reg, table):
    p = reg['production']
    L = ['# ばんえい 改善の状況（自動）', '',
         f"- 本番: {p['version']}（{p['id']}、{p.get('since') or '初版'}から）",
         f"- 昇格条件（{PROMOTE['registered_at']} 登録・固定）: 同じ本番のもとで {PROMOTE['min_races']}R 以上、勝ち馬の評価順位が"
         f"片側{int(PROMOTE['alpha'] * 100)}%（候補数で割る）で本番より良い、3着内馬の捕捉が {PROMOTE['top3_tol']} 以上悪くない、"
         f"最高1本を除いた回収率が {PROMOTE['pfs_ex_top1_tol']} ポイント以上悪くない、"
         f"比較に入ったレースが {PROMOTE_SPREAD['min_meetings']} 開催期間以上かつ水分帯 {PROMOTE_SPREAD['min_moisture_bands']} つ以上"
         f"（{PROMOTE_SPREAD['decided']}：「2場以上」の読み替え。開催期間＝楽天の開催コードの開催回、水分帯＝DRY/MID/WET）。"
         "満たせば自動昇格、PREV が勝てば自動で戻す。"
         f"{RETIRE_AT}R で昇格しない候補は引退。",
         f"- 目的別の判定（{OBJECTIVE_CLASS['decided']}、{OBJECTIVE_CLASS['registered_at']} 登録・固定、この時刻より後に発走したレースだけ）: "
         "券面（TICKET：tpatch だけの候補）は純収支の差が開催日の塊で片側に有意に良く、勝ち順位の平均差 +0.10 以内・3着内捕捉差 −0.05 以上・"
         "最高1本除き回収率が本番以上。2・3着の捕捉（PLACE：2・3着の列だけの設定）は3着内捕捉の差が片側に有意に良く、勝ち順位の平均差 +0.10 以内・"
         "最高1本除き回収率が本番 −5 ポイント以上。どちらも 100R・2開催期間・水分帯2つ・候補数で割った有意水準は同じ。"
         "引退は目的別に数えたレースで判定。それ以外の候補（勝ち順位）は上の従来の条件のまま。",
         f"- 2・3着の捕捉の主要評価（{OBJECTIVE_CLASS['PLACE']['primary_registered_at']} から、司令部3 12/16 P0-2）: "
         "3着内捕捉（複勝上位5頭）ではなく、頭数で補正した 2着∈P2・3着∈P3（place_capture_excess）。3着内捕捉は −0.05 までの悪化しない条件に残す。"
         "回収率が計算できない・役割の記録が無いレースは合格にしない。",
         f"- 複数の候補が同じ夜に合格したとき（{SELECTION['registered_at']} から、司令部3 12/16 P0-1）: 資金の安全弁の PREV を最優先、"
         "次に合格の強さ（主要評価の境界を越えた幅÷ブートストラップの標準偏差）、次に勝ち順位の平均差。選ばれなかった合格候補は記録して比べ直す。",
         f"- 資金の安全弁の判定は登録（{ROLLBACK_MONEY['registered_at']}）より後に発走したレースだけ（司令部3 12/16 P0-3）。"
         "登録前の比較・同額換算の差・最高1本を除いた差は参考として記録する。", '',
         '| 候補 | 内容 | R | 順位差(平均) | 上側 | 3着内捕捉差 | 回収率(最高1本除く) 本番→候補 | 開催期間・水分帯 | 昇格条件 |',
         '|---|---|---|---|---|---|---|---|---|']
    for cid, t in sorted(table.items()):
        c = reg['candidates'].get(cid, {})
        L.append(f"| {cid} | {c.get('what', '')} | {t.get('n', 0)} | {t.get('mean_rank_diff', '')} | {t.get('upper', '')} | "
                 f"{t.get('top3_diff', '')} | {t.get('pfs_ex_top1_base', '')}→{t.get('pfs_ex_top1_cand', '')} | "
                 f"{len(t.get('meetings') or [])}期間・{'/'.join(t.get('moisture_bands') or []) or '-'} | "
                 f"{_cond_text(t)} |")
    fs = reg.get('formality_split') or {}
    if fs.get('production'):
        L += ['', '## 正式（FORMAL）と参考（REFERENCE）を分けた集計（記録のみ）', '',
              '上の表は両方を含む従来の数え方で、昇格・引退・戻す判定もそのまま。ここでは情報源が欠けたレースの影響だけを見る。', '',
              '| 区分 | R | 投資 | 払戻 | 回収率 | 三連複 | 三連単 |', '|---|---|---|---|---|---|---|']
        L += [f"| {k} | {d['races']} | {d['stake']:,}円 | {d['return']:,}円 | {d['pfs']}% | {d['trio_hit']} | {d['exact_hit']} |"
              for k, d in sorted(fs['production'].items())]
        L += ['', '| 候補 | 全部の R・順位差 | 正式だけの R・順位差 | 正式だけの回収率(最高1本除く) 本番→候補 | 条件（全部／正式だけ） |', '|---|---|---|---|---|']
        yn = lambda v: '満たす' if v else '—'
        L += [f"| {cid} | {table[cid].get('n', 0)}・{table[cid].get('mean_rank_diff', '')} | {d.get('n') or 0}・{d.get('mean_rank_diff')} | "
              f"{d.get('pfs_ex_top1_base')}→{d.get('pfs_ex_top1_cand')} | {yn((fs.get('all_promote') or {}).get(cid))}／{yn(d.get('promote'))} |"
              for cid, d in sorted((fs.get('candidates') or {}).items()) if cid in table]
    pt = reg.get('prereg_times') or {}
    rows = [(cid, d) for cid, d in sorted(pt.items()) if isinstance(d, dict) and cid in table]
    if rows:
        L += ['', '## 事前登録の時刻（B5、証拠のみ）', '',
              'queue＝candidates_queue.json に入った main の commit 時刻。registry 取り込みは夜の反省会の後になることがあり、'
              '事前登録の時刻としては読まない。前向き比較は「前向きの起点」（queue の commit 時刻、不明なら最初の影の凍結）より後に凍結した影だけを数える。'
              '凍結時刻の無い古い記録は従来の規則（設定の指紋の一致、指紋も無ければ登録より後に発走したレース）で数える。', '',
              '| 候補 | queue（main commit） | registry 取り込み | 最初の影の凍結 | 前向きの起点 | 凍結時刻なしの記録 |', '|---|---|---|---|---|---|']
        L += [f"| {cid} | {d.get('queued_at') or '不明'}{' ' + d['queued_commit'] if d.get('queued_commit') else ''} | "
              f"{d.get('registered') or ''}{'（影の凍結より後）' if d.get('registered_after_first_shadow') else ''} | "
              f"{d.get('first_shadow_frozen_at') or ''} | {d.get('forward_from') or ''} | {d.get('shadow_rows_without_frozen_at') or 0} |"
              for cid, d in rows]
    sf = [(cid, t) for cid, t in sorted(table.items()) if isinstance(t, dict) and 'strict_forward_n' in t]
    if sf:
        L += ['', '## 厳密な前向き比較の検収（司令部3 2026-12-09 §3）', '',
              'R は従来の数え方。このうち、事前登録（queue の commit 時刻、無ければ registry 登録）≤ 凍結 < 発走 を'
              'オフセット付きの日時で満たし、候補・本番とも設定の指紋が一致するレースを STRICT、足りないものを LEGACY とする。'
              '影の候補の昇格・引退は STRICT だけで数える（Owner 2026-12-18、OD-BAN-20261209-STRICT-FORWARD）。昇格前の本番へ戻す判定（PREV）は従来の数え方のまま。'
              'STRICT は時刻と指紋の整合だけで、Git 履歴・原本署名の認証ではない。', '',
              '| 候補 | R | STRICT | LEGACY | LEGACY の理由（件数） |', '|---|---|---|---|---|']
        L += [f"| {cid} | {t.get('n_counts_forward', t.get('n', 0))} | {t['strict_forward_n']} | {t['legacy_forward_n']} | "
              f"{'、'.join(f'{r} {v}' for r, v in (t.get('legacy_reasons') or {}).items()) or '—'} |" for cid, t in sf]
        pr = [(cid, t) for cid, t in sf if 'pair_receipt_n' in t]
        if pr:
            L += ['', '### 対の Receipt（司令部3 2026-12-10 §5、記録のみ）', '',
                  'STRICT のうち、BASE と候補の対が同じレース・同じ有効Rev・同じ凍結時刻・同じ算式の版・同じ発走前入力の指紋で結ばれ、'
                  '重複がないもの。原本・Git 履歴・署名の認証ではない。2026-12-10 以前の影には算式・入力の指紋が無いため未認証になる。', '',
                  '| 候補 | STRICT | 対の Receipt 整合 | 未認証の理由（件数） |', '|---|---|---|---|']
            L += [f"| {cid} | {t['strict_forward_n']} | {t['pair_receipt_n']} | "
                  f"{'、'.join(f'{r} {v}' for r, v in (t.get('pair_receipt_reasons') or {}).items()) or '—'} |" for cid, t in pr]
    k = reg.get('kcp') or {}
    if k.get('component_auc'):
        L += ['', '## KCP-BAN 指数の成分の識別力（毎晩更新）', '',
              f"0.5＝識別なし。{KCP['min_races']}R 以上で 3着内 AUC が {KCP['auc_top3_below']} 未満の成分は、"
              f"重みを0にする影の候補（KCP_ABLATE_*）を自動登録（同時に最大{KCP['max_active']}本）。pop は人気の基準線。", '',
              '| 成分 | R | 3着内 AUC | 1着 AUC |', '|---|---|---|---|']
        L += [f"| {c} | {d['races']} | {d['auc_top3']} | {d['auc_win']} |"
              for c, d in sorted(k['component_auc'].items(), key=lambda kv: -(kv[1].get('auc_top3') or 0))]
    kp = reg.get('kiep') or {}
    if kp.get('components'):
        L += ['', '## KIEP-BAN 成分の健康診断（毎晩更新）', '',
              f"{kp['races']}R。単調性＝レース内で上位・中位・下位の3群に分けた3着内率（上位≥中位≥下位なら単調）。"
              "欠損率＝値の無い馬の割合。", '',
              '| 成分 | 判定R | 欠損率 | 上位 | 中位 | 下位 | 単調 |', '|---|---|---|---|---|---|---|']
        L += [f"| {c} | {d['races']} | {d['missing_rate']} | {d['top3_rate_high']} | {d['top3_rate_mid']} | {d['top3_rate_low']} | "
              f"{'○' if d['monotonic'] else '×' if d['monotonic'] is False else ''} |"
              for c, d in sorted(kp['components'].items()) if d['races']]
        rp = kp.get('redundant_pairs') or {}
        L += ['', f"- 重複（平均順位相関 |0.6| 以上）: {('、'.join(f'{p} {r}' for p, r in rp.items())) or 'なし'}",
              f"- 情報源の取得率: {('、'.join(f'{f} {r}' for f, r in (kp.get('feed_rate') or {}).items())) or '—'}"]
    x = reg.get('kdp_ksp_kap') or {}
    if x:
        L += ['', '## KDP・KSP・KAP（毎晩更新、証拠のみ）', '']
        st = x.get('structure') or {}
        if st:
            nm = {'ONE': '一強', 'TWO': '二強', 'THREE': '三強', 'MIXED': '混戦'}
            L += ['KDP レースの型（1着の点の上位差 4 以上で区切る、11/26 事前固定）', '',
                  '| 型 | R | 勝ち馬W内 | ◎1着 | 三連複 | 三連単 | 回収率 |', '|---|---|---|---|---|---|---|']
            L += [f"| {nm.get(k, k)} | {d['races']} | {d['winner_in_W']} | {d['honmei_win']} | {d['trio_hit']} | {d['exact_hit']} | {d['pfs']}% |"
                  for k, d in sorted(st.items())]
        r = x.get('risk') or {}
        if r:
            L += ['', f"KSP 仮想精算（{r['races']}R・{r['days']}開催日）: 回収率 {r['pfs']}%（最高1本除く {r['pfs_ex_top1']}%・3本除く {r['pfs_ex_top3']}%）、"
                  f"純損益 {r['net']:,}円、最大ドローダウン {r['max_drawdown']:,}円（{r['max_drawdown_races']}R）、連続不的中 最長 {r['longest_losing_streak']}R、"
                  f"的中赤字 {r['hit_but_loss']}/{r['hit_races']}R"]
            if 'var' in r:
                L += [f"- {r['note']}：仮想資金 {r['bankroll']:,}円で {r['boot_horizon_days']}開催日 → 損益の中央値 {r['median_net']:,}円、"
                      f"5% VaR {r['var']:,}円、CVaR {r['cvar']:,}円、途中で資金が尽きる割合 {r['ruin_rate']}"]
        d = x.get('drift') or {}
        if d:
            fl = '、'.join(f"{f['kind']}:{f['what']} {f['prior']}→{f['recent']}" for f in d.get('flags') or []) or 'なし'
            L += ['', f"KAP 環境変化の検知: {d['status']}"
                  + (f"（直近{d['recent_races']}R 対 それ以前{d['prior_races']}R、回収率 {d['pfs_prior']}%→{d['pfs_recent']}%、検知: {fl}）"
                     if d['status'] != 'WAITING' else f"（{d['races']}/{d['need']}R、窓がたまるまで待機）")]
    g = reg.get('kag') or {}
    if g:
        sm, mt = g.get('summary') or {}, g.get('meta') or {}
        L += ['', '## KAG-BAN 三チーム統治（Blue・Red・Purple、毎晩更新）', '',
              '発走前に凍結した記録だけで Red が機械反証（LEVEL-1、規則は 11/27 事前固定）。結果後に、その指摘が実際の最初の断線と'
              '同じ層だったか（当たり）を数える。本番は変えない。ChatGPT による独立反証（LEVEL-3）は Drive の記録を使い、応答と Owner 判断は改善の記録に残す。', '']
        if sm.get('challenges'):
            L += ['| 指摘 | 層 | 件数 | 当たり | 当たり率 | 基準率 | 倍率 |', '|---|---|---|---|---|---|---|']
            L += [f"| {cid}{'（不採用 ' + d['retired_at'][:10] + '）' if d.get('retired_at') else ''} | {d['layer']} | {d['n']} | {d['confirmed']}"
                  f" | {d['precision']} | {d.get('base_rate')} | {d.get('lift')} |"
                  for cid, d in sm['challenges'].items()]
            L += ['', '倍率＝当たり率÷基準率（指摘の有無に関係なく、その層で断線したレースの割合）。1前後の指摘は見分ける力が無く、'
                      '100R 以上でそうなら RED-5 で REJECT-WITH-REASON の候補（規則を変えるときは新しい版として登録）。']
            L += ['', f"- 指摘のあったレースの断線率 {sm['fail_rate_with_challenge']}（{sm['races_with_challenge']}R）"
                      f" 対 指摘の無いレース {sm['fail_rate_without_challenge']}（{sm['races_without_challenge']}R）"]
        else:
            L += ['- まだ発走前の指摘の記録がありません（11/28 から）']
        L += [f"- RED-5 Meta: 影の候補 {mt.get('active')}本、30R 以上本番と同じ券面のままの候補 {mt.get('inert_after_30R') or 'なし'}、"
              f"同じ設定の重複 {mt.get('duplicate_configs') or 'なし'}"]
    fh = reg.get('formula_history') or []
    if fh:
        L += [f"- 算式の版（formula_ledger.json）: {fh[-1]['formula_sha'][:12]}（{fh[-1]['at'][:10]} から、記録 {len(fh)} 版）"]
    L += ['', '## 履歴', ''] + [f"- {h['at']} {h['event']} {h['candidate']}" for h in reg['history'][-30:]]
    L += ['', '引退・不採用の候補も registry に残す。新しい候補は本番の近傍から自動で、P1仮説からは毎晩の作業で登録する。']
    (Path(root) / 'improvement_status.md').write_text('\n'.join(L) + '\n')
