# ばんえい 反省会 2026-12-28

- 精算 12R（締切超過 0R）／投資 34,600円・払戻 18,480円・PFS 53.4%（最高配当1本を除くと 33.9%）
- 三連複 的中 6R・PFS 42.0%／三連単 的中 2R・PFS 69.2%
- ◎ 1着 3・3着内 5／勝ち馬∈W 10・2着∈P2 9・3着∈P3 10
- 最初の断線: {'ROLE': 2, 'NONE': 2, 'HEAD-P2-TERMINAL': 1, 'PAIR-P3-TERMINAL': 4, 'EXACT': 3}／原因コード: {'C2': 2, 'C3': 5, 'C4': 3}
- 断線の多層記録（欠けた層ごとのレース数）: {'HORSE': 3, 'ROLE_W': 2, 'ROLE_P2': 3, 'ROLE_P3': 2, 'TRIO': 6, 'HEAD': 8, 'ORDERED_PAIR': 9, 'THIRD': 9}／最初の欠損: {'ROLE_W': 2, 'NONE': 2, 'HORSE': 3, 'ROLE_P2': 1, 'TRIO': 2, 'ORDERED_PAIR': 1, 'ROLE_P3': 1}／同着 0R
- 変換ファネル: 勝ち馬∈W 10 → 1-2着の組 11 → 三連複 6 → 三連単 2 → 収支プラス 3／的中したが投資割れ 3／一極集中 9・最多出現馬が3着外 5／勝ち馬が券面に無いまま買った 0R（0円）
- 1-2着の組を持っていた券（EXACTA 馬単券／TRIFECTA_ONLY 三連単のみ／TRIO_ONLY 三連複のみ）: {'TRIO_ONLY': 9, 'TRIFECTA_ONLY': 2}
- 圧縮で消えた勝ち筋: 着順の組が役割の全組合せにあった 5R のうち、30点に収める段階（組み立て・圧縮。内訳は次の行の NOT_FORMED／REMOVED）で三連複から外れた 2R・三連単から外れた 3R
- 着順の組の経路（SELECTED 買った／REMOVED 圧縮で削除／NOT_FORMED 組み立てで作られず／OUT_OF_ROLE 役割外）: 三連複 {'SELECTED': 6, 'OUT_OF_ROLE': 4, 'NOT_FORMED': 2}・三連単 {'OUT_OF_ROLE': 6, 'SELECTED': 2, 'NO_EXACT': 1, 'NOT_FORMED': 3}／役割外の馬で拾った当たり 3R／三連複を無順序の役割集合で数えた経路 {'SELECTED': 6, 'OUT_OF_ROLE': 2, 'NOT_FORMED': 4}
- 役割集合と券面の構造監査（結果を使わない）: 集合外の券 三連単 18点・三連複 32点（11R）／役割の組で買わず削除記録も無い三連単 0組
- 役割の組の外の券・未採択の組の理由（12R、記録のみ）: 組の外 {'OUTSIDE_ROLE_ANA_MARK': 6, 'OUTSIDE_ROLE_EXACT_CLOSURE': 17, 'OUTSIDE_ROLE_FORMATION': 27}（理由なし 0点）／未採択 {'NOT_SELECTED_AXIS': 216, 'NOT_SELECTED_COLUMN_LIMIT': 200, 'NOT_SELECTED_COMPRESSION': 86, 'NOT_SELECTED_HEAD_LIMIT': 850, 'NOT_SELECTED_NO_EXACT_SHAPE': 120}
- P0/P1: {'P1:ROLE_W_MISS': 2, 'P1:XDI_FINISHER': 5, 'P1:ROLE_P2_MISS': 3, 'P1:COMPRESSION_LOSS': 2, 'P1:ROLE_P3_MISS': 2}
- 成分の識別力（KCP-BAN CAL-01、3着内 AUC／1着 AUC、0.5＝識別なし、pop＝人気の基準線）: bsi 0.834/0.828（12R）、pop 0.729/0.809（12R）、place_score 0.68/0.794（12R）、cci 0.675/0.712（12R）、tpi 0.663/0.774（12R）、win_score 0.642/0.765（12R）、isv 0.638/0.706（12R）、lis 0.595/0.704（6R）、front_bonus 0.557/0.465（12R）、jbr 0.541/0.677（12R）、bta 0.538/0.696（12R）、wda 0.501/0.455（12R）、mpa 0.446/0.385（12R）、brs 0.436/0.516（12R）
- 役割の被覆（的中率／無作為基準・平均頭数）: W 83%／43%・4.17頭・P2 75%／62%・6.0頭・P3 83%／74%・7.25頭
- 上位2頭の得点差（中央値 3.92）: 差が小さい 6R の◎1着 1／差が大きい 6R の◎1着 2
- 人気薄（6番人気以下）の3着内 10頭の走路: 内側1〜5 70%（3着内の全馬 53%）
- 回収の頑健性（購入 12R）: 上位払戻を除いた PFS 1R除き 33.9%・2R除き 23.4%・3R除き 14.0%／収支プラス 3R／最長連敗 4R
- 水分帯別（R・◎1着・◎3着内・勝ち馬∈W・PFS）: WET 12R・3・5・10・53.4%
- ◎の人気帯別（R・◎1着・◎3着内・PFS）: 1番人気 3R・0・1・10.0%／2-3番人気 7R・3・4・87.3%／4-6番人気 2R・0・0・0.0%
- 情報充足帯別（DCR平均：R・◎1着・◎3着内・勝ち馬∈W・TPI欠け頭数・PFS）: 85+ 12R・3・5・10・0・53.4%
- W の頭数別（R・勝ち馬∈W・2着∈P2・PFS）: W4+頭 12R・10・9・53.4%
- 確信度×W の頭数（上位2頭の得点差 中央値 3.92：R・勝ち馬∈W・PFS）: 差が大きい・W2+ 6R・5・59.8%／差が小さい・W2+ 6R・5・46.9%
- 実1〜3着馬の指数順位（着順：指数 平均順位・1位・3位内・5位内／件数）: 1着 勝 2.5・4・9・12/12・連 2.33・5・9・12/12・穴 3.08・4・7・10/12／2着 勝 4.5・2・6・7/12・連 4.42・2・5・7/12・穴 4.75・3・4・8/12／3着 勝 5.17・0・2・7/12・連 5.0・0・4・7/12・穴 5.08・0・4・7/12
- レース内で全頭同値だった成分（成分：同値R/判定R・未判定R）: idx 0/0・12／lis 6/12・0／adf 12/12・0／bwl 11/12・0／cpu 10/12・0／dcr 12/12・0
- 組合せオッズの取得完全性（C(n,3)/P(n,3) と件数照合、INCOMPLETE は投資割れ分析から除外）: 12R・{'COMPLETE': 12}／欠け 三連複 0組・三連単 0組
- 軸への依存（軸の頭数：R・軸を含む券の平均割合・全軸3着内・軸依存の券が全損・その点数・二頭とも3着外）: 1頭軸 9R・100%・5・4R・113点・0R／2頭軸 3R・25%・0・3R・23点・1R
- 直前2時点のオッズ（見直しのあった 12R）: 売れた馬 56頭のうち3着内 18／売れなかった馬 60頭のうち3着内 17／勝ち馬の動き {'short': 6, 'drift': 6}／◎の動き {'none': 1, 'short': 9, 'drift': 2}
- 直前見直し（修正版のレース）: Rev1 14,850/31,500円 → Rev2 18,170/31,700円

| R | 着順 | ◎ | 結果 | PFS | 断線 | 原因 | 一番の問題 | P0/P1 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5-9-1 | 9 | 三連複 | 30.0 | ROLE | C2 | P1:ROLE_W_MISS | P1:ROLE_W_MISS P1:XDI_FINISHER |
| 2 | 8-4-5 | 8 | 三連単 | 137.9 | NONE |  | OK |  |
| 3 | 9-5-6 | 2 |  | 0.0 | HEAD-P2-TERMINAL | C3 | P1:ROLE_P2_MISS | P1:ROLE_P2_MISS P1:XDI_FINISHER |
| 4 | 6-7-8 | 1 |  | 0.0 | PAIR-P3-TERMINAL | C3 | P1:ROLE_P2_MISS | P1:ROLE_P2_MISS P1:XDI_FINISHER |
| 5 | 7-1-5 | 3 |  | 0.0 | PAIR-P3-TERMINAL | C3 | P1:COMPRESSION_LOSS | P1:XDI_FINISHER P1:COMPRESSION_LOSS |
| 6 | 10-4-1 | 6 |  | 0.0 | PAIR-P3-TERMINAL | C3 | P1:COMPRESSION_LOSS | P1:COMPRESSION_LOSS |
| 7 | 2-1-7 | 2 | 三連単 | 275.4 | NONE |  | OK |  |
| 8 | 9-2-3 | 5 | 三連複 | 82.7 | EXACT | C4 | P1:ROLE_P2_MISS | P1:ROLE_P2_MISS P1:XDI_FINISHER |
| 9 | 2-1-10 | 2 | 三連複 | 108.3 | EXACT | C4 | OK |  |
| 10 | 9-2-8 | 10 |  | 0.0 | PAIR-P3-TERMINAL | C3 | P1:ROLE_P3_MISS | P1:ROLE_P3_MISS |
| 11 | 4-2-8 | 2 | 三連複 | 10.7 | EXACT | C4 | P1:ROLE_P3_MISS | P1:ROLE_P3_MISS |
| 12 | 8-2-6 | 9 |  | 0.0 | ROLE | C2 | P1:ROLE_W_MISS | P1:ROLE_W_MISS |

本番の数値は手で変えない。影の候補式と未知のレースで比べ、事前に固定した条件（registry.PROMOTE：同じ本番で100R以上ほか＋registry.PROMOTE_SPREAD：2開催期間以上かつ水分帯2つ以上、Owner 2026-12-07 決定8）を満たせば自動昇格、悪化すれば自動で戻す。P0のコード欠陥は夜間の自動作業で修正する。
