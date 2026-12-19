# ばんえい 反省会 2026-12-19

- 精算 12R（締切超過 0R）／投資 34,300円・払戻 18,900円・PFS 55.1%（最高配当1本を除くと 34.4%）
- 三連複 的中 5R・PFS 72.5%／三連単 的中 1R・PFS 37.0%
- ◎ 1着 4・3着内 6／勝ち馬∈W 11・2着∈P2 9・3着∈P3 9
- 最初の断線: {'ROLE': 1, 'EXACT': 4, 'PAIR-P3-TERMINAL': 5, 'NONE': 1, 'HEAD-P2-TERMINAL': 1}／原因コード: {'C2': 1, 'C4': 4, 'C3': 6}
- 断線の多層記録（欠けた層ごとのレース数）: {'HORSE': 3, 'ROLE_W': 1, 'ROLE_P2': 3, 'ROLE_P3': 3, 'TRIO': 7, 'HEAD': 8, 'ORDERED_PAIR': 10, 'THIRD': 11}／最初の欠損: {'ROLE_W': 1, 'ORDERED_PAIR': 2, 'HEAD': 1, 'HORSE': 3, 'TRIO': 2, 'NONE': 1, 'THIRD': 1, 'ROLE_P2': 1}／同着 1R
- 変換ファネル: 勝ち馬∈W 11 → 1-2着の組 11 → 三連複 5 → 三連単 1 → 収支プラス 2／的中したが投資割れ 3／一極集中 11・最多出現馬が3着外 7／勝ち馬が券面に無いまま買った 0R（0円）
- 1-2着の組を持っていた券（EXACTA 馬単券／TRIFECTA_ONLY 三連単のみ／TRIO_ONLY 三連複のみ）: {'TRIO_ONLY': 9, 'TRIFECTA_ONLY': 2}
- 圧縮で消えた勝ち筋: 着順の組が役割の全組合せにあった 7R のうち、30点に収める段階（組み立て・圧縮。内訳は次の行の NOT_FORMED／REMOVED）で三連複から外れた 2R・三連単から外れた 6R
- 着順の組の経路（SELECTED 買った／REMOVED 圧縮で削除／NOT_FORMED 組み立てで作られず／OUT_OF_ROLE 役割外）: 三連複 {'OUT_OF_ROLE': 5, 'SELECTED': 5, 'NOT_FORMED': 2}・三連単 {'OUT_OF_ROLE': 5, 'NOT_FORMED': 5, 'SELECTED': 1, 'REMOVED': 1}／役割外の馬で拾った当たり 0R／三連複を無順序の役割集合で数えた経路 {'OUT_OF_ROLE': 4, 'SELECTED': 5, 'NOT_FORMED': 3}
- 役割集合と券面の構造監査（結果を使わない）: 集合外の券 三連単 17点・三連複 31点（11R）／役割の組で買わず削除記録も無い三連単 0組
- 役割の組の外の券・未採択の組の理由（12R、記録のみ）: 組の外 {'OUTSIDE_ROLE_ANA_MARK': 7, 'OUTSIDE_ROLE_EXACT_CLOSURE': 18, 'OUTSIDE_ROLE_FORMATION': 23}（理由なし 0点）／未採択 {'NOT_SELECTED_AXIS': 209, 'NOT_SELECTED_COLUMN_LIMIT': 168, 'NOT_SELECTED_COMPRESSION': 42, 'NOT_SELECTED_HEAD_LIMIT': 860}
- P0/P1: {'P1:ROLE_W_MISS': 1, 'P1:ROLE_P3_MISS': 3, 'P1:XDI_FINISHER': 3, 'P1:COMPRESSION_LOSS': 2, 'P1:ROLE_P2_MISS': 3, 'P0:DEAD_HEAT': 1}
- 成分の識別力（KCP-BAN CAL-01、3着内 AUC／1着 AUC、0.5＝識別なし、pop＝人気の基準線）: pop 0.777/0.884（12R）、bsi 0.692/0.716（12R）、place_score 0.688/0.75（12R）、tpi 0.685/0.797（12R）、cci 0.682/0.695（12R）、win_score 0.659/0.77（12R）、isv 0.646/0.675（12R）、bta 0.573/0.614（12R）、wda 0.553/0.567（12R）、jbr 0.552/0.602（12R）、lis 0.541/0.584（7R）、mpa 0.506/0.579（12R）、brs 0.496/0.472（12R）、front_bonus 0.493/0.524（12R）
- 役割の被覆（的中率／無作為基準・平均頭数）: W 92%／41%・4.0頭・P2 75%／62%・6.0頭・P3 75%／71%・6.92頭
- 上位2頭の得点差（中央値 3.62）: 差が小さい 6R の◎1着 1／差が大きい 6R の◎1着 3
- 人気薄（6番人気以下）の3着内 8頭の走路: 内側1〜5 50%（3着内の全馬 47%）
- 回収の頑健性（購入 12R）: 上位払戻を除いた PFS 1R除き 34.4%・2R除き 12.6%・3R除き 6.6%／収支プラス 2R／最長連敗 3R
- 水分帯別（R・◎1着・◎3着内・勝ち馬∈W・PFS）: MID 12R・4・6・11・55.1%
- ◎の人気帯別（R・◎1着・◎3着内・PFS）: 1番人気 6R・2・4・57.3%／2-3番人気 5R・2・2・64.1%／4-6番人気 1R・0・0・0.0%
- 情報充足帯別（DCR平均：R・◎1着・◎3着内・勝ち馬∈W・TPI欠け頭数・PFS）: 85+ 12R・4・6・11・0・55.1%
- W の頭数別（R・勝ち馬∈W・2着∈P2・PFS）: W4+頭 12R・11・9・55.1%
- 確信度×W の頭数（上位2頭の得点差 中央値 3.62：R・勝ち馬∈W・PFS）: 差が大きい・W2+ 6R・6・63.5%／差が小さい・W2+ 6R・5・46.7%
- 実1〜3着馬の指数順位（着順：指数 平均順位・1位・3位内・5位内／件数）: 1着 勝 2.0・4・11・12/12・連 2.33・3・9・12/12・穴 3.25・3・8・10/12／2着 勝 4.25・1・6・8/12・連 3.92・2・7・8/12・穴 3.83・1・6・9/12／3着 勝 4.92・1・3・8/12・連 4.75・1・4・9/12・穴 5.58・0・3・6/12
- レース内で全頭同値だった成分（成分：同値R/判定R・未判定R）: idx 0/0・12／lis 5/12・0／adf 12/12・0／bwl 11/12・0／cpu 10/12・0／dcr 12/12・0
- 組合せオッズの取得完全性（C(n,3)/P(n,3) と件数照合、INCOMPLETE は投資割れ分析から除外）: 12R・{'INCOMPLETE': 3, 'COMPLETE': 9}／欠け 三連複 0組・三連単 22組
- 軸への依存（軸の頭数：R・軸を含む券の平均割合・全軸3着内・軸依存の券が全損・その点数・二頭とも3着外）: 1頭軸 11R・100%・5・6R・172点・0R／2頭軸 1R・23%・0・1R・7点・0R
- 直前2時点のオッズ（見直しのあった 12R）: 売れた馬 42頭のうち3着内 18／売れなかった馬 74頭のうち3着内 17／勝ち馬の動き {'short': 6, 'drift': 5, 'none': 1}／◎の動き {'drift': 6, 'short': 6}
- 直前見直し（修正版のレース）: Rev1 9,660/31,900円 → Rev2 18,900/31,500円

| R | 着順 | ◎ | 結果 | PFS | 断線 | 原因 | 一番の問題 | P0/P1 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6-1-5 | 9 |  | 0.0 | ROLE | C2 | P1:ROLE_W_MISS | P1:ROLE_W_MISS P1:ROLE_P3_MISS |
| 2 | 1-9-7 | 1 | 三連複 | 33.2 | EXACT | C4 | P2:HIT_BUT_LOSS |  |
| 3 | 10-8-6 | 6 | 三連複 | 26.8 | EXACT | C4 | P2:HIT_BUT_LOSS |  |
| 4 | 7-10-4 | 10 |  | 0.0 | PAIR-P3-TERMINAL | C3 | P1:ROLE_P3_MISS | P1:ROLE_P3_MISS |
| 5 | 2-9-4 | 3 |  | 0.0 | PAIR-P3-TERMINAL | C3 | P1:XDI_FINISHER | P1:XDI_FINISHER P1:COMPRESSION_LOSS |
| 6 | 8-6-2 | 8 | 三連単 | 287.9 | NONE |  | OK |  |
| 7 | 3-9-6 | 8 |  | 0.0 | PAIR-P3-TERMINAL | C3 | P1:ROLE_P2_MISS | P1:ROLE_P2_MISS |
| 8 | 4-3-9 | 4 | 三連複 | 64.3 | EXACT | C4 | P2:HIT_BUT_LOSS |  |
| 9 | 5-6-1 | 5 | 三連複 | 249.3 | EXACT | C4 | P1:XDI_FINISHER | P1:XDI_FINISHER |
| 10 | 4-1-10 | 2 |  | 0.0 | HEAD-P2-TERMINAL | C3 | P0:DEAD_HEAT | P1:ROLE_P2_MISS P1:ROLE_P3_MISS P1:XDI_FINISHER P0:DEAD_HEAT |
| 11 | 8-6-2 | 7 |  | 0.0 | PAIR-P3-TERMINAL | C3 | P1:ROLE_P2_MISS | P1:ROLE_P2_MISS |
| 12 | 1-8-4 | 6 |  | 0.0 | PAIR-P3-TERMINAL | C3 | P1:COMPRESSION_LOSS | P1:COMPRESSION_LOSS |

本番の数値は手で変えない。影の候補式と未知のレースで比べ、事前に固定した条件（registry.PROMOTE：同じ本番で100R以上ほか＋registry.PROMOTE_SPREAD：2開催期間以上かつ水分帯2つ以上、Owner 2026-12-07 決定8）を満たせば自動昇格、悪化すれば自動で戻す。P0のコード欠陥は夜間の自動作業で修正する。
