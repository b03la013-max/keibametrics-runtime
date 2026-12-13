# ばんえい 反省会 2026-12-13

- 精算 12R（締切超過 0R）／投資 34,300円・払戻 52,330円・PFS 152.6%（最高配当1本を除くと 66.6%）
- 三連複 的中 4R・PFS 87.9%／三連単 的中 2R・PFS 214.6%
- ◎ 1着 2・3着内 5／勝ち馬∈W 8・2着∈P2 11・3着∈P3 10
- 最初の断線: {'ROLE': 4, 'PAIR-P3-TERMINAL': 3, 'EXACT': 2, 'NONE': 2, 'HEAD-P2-TERMINAL': 1}／原因コード: {'C1': 4, 'C3': 4, 'C4': 2}
- 断線の多層記録（欠けた層ごとのレース数）: {'HORSE': 4, 'ROLE_W': 4, 'ROLE_P2': 1, 'ROLE_P3': 2, 'TRIO': 8, 'HEAD': 10, 'ORDERED_PAIR': 10, 'THIRD': 10}／最初の欠損: {'HORSE': 4, 'TRIO': 3, 'HEAD': 2, 'ROLE_W': 1, 'NONE': 2}／同着 0R
- 変換ファネル: 勝ち馬∈W 8 → 1-2着の組 10 → 三連複 4 → 三連単 2 → 収支プラス 4／的中したが投資割れ 0／一極集中 12・最多出現馬が3着外 7／勝ち馬が券面に無いまま買った 1R（2,800円）
- 1-2着の組を持っていた券（EXACTA 馬単券／TRIFECTA_ONLY 三連単のみ／TRIO_ONLY 三連複のみ）: {'TRIO_ONLY': 8, 'TRIFECTA_ONLY': 2}
- 圧縮で消えた勝ち筋: 着順の組が役割の全組合せにあった 7R のうち、30点に収める段階（組み立て・圧縮。内訳は次の行の NOT_FORMED／REMOVED）で三連複から外れた 3R・三連単から外れた 5R
- 着順の組の経路（SELECTED 買った／REMOVED 圧縮で削除／NOT_FORMED 組み立てで作られず／OUT_OF_ROLE 役割外）: 三連複 {'OUT_OF_ROLE': 5, 'NOT_FORMED': 3, 'SELECTED': 4}・三連単 {'OUT_OF_ROLE': 5, 'NOT_FORMED': 5, 'SELECTED': 2}／役割外の馬で拾った当たり 0R
- 役割集合と券面の構造監査（結果を使わない）: 集合外の券 三連単 12点・三連複 18点（8R）／役割の組で買わず削除記録も無い三連単 0組
- 役割の組の外の券・未採択の組の理由（12R、記録のみ）: 組の外 {'OUTSIDE_ROLE_ANA_MARK': 2, 'OUTSIDE_ROLE_EXACT_CLOSURE': 11, 'OUTSIDE_ROLE_FORMATION': 17}（理由なし 0点）／未採択 {'NOT_SELECTED_AXIS': 289, 'NOT_SELECTED_COLUMN_LIMIT': 224, 'NOT_SELECTED_COMPRESSION': 5, 'NOT_SELECTED_HEAD_LIMIT': 1032}
- P0/P1: {'P1:ROLE_W_MISS': 4, 'P1:ROLE_P3_MISS': 2, 'P1:XDI_FINISHER': 7, 'P1:COMPRESSION_LOSS': 3, 'P1:ROLE_P2_MISS': 1}
- 成分の識別力（KCP-BAN CAL-01、3着内 AUC／1着 AUC、0.5＝識別なし、pop＝人気の基準線）: bsi 0.659/0.757（12R）、place_score 0.633/0.655（12R）、tpi 0.629/0.674（12R）、pop 0.612/0.589（12R）、win_score 0.591/0.635（12R）、jbr 0.589/0.49（12R）、isv 0.572/0.541（12R）、cci 0.57/0.575（12R）、bta 0.569/0.58（12R）、mpa 0.537/0.515（12R）、front_bonus 0.507/0.468（10R）、wda 0.471/0.439（12R）、brs 0.374/0.42（12R）
- 役割の被覆（的中率／無作為基準・平均頭数）: W 67%／42%・4.08頭・P2 92%／62%・6.0頭・P3 83%／78%・7.5頭
- 上位2頭の得点差（中央値 3.64）: 差が小さい 6R の◎1着 2／差が大きい 6R の◎1着 0
- 人気薄（6番人気以下）の3着内 13頭の走路: 内側1〜5 69%（3着内の全馬 53%）
- 回収の頑健性（購入 12R）: 上位払戻を除いた PFS 1R除き 66.6%・2R除き 25.5%・3R除き 13.1%／収支プラス 4R／最長連敗 3R
- 水分帯別（R・◎1着・◎3着内・勝ち馬∈W・PFS）: WET 12R・2・5・8・152.6%
- ◎の人気帯別（R・◎1着・◎3着内・PFS）: 1番人気 4R・1・3・314.6%／2-3番人気 6R・0・1・19.6%／4-6番人気 2R・1・1・236.2%
- 情報充足帯別（DCR平均：R・◎1着・◎3着内・勝ち馬∈W・TPI欠け頭数・PFS）: 85+ 12R・2・5・8・0・152.6%
- W の頭数別（R・勝ち馬∈W・2着∈P2・PFS）: W4+頭 12R・8・11・152.6%
- 確信度×W の頭数（上位2頭の得点差 中央値 3.64：R・勝ち馬∈W・PFS）: 差が大きい・W2+ 6R・4・22.8%／差が小さい・W2+ 6R・4・281.6%
- 実1〜3着馬の指数順位（着順：指数 平均順位・1位・3位内・5位内／件数）: 1着 勝 3.83・1・7・8/12・連 3.58・2・7・9/12・穴 4.0・3・7・8/12／2着 勝 3.33・4・7・10/12・連 3.33・4・7・11/12・穴 4.5・2・5・7/12／3着 勝 5.83・0・2・6/12・連 5.17・0・5・7/12・穴 4.83・1・4・7/12
- レース内で全頭同値だった成分（成分：同値R/判定R・未判定R）: idx 0/0・12／lis 8/12・0／front_bonus 2/12・0／adf 12/12・0／bwl 12/12・0／cpu 8/12・0／dcr 12/12・0
- 組合せオッズの取得完全性（C(n,3)/P(n,3) と件数照合、INCOMPLETE は投資割れ分析から除外）: 4R・{'COMPLETE': 4}／欠け 三連複 0組・三連単 0組
- 軸への依存（軸の頭数：R・軸を含む券の平均割合・全軸3着内・軸依存の券が全損・その点数・二頭とも3着外）: 1頭軸 12R・100%・5・7R・200点・0R
- 直前2時点のオッズ（見直しのあった 1R）: 売れた馬 8頭のうち3着内 1／売れなかった馬 2頭のうち3着内 2／勝ち馬の動き {'drift': 1}／◎の動き {'drift': 1}
- 直前見直し（修正版のレース）: Rev1 31,340/2,800円 → Rev2 31,340/2,800円

| R | 着順 | ◎ | 結果 | PFS | 断線 | 原因 | 一番の問題 | P0/P1 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3-4-2 | 5 |  | 0.0 | ROLE | C1 | P1:ROLE_W_MISS | P1:ROLE_W_MISS P1:ROLE_P3_MISS P1:XDI_FINISHER |
| 2 | 4-7-1 | 3 |  | 0.0 | PAIR-P3-TERMINAL | C3 | P1:COMPRESSION_LOSS | P1:COMPRESSION_LOSS |
| 3 | 8-5-9 | 5 | 三連複 | 139.3 | EXACT | C4 | P1:XDI_FINISHER | P1:XDI_FINISHER |
| 4 | 8-2-10 | 4 |  | 0.0 | ROLE | C1 | P1:ROLE_W_MISS | P1:ROLE_W_MISS P1:XDI_FINISHER |
| 5 | 3-9-8 | 5 |  | 0.0 | PAIR-P3-TERMINAL | C3 | P1:XDI_FINISHER | P1:XDI_FINISHER P1:COMPRESSION_LOSS |
| 6 | 2-6-5 | 6 |  | 0.0 | ROLE | C1 | P1:ROLE_W_MISS | P1:ROLE_W_MISS P1:ROLE_P3_MISS P1:XDI_FINISHER |
| 7 | 10-3-6 | 10 | 三連単 | 472.4 | NONE |  | OK |  |
| 8 | 9-5-3 | 1 |  | 0.0 | ROLE | C1 | P1:ROLE_W_MISS | P1:ROLE_W_MISS |
| 9 | 2-1-9 | 7 |  | 0.0 | HEAD-P2-TERMINAL | C3 | P1:ROLE_P2_MISS | P1:ROLE_P2_MISS P1:XDI_FINISHER |
| 10 | 9-7-4 | 9 | 三連単 | 1119.3 | NONE |  | P1:XDI_FINISHER | P1:XDI_FINISHER |
| 11 | 8-3-1 | 4 |  | 0.0 | PAIR-P3-TERMINAL | C3 | P1:COMPRESSION_LOSS | P1:COMPRESSION_LOSS |
| 12 | 10-1-9 | 1 | 三連複 | 113.0 | EXACT | C4 | OK |  |

本番の数値は手で変えない。影の候補式と未知のレースで比べ、事前に固定した条件（registry.PROMOTE：同じ本番で100R以上ほか＋registry.PROMOTE_SPREAD：2開催期間以上かつ水分帯2つ以上、Owner 2026-12-07 決定8）を満たせば自動昇格、悪化すれば自動で戻す。P0のコード欠陥は夜間の自動作業で修正する。
