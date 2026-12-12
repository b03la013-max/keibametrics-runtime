# ばんえい 反省会 2026-12-12

- 精算 12R（締切超過 0R）／投資 34,000円・払戻 5,250円・PFS 15.4%（最高配当1本を除くと 2.7%）
- 三連複 的中 2R・PFS 32.8%／三連単 的中 0R・PFS 0.0%
- ◎ 1着 1・3着内 4／勝ち馬∈W 5・2着∈P2 9・3着∈P3 7
- 最初の断線: {'ROLE': 7, 'PAIR-P3-TERMINAL': 3, 'HEAD-P2-TERMINAL': 1, 'EXACT': 1}／原因コード: {'C1': 7, 'C3': 4, 'C4': 1}
- 断線の多層記録（欠けた層ごとのレース数）: {'HORSE': 3, 'ROLE_W': 7, 'ROLE_P2': 3, 'ROLE_P3': 5, 'TRIO': 10, 'HEAD': 11, 'ORDERED_PAIR': 12, 'THIRD': 12}／最初の欠損: {'ROLE_W': 5, 'HORSE': 3, 'ROLE_P3': 1, 'HEAD': 1, 'TRIO': 2}／同着 0R
- 変換ファネル: 勝ち馬∈W 5 → 1-2着の組 6 → 三連複 2 → 三連単 0 → 収支プラス 1／的中したが投資割れ 1／一極集中 12・最多出現馬が3着外 8／勝ち馬が券面に無いまま買った 1R（2,800円）
- 1-2着の組を持っていた券（EXACTA 馬単券／TRIFECTA_ONLY 三連単のみ／TRIO_ONLY 三連複のみ）: {'TRIO_ONLY': 6}
- 圧縮で消えた勝ち筋: 着順の組が役割の全組合せにあった 3R のうち、30点に収める段階（組み立て・圧縮。内訳は次の行の NOT_FORMED／REMOVED）で三連複から外れた 2R・三連単から外れた 3R
- 着順の組の経路（SELECTED 買った／REMOVED 圧縮で削除／NOT_FORMED 組み立てで作られず／OUT_OF_ROLE 役割外）: 三連複 {'OUT_OF_ROLE': 8, 'SELECTED': 2, 'NOT_FORMED': 2}・三連単 {'OUT_OF_ROLE': 9, 'NOT_FORMED': 3}／役割外の馬で拾った当たり 1R
- 役割集合と券面の構造監査（結果を使わない）: 集合外の券 三連単 18点・三連複 31点（11R）／役割の組で買わず削除記録も無い三連単 0組
- 役割の組の外の券・未採択の組の理由（12R、記録のみ）: 組の外 {'OUTSIDE_ROLE_ANA_MARK': 11, 'OUTSIDE_ROLE_EXACT_CLOSURE': 18, 'OUTSIDE_ROLE_FORMATION': 20}（理由なし 0点）／未採択 {'NOT_SELECTED_AXIS': 195, 'NOT_SELECTED_COLUMN_LIMIT': 150, 'NOT_SELECTED_HEAD_LIMIT': 866}
- P0/P1: {'P1:ROLE_W_MISS': 7, 'P1:ROLE_P2_MISS': 3, 'P1:ROLE_P3_MISS': 5, 'P1:XDI_FINISHER': 4, 'P1:COMPRESSION_LOSS': 2}
- 成分の識別力（KCP-BAN CAL-01、3着内 AUC／1着 AUC、0.5＝識別なし、pop＝人気の基準線）: front_bonus 0.646/0.654（9R）、bsi 0.583/0.473（12R）、pop 0.579/0.583（12R）、wda 0.566/0.486（12R）、place_score 0.559/0.504（12R）、isv 0.558/0.58（12R）、mpa 0.552/0.588（12R）、tpi 0.533/0.492（12R）、cci 0.531/0.541（12R）、win_score 0.512/0.421（12R）、jbr 0.49/0.441（12R）、bta 0.449/0.342（12R）、brs 0.42/0.438（12R）
- 役割の被覆（的中率／無作為基準・平均頭数）: W 42%／43%・4.08頭・P2 75%／62%・6.0頭・P3 58%／69%・6.67頭
- 上位2頭の得点差（中央値 6.12）: 差が小さい 6R の◎1着 1／差が大きい 6R の◎1着 0
- 人気薄（6番人気以下）の3着内 13頭の走路: 内側1〜5 46%（3着内の全馬 47%）
- 回収の頑健性（購入 12R）: 上位払戻を除いた PFS 1R除き 2.7%・2R除き 0.0%・3R除き 0.0%／収支プラス 1R／最長連敗 6R
- 水分帯別（R・◎1着・◎3着内・勝ち馬∈W・PFS）: WET 12R・1・4・5・15.4%
- ◎の人気帯別（R・◎1着・◎3着内・PFS）: 1番人気 3R・0・1・0.0%／2-3番人気 4R・0・1・38.3%／4-6番人気 5R・1・2・6.0%
- 情報充足帯別（DCR平均：R・◎1着・◎3着内・勝ち馬∈W・TPI欠け頭数・PFS）: 85+ 12R・1・4・5・0・15.4%
- W の頭数別（R・勝ち馬∈W・2着∈P2・PFS）: W4+頭 12R・5・9・15.4%
- 確信度×W の頭数（上位2頭の得点差 中央値 6.12：R・勝ち馬∈W・PFS）: 差が大きい・W2+ 6R・2・25.9%／差が小さい・W2+ 6R・3・4.9%
- 実1〜3着馬の指数順位（着順：指数 平均順位・1位・3位内・5位内／件数）: 1着 勝 6.08・1・4・5/12・連 5.33・1・4・5/12・穴 5.58・1・4・6/12／2着 勝 5.17・0・2・8/12・連 4.83・0・4・8/12・穴 5.0・0・4・7/12／3着 勝 4.58・3・6・7/12・連 4.75・3・5・7/12・穴 4.58・3・6・7/12
- レース内で全頭同値だった成分（成分：同値R/判定R・未判定R）: idx 0/0・12／lis 9/12・0／front_bonus 3/12・0／adf 12/12・0／bwl 10/12・0／cpu 8/12・0／dcr 12/12・0
- 組合せオッズの取得完全性（C(n,3)/P(n,3) と件数照合、INCOMPLETE は投資割れ分析から除外）: 12R・{'INCOMPLETE': 1, 'COMPLETE': 11}／欠け 三連複 0組・三連単 1組
- 軸への依存（軸の頭数：R・軸を含む券の平均割合・全軸3着内・軸依存の券が全損・その点数・二頭とも3着外）: 1頭軸 12R・100%・4・8R・228点・0R
- 直前2時点のオッズ（見直しのあった 12R）: 売れた馬 51頭のうち3着内 22／売れなかった馬 65頭のうち3着内 14／勝ち馬の動き {'drift': 6, 'short': 6}／◎の動き {'short': 7, 'drift': 5}
- 直前見直し（修正版のレース）: Rev1 5,250/28,400円 → Rev2 5,250/28,200円

| R | 着順 | ◎ | 結果 | PFS | 断線 | 原因 | 一番の問題 | P0/P1 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10-1-8 | 8 |  | 0.0 | ROLE | C1 | P1:ROLE_W_MISS | P1:ROLE_W_MISS |
| 2 | 1-9-3 | 6 |  | 0.0 | ROLE | C1 | P1:ROLE_W_MISS | P1:ROLE_W_MISS P1:ROLE_P2_MISS P1:ROLE_P3_MISS P1:XDI_FINISHER |
| 3 | 3-5-6 | 2 |  | 0.0 | ROLE | C1 | P1:ROLE_W_MISS | P1:ROLE_W_MISS P1:ROLE_P3_MISS |
| 4 | 10-7-5 | 10 |  | 0.0 | PAIR-P3-TERMINAL | C3 | P1:ROLE_P3_MISS | P1:ROLE_P3_MISS |
| 5 | 3-9-5 | 4 |  | 0.0 | ROLE | C1 | P1:ROLE_W_MISS | P1:ROLE_W_MISS P1:ROLE_P2_MISS P1:XDI_FINISHER |
| 6 | 4-6-10 | 8 |  | 0.0 | HEAD-P2-TERMINAL | C3 | P1:ROLE_P2_MISS | P1:ROLE_P2_MISS |
| 7 | 9-3-10 | 10 | 三連複 | 30.0 | EXACT | C4 | P2:HIT_BUT_LOSS |  |
| 8 | 9-5-8 | 3 |  | 0.0 | ROLE | C1 | P1:ROLE_W_MISS | P1:ROLE_W_MISS P1:ROLE_P3_MISS |
| 9 | 9-8-2 | 6 |  | 0.0 | PAIR-P3-TERMINAL | C3 | P1:COMPRESSION_LOSS | P1:COMPRESSION_LOSS |
| 10 | 9-8-2 | 2 | 三連複 | 157.5 | ROLE | C1 | P1:ROLE_W_MISS | P1:ROLE_W_MISS |
| 11 | 1-8-2 | 9 |  | 0.0 | ROLE | C1 | P1:ROLE_W_MISS | P1:ROLE_W_MISS P1:ROLE_P3_MISS P1:XDI_FINISHER |
| 12 | 2-7-3 | 5 |  | 0.0 | PAIR-P3-TERMINAL | C3 | P1:XDI_FINISHER | P1:XDI_FINISHER P1:COMPRESSION_LOSS |

本番の数値は手で変えない。影の候補式と未知のレースで比べ、事前に固定した条件（registry.PROMOTE：同じ本番で100R以上ほか＋registry.PROMOTE_SPREAD：2開催期間以上かつ水分帯2つ以上、Owner 2026-12-07 決定8）を満たせば自動昇格、悪化すれば自動で戻す。P0のコード欠陥は夜間の自動作業で修正する。
