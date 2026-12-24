"""(l) 来ない馬の識別（NEP）の人気版の事後研究（2026-12-24 開催の無い日の作業）。

12/23 の (f)（ltr_nar.py）で「単勝人気の下から2頭」の誤除外が NAR の保留 2,112R で 9.6%（q＝0.81）だったのを受け、
公開の凍結済み記録（challengers.reference_races）で、本番の設定（MKT50）のもとの
  (1) 人気の下から k 頭の誤除外率（1着・2着・3着ごと）・q（外した馬が全頭4着以下だったレースの割合）・
      その馬が本番で役割（W/P2/P3）を持っていた数・本番の券に入っていた数
  (2) その馬を順位の最下位へ移して同じ30点で作り直した券面（engine.NEP_RULE={'pop_bottom': k}）の参考値と、
      最高1本を除いた差・開催日の前半／後半・開催日単位のブートストラップ
を出す。結果を見た後の値なので、前向きの比較・昇格には数えない。確率・EV は出さない。本番は不変。
"""
import random
import sys

import challengers
import engine


def exclusion_table(root, production, ks=(1, 2, 3)):
    races = challengers.reference_races(root)
    out = {}
    for k in ks:
        t = {'races': 0, 'excluded': 0, 'in_top3': 0, 'first': 0, 'second': 0, 'third': 0, 'q_races': 0,
             'had_role': 0, 'in_tickets': 0}
        for _day, _key, rec, res in races:
            try:
                ev, tk = challengers.replay(rec, production or {})
            except Exception:
                continue
            b = engine.nep_pop_bottom(ev['rows'], k)
            if not b:
                continue
            o = list(res['order'][:3])
            t['races'] += 1
            t['excluded'] += len(b)
            for i, name in enumerate(('first', 'second', 'third')):
                t[name] += o[i] in b
            t['in_top3'] += sum(1 for x in b if x in o)
            t['q_races'] += not any(x in o for x in b)
            t['had_role'] += sum(1 for r in ev['rows'] if r['no'] in b
                                 and (r.get('role_w') or r.get('role_p2') or r.get('role_p3')))
            used = {x for g in list(tk['trio']) + list(tk['exact']) + list(tk.get('exacta') or []) for x in g}
            t['in_tickets'] += sum(1 for x in b if x in used)
        t['miss_rate'] = round(t['in_top3'] / t['excluded'], 3) if t['excluded'] else None
        t['q'] = round(t['q_races'] / t['races'], 3) if t['races'] else None
        out[k] = t
    return out


def robustness(ref, seed=1, n_boot=2000):
    """reference(..., keep_rows=True) → 払戻の差の集中・前半後半・開催日単位のブートストラップ（90%）。"""
    rows = ref['rows']
    diffs = [x['return_cand'] - x['return_base'] for x in rows]
    if not diffs:
        return {'races': 0}
    byday = {}
    for x, d in zip(rows, diffs):
        byday[x['day']] = byday.get(x['day'], 0) + d
    days = sorted(byday)
    h = len(days) // 2
    rnd = random.Random(seed)
    boots = sorted(sum(byday[rnd.choice(days)] for _ in days) for _ in range(n_boot))
    return {'races': len(diffs), 'net': sum(diffs), 'net_ex_top1': sum(diffs) - max(diffs),
            'races_up': sum(d > 0 for d in diffs), 'races_down': sum(d < 0 for d in diffs),
            'first_half': sum(byday[d] for d in days[:h]), 'second_half': sum(byday[d] for d in days[h:]),
            'day_boot_90': [boots[int(0.05 * n_boot)], boots[int(0.95 * n_boot) - 1]]}


def study(root, production, ks=(1, 2, 3), ref_ks=(1, 2)):
    out = {'note': '結果既知の参考値（公開の凍結済み合成値の再計算）。前向きの比較・昇格には数えない',
           'exclusion': exclusion_table(root, production, ks), 'reference': {}}
    for k in ref_ks:
        ref = challengers.reference(root, {'patch': {'NEP_RULE': {'pop_bottom': k}}}, production=production, keep_rows=True)
        if ref is None:
            continue
        out['reference'][k] = {'all': ref['all'], 'robustness': robustness(ref)}
    return out


if __name__ == '__main__':
    import json
    print(json.dumps(study(sys.argv[1], {'patch': {'MARKET_W': 0.5}}), ensure_ascii=False, indent=1, default=str))
