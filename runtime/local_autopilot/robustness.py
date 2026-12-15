"""回収の頑健性の追加列（Drive 精読 B2・2026-11-23、証拠のみ）。

どの列も、配信・精算済みの券面と公式結果から事後に数えるだけで、券面・点数・予算・印は変えない。
出典（keibametrics-private-evidence drive_reading/gap_tracker.json の B2）:
  - KMS v1.3 Rev.1 Cross-Bet Redundancy Cost: 同じ骨格（同じ馬の組）を複数の券種で持つ追加投資額
  - 船橋 v2.0-FNB 第219・316条 Low-Payout Structure Sanity: 的中しても回収割れになる構造（損益分岐の倍率）
  - 大井 v2.3-OHI 第315〜316条 Set/Order の分離: 三連複の組は当たり三連単の着順は外れ、を別に数える
  - 地方 FORMAL-PRE-RACE Rev16 27節 Protection Burden Ratio: PROTECTION 層の資金 / 総資金
  - 地方 2026-11-21 全35R反省 P1-3: 的中赤字（的中したのに収支マイナス）
  - Drive「福島競馬場コース攻略」（n258）: 荒れ度の層ごとに PFS と的中赤字率を分けて出す。
    発走前の層は締切前に固定した出馬表の1番人気の単勝オッズ（2.0倍未満=SOLID／4.0倍未満=MID／それ以上=OPEN）、
    結果の層は三連複の払戻（1,000円以下=LOW／10,000円以下=MID／それ超=HIGH）。
  - Drive「競馬予想で始める機械学習 リメイク版」#11（n268）: 市場ミラーとの差。同じ構造・同じ点数のまま、
    予測順位 k 位の馬を締切前に固定した人気 k 位の馬へ入れ替えた券面（市場ミラー）の払戻と比べる。
    集計は Δ（実績 PFS − ミラー PFS）、レース単位 bootstrap 95%区間、実績の最高払戻1Rを除いた Δ。
  - 地方 2026-12-07 全48R反省（n343、B5）: 返還があったレースでは券種別の投資が返還前のまま。
    券種別に返還額（取消・除外の馬を含む組の購入額）と返還後の有効投資・有効投資基準の PFS を並べる。
    gone（発走しなかった馬の集合）を渡したときだけ数える。渡さなければ refund 0 として従来の列と同じ。
"""
from collections import defaultdict

UNORDERED = {'TRIO', 'QUINELLA', 'WIDE', 'PLACE', 'BRACKET_QUINELLA'}
ORDERED = {'EXACTA', 'TRIFECTA', 'WIN'}
PRIMARY = {3: 'TRIO', 2: 'QUINELLA'}      # 同じ骨格の「基本の券種」。これ以外の券種で同じ組を持つ分を追加投資と数える
UNIT = 100
PRE_LAYERS = ((2.0, 'SOLID'), (4.0, 'MID'))       # 1番人気の単勝オッズ（締切前固定）
RESULT_LAYERS = ((1000, 'LOW'), (10000, 'MID'))   # 三連複の払戻（100円あたり）


def roughness(fav_odds, payouts):
    """荒れ度の層（n258、証拠のみ）。fav_odds: 締切前に固定した1番人気の単勝オッズ。"""
    pre = None
    if fav_odds:
        pre = next((name for lim, name in PRE_LAYERS if float(fav_odds) < lim), 'OPEN')
    trio = [int(v) for v in ((payouts or {}).get('TRIO') or {}).values() if v]
    res = next((name for lim, name in RESULT_LAYERS if max(trio) <= lim), 'HIGH') if trio else None
    return {'pre_race': pre, 'fav_odds': float(fav_odds) if fav_odds else None,
            'result': res, 'trio_payout': max(trio) if trio else None}


def _key(bt, sel):
    return '-'.join(map(str, sorted(sel) if bt in UNORDERED else sel))


def mirror_map(model_order, pop_order):
    """予測 k 位 → 人気 k 位 の対応（両方に順位がある範囲だけ）。"""
    model_order = [int(x) for x in model_order or []]
    pop_order = [int(x) for x in pop_order or []]
    return {m: p for m, p in zip(model_order, pop_order)}


def market_mirror(tickets, payouts, model_order, pop_order):
    """n268 市場ミラー（証拠のみ）。券面の馬が1頭でも対応外なら None。"""
    mp = mirror_map(model_order, pop_order)
    if not tickets or not mp:
        return None
    act = mir = 0
    for t in tickets:
        bt, st = t['bet_type'], int(t.get('stake') or UNIT)
        sel = [int(x) for x in t['selection']]
        if any(h not in mp for h in sel):
            return None
        pay = (payouts.get(bt) or {}).get(_key(bt, sel))
        act += int(pay) * st // UNIT if pay else 0
        msel = [mp[h] for h in sel]
        mpay = (payouts.get(bt) or {}).get(_key(bt, msel))
        mir += int(mpay) * st // UNIT if mpay else 0
    stake = sum(int(t.get('stake') or UNIT) for t in tickets)
    return {'stake': stake, 'payout': act, 'mirror_payout': mir, 'same_as_market': all(k == v for k, v in mp.items())}


def market_mirror_missing_reason(tickets, mirror):
    """n350 市場ミラーが無いレースの理由（証拠のみ。黙って母数から落とさない）。"""
    if not mirror or not (mirror.get('pop_order') or []):
        return 'NO_PREPOST_POPULARITY'
    if not tickets:
        return 'NO_TICKETS'
    mp = mirror_map(mirror.get('model_order'), mirror.get('pop_order'))
    if not mp:
        return 'NO_RANK_MAP'
    if any(int(h) not in mp for t in tickets for h in t['selection']):
        return 'HORSE_NOT_IN_RANK_MAP'
    return 'UNKNOWN'


def mirror_summary(rows, n_boot=2000, seed=20261123):
    """rows: market_mirror() outputs. Δ = 実績PFS − ミラーPFS（pt）。"""
    import random
    rows = [r for r in rows if r and r.get('stake')]
    if not rows:
        return None

    def d(rs):
        st = sum(r['stake'] for r in rs)
        return round(100 * (sum(r['payout'] for r in rs) - sum(r['mirror_payout'] for r in rs)) / st, 1) if st else None
    st = sum(r['stake'] for r in rows)
    rng = random.Random(seed)
    boots = sorted(d([rows[rng.randrange(len(rows))] for _ in rows]) for _ in range(n_boot))
    best = max(range(len(rows)), key=lambda i: rows[i]['payout'])
    rest = rows[:best] + rows[best + 1:]
    return {'races': len(rows), 'stake': st,
            'pfs': round(100 * sum(r['payout'] for r in rows) / st, 1),
            'mirror_pfs': round(100 * sum(r['mirror_payout'] for r in rows) / st, 1),
            'delta': d(rows), 'delta_ci95': [boots[int(0.025 * n_boot)], boots[int(0.975 * n_boot) - 1]],
            'delta_without_best': d(rest) if rest else None,
            'races_same_as_market': sum(1 for r in rows if r.get('same_as_market')), 'evidence_only': True}


def race(tickets, order, payouts=None, effective_invest=None, payout=None, fav_odds=None, mirror=None, gone=None):
    """tickets: [{'bet_type', 'selection':[int], 'stake':int, 'tier':str|None}] (delivered set only).
    order: official finishing order. payouts: {'TRIO': {'4-8-14': 2120}, ...} (per 100 yen)."""
    order = [int(x) for x in order or []]
    payouts = payouts or {}
    total = sum(int(t.get('stake') or UNIT) for t in tickets)
    # 1) 券種をまたぐ同一骨格
    groups = defaultdict(list)
    for t in tickets:
        sel = [int(x) for x in t['selection']]
        if len(sel) in (2, 3):
            groups[(len(sel), frozenset(sel))].append(t)
    multi, extra = 0, 0
    for (n, _), ts in groups.items():
        kinds = {t['bet_type'] for t in ts}
        if len(kinds) < 2:
            continue
        multi += 1
        prim = PRIMARY[n] if PRIMARY[n] in kinds else sorted(kinds)[0]
        extra += sum(int(t.get('stake') or UNIT) for t in ts if t['bet_type'] != prim)
    # 2) Protection Burden Ratio（tier が券面に書かれているときだけ）
    tiers = [t.get('tier') for t in tickets]
    tier_stake = defaultdict(int)
    for t in tickets:
        tier_stake[t.get('tier') or 'UNKNOWN'] += int(t.get('stake') or UNIT)
    prot = (round(sum(int(t.get('stake') or UNIT) for t in tickets if t.get('tier') == 'PROTECTION') / total, 3)
            if total and all(tiers) else None)        # 一部でも層が不明なら出さない（自動昇格の券面は層を持たない）
    # 3) Set / Order の分離と券種別の収支
    w3 = order[:3]
    trio_bought = any(t['bet_type'] == 'TRIO' for t in tickets)
    tri_bought = any(t['bet_type'] == 'TRIFECTA' for t in tickets)
    set_hit = len(w3) == 3 and any(t['bet_type'] in ('TRIO', 'TRIFECTA') and len(t['selection']) == 3
                                   and frozenset(map(int, t['selection'])) == frozenset(w3) for t in tickets)
    order_hit = len(w3) == 3 and any(t['bet_type'] == 'TRIFECTA' and [int(x) for x in t['selection']] == w3
                                     for t in tickets)
    set_order = ('NOT_BOUGHT' if not (trio_bought or tri_bought) else 'BOTH' if order_hit
                 else 'SET_ONLY' if set_hit else 'NONE')
    gone = {int(x) for x in gone or []}
    by_type = defaultdict(lambda: {'points': 0, 'stake': 0, 'payout': 0, 'refund': 0})
    for t in tickets:
        bt, st = t['bet_type'], int(t.get('stake') or UNIT)
        b = by_type[bt]
        b['points'] += 1
        b['stake'] += st
        sel = [int(x) for x in t['selection']]
        if gone & set(sel):          # n343 返還（払戻には数えない）
            b['refund'] += st
            continue
        pay = (payouts.get(bt) or {}).get(_key(bt, sel))
        if pay:
            b['payout'] += int(pay) * st // UNIT
    for b in by_type.values():
        b['pfs'] = round(100 * b['payout'] / b['stake'], 1) if b['stake'] else None
        b['effective_stake'] = b['stake'] - b['refund']
        b['pfs_effective'] = round(100 * b['payout'] / b['effective_stake'], 1) if b['effective_stake'] else None
    # 5) 同じ点数を無作為に選んだときの期待払戻（ヌルモデル、Drive「確率シミュレーション大学」第3・7・8講）：
    #    券種ごとに 点数 / 全組合せ数 × その券種の払戻合計。出走頭数は着順の頭数（取消は除かれる）
    nf = len(order)
    combos = {'WIN': nf, 'PLACE': nf, 'QUINELLA': nf * (nf - 1) // 2, 'WIDE': nf * (nf - 1) // 2,
              'EXACTA': nf * (nf - 1), 'TRIO': nf * (nf - 1) * (nf - 2) // 6, 'TRIFECTA': nf * (nf - 1) * (nf - 2)}
    rnd, rnd_ok = 0.0, bool(by_type)
    for k, b in by_type.items():
        c = combos.get(k)
        if not c or k not in payouts:
            rnd_ok = False
            continue
        rnd += b['points'] / c * sum(int(v) for v in payouts[k].values()) * (b['stake'] / b['points']) / UNIT
    # 4) 低配当構造：1点の的中で収支が合うのに必要な倍率と、実際の的中の倍率
    eff = (total - sum(b['refund'] for b in by_type.values())) if effective_invest is None else effective_invest
    pay = sum(b['payout'] for b in by_type.values()) if payout is None else payout
    mm = (market_mirror(tickets, payouts, mirror.get('model_order'), mirror.get('pop_order')) if mirror else None)
    return {
        'points': len(tickets), 'stake': total,
        'cross_bet_redundancy': {'skeletons_in_two_or_more_bet_types': multi, 'extra_stake': extra,
                                 'extra_share': round(extra / total, 3) if total else None},
        'protection_burden_ratio': prot, 'stake_by_tier': dict(tier_stake),
        'set_order': set_order,
        'by_bet_type': {k: dict(v) for k, v in sorted(by_type.items())},
        'low_payout': {'break_even_multiple': round(eff / UNIT, 1) if eff else None,
                       'hit': bool(pay), 'hit_multiple': round(pay / UNIT, 1) if pay else None,
                       'hit_but_loss': bool(pay and eff and pay < eff)},
        'random_same_points': {'expected_payout': round(rnd) if rnd_ok else None, 'field': nf},
        'roughness': dict(roughness(fav_odds, payouts), effective_invest=eff, payout=pay),
        'market_mirror': mm,
        'market_mirror_missing': None if mm else market_mirror_missing_reason(tickets, mirror),
        'evidence_only': True,
    }


def aggregate(rows, keys=None):
    """rows: list of race() outputs (None skipped). Sums for the daily / period summary.
    keys: optional race IDs aligned with rows (n350: races without a market mirror are listed by ID and reason)."""
    keys = list(keys) if keys is not None else [None] * len(rows)
    paired = [(r, k) for r, k in zip(rows, keys) if r]
    rows = [r for r, _ in paired]
    miss = [{'race': k, 'reason': r.get('market_mirror_missing') or 'NOT_RECORDED'} for r, k in paired if not r.get('market_mirror')]
    if not rows:
        return None
    stake = sum(r['stake'] for r in rows)
    extra = sum(r['cross_bet_redundancy']['extra_stake'] for r in rows)
    pb = [(r['protection_burden_ratio'], r['stake']) for r in rows if r['protection_burden_ratio'] is not None]
    so = defaultdict(int)
    bt = defaultdict(lambda: {'points': 0, 'stake': 0, 'payout': 0, 'refund': 0, 'refund_races': 0})
    for r in rows:
        so[r['set_order']] += 1
        for k, v in r['by_bet_type'].items():
            for f in ('points', 'stake', 'payout'):
                bt[k][f] += v[f]
            bt[k]['refund'] += v.get('refund') or 0
            bt[k]['refund_races'] += bool(v.get('refund'))
    for v in bt.values():
        v['pfs'] = round(100 * v['payout'] / v['stake'], 1) if v['stake'] else None
        v['effective_stake'] = v['stake'] - v['refund']
        v['pfs_effective'] = round(100 * v['payout'] / v['effective_stake'], 1) if v['effective_stake'] else None
    hits = [r for r in rows if r['low_payout']['hit']]
    rr = [r for r in rows if (r.get('random_same_points') or {}).get('expected_payout') is not None]
    rs = sum(r['stake'] for r in rr)
    act = sum(sum(v['payout'] for v in r['by_bet_type'].values()) for r in rr)
    lay = {'pre_race': defaultdict(lambda: {'races': 0, 'invest': 0, 'payout': 0, 'hit_races': 0, 'hit_but_loss_races': 0}),
           'result': defaultdict(lambda: {'races': 0, 'invest': 0, 'payout': 0, 'hit_races': 0, 'hit_but_loss_races': 0})}
    for r in rows:
        rg = r.get('roughness') or {}
        for dim in ('pre_race', 'result'):
            b = lay[dim][rg.get(dim) or 'UNKNOWN']
            b['races'] += 1
            b['invest'] += rg.get('effective_invest') or 0
            b['payout'] += rg.get('payout') or 0
            b['hit_races'] += bool(r['low_payout']['hit'])
            b['hit_but_loss_races'] += bool(r['low_payout']['hit_but_loss'])
    by_rough = {dim: {k: dict(v, pfs=round(100 * v['payout'] / v['invest'], 1) if v['invest'] else None,
                              hit_but_loss_rate=round(v['hit_but_loss_races'] / v['hit_races'], 3) if v['hit_races'] else None)
                      for k, v in sorted(d.items())} for dim, d in lay.items()}
    return {'races': len(rows), 'stake': stake, 'by_roughness': by_rough,
            'market_mirror': mirror_summary([r.get('market_mirror') for r in rows]),
            'market_mirror_missing': {'races': len(miss), 'of': len(rows), 'list': miss},
            'cross_bet_extra_stake': extra, 'cross_bet_extra_share': round(extra / stake, 3) if stake else None,
            'protection_burden_ratio': round(sum(p * s for p, s in pb) / sum(s for _, s in pb), 3) if pb else None,
            'protection_races': len(pb),
            'set_order': dict(so), 'by_bet_type': {k: dict(v) for k, v in sorted(bt.items())},
            'hit_races': len(hits), 'hit_but_loss_races': sum(1 for r in hits if r['low_payout']['hit_but_loss']),
            'random_same_points': {'races': len(rr), 'pfs': round(100 * sum(r['random_same_points']['expected_payout'] for r in rr) / rs, 1) if rs else None,
                                   'actual_pfs_same_races': round(100 * act / rs, 1) if rs else None},
            'mean_break_even_multiple': round(sum(r['low_payout']['break_even_multiple'] or 0 for r in rows) / len(rows), 1),
            'evidence_only': True}


def line(a):
    if not a:
        return '- 回収の頑健性（B2・証拠のみ）：対象なし'
    bt = '／'.join(f"{k} {v['points']}点 PFS {v['pfs']}%"
                  + (f"（返還 {v['refund']:,}円・{v.get('refund_races', 0)}R、返還後の有効投資 {v['effective_stake']:,}円で PFS {v['pfs_effective']}%）"
                     if v.get('refund') else '')
                  for k, v in a['by_bet_type'].items())
    so = a['set_order']
    return (f"- 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 {a['cross_bet_extra_stake']:,}円"
            f"（{(a['cross_bet_extra_share'] or 0) * 100:.1f}%）／保護層の資金比率 {a['protection_burden_ratio']}"
            f"（{a['protection_races']}R）／組だけ的中（三連単は外れ）{so.get('SET_ONLY', 0)}R・着順まで的中 {so.get('BOTH', 0)}R"
            f"／的中 {a['hit_races']}R のうち的中赤字 {a['hit_but_loss_races']}R／損益分岐の倍率 平均 {a['mean_break_even_multiple']}倍"
            f"／同じ点数を無作為に選んだ場合の期待PFS {(a.get('random_same_points') or {}).get('pfs')}%（同じ{(a.get('random_same_points') or {}).get('races')}Rの実績 {(a.get('random_same_points') or {}).get('actual_pfs_same_races')}%）"
            f"／券種別 {bt}"
            + ('／荒れ度（発走前・1番人気オッズ）' + '／'.join(f"{k} {v['races']}R PFS {v['pfs']}% 的中赤字 {v['hit_but_loss_races']}/{v['hit_races']}"
                                             for k, v in (a.get('by_roughness') or {}).get('pre_race', {}).items())
               if a.get('by_roughness') else '')
            + (lambda m: f"／市場ミラーとの差 {m['races']}R：実績 {m['pfs']}% − ミラー {m['mirror_pfs']}% = Δ {m['delta']}pt"
                         f"（95%区間 {m['delta_ci95'][0]}〜{m['delta_ci95'][1]}、最高1R除き {m['delta_without_best']}pt）"
               if m else '')(a.get('market_mirror'))
            + (lambda x: (f"／市場ミラー対象外 {x['races']}/{x['of']}R（" + '、'.join(
                f"{i['race'] or '?'} {i['reason']}" for i in x['list'][:12]) + ('…' if x['races'] > 12 else '') + '）')
               if x and x.get('races') else '')(a.get('market_mirror_missing')))
