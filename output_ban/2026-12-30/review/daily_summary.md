# ばんえい 反省会 2026-12-30

- 精算 12R（締切超過 0R）／投資 34,900円・払戻 7,940円・PFS 22.8%（最高配当のレースを投資ごと除くと 17.5%）
- 三連複 的中 5R・PFS 29.5%／三連単 的中 0R・PFS 0.0%
- ◎ 1着 2・3着内 7／勝ち馬∈W 6・2着∈P2 9・3着∈P3 10
- 最初の断線: {'ROLE': 6, 'PAIR-P3-TERMINAL': 2, 'HEAD-P2-TERMINAL': 1, 'EXACT': 2, 'NONE': 1}／原因コード: {'C0-INFO': 6, 'C3': 3, 'C4': 3}
- 断線の多層記録（欠けた層ごとのレース数）: {'HORSE': 5, 'ROLE_W': 6, 'ROLE_P2': 3, 'ROLE_P3': 2, 'TRIO': 7, 'HEAD': 8, 'ORDERED_PAIR': 9, 'THIRD': 9}／最初の欠損: {'ROLE_W': 3, 'HORSE': 5, 'ROLE_P2': 1, 'HEAD': 2, 'NONE': 1}／同着 0R
- 変換ファネル: 勝ち馬∈W 6 → 1-2着の組 9 → 三連複 5 → 三連単 0 → 収支プラス 0／的中したが投資割れ 5／一極集中 4・最多出現馬が3着外 6／勝ち馬が券面に無いまま買った 1R（2,700円）
- 1-2着の組を持っていた券（EXACTA 馬単券／TRIFECTA_ONLY 三連単のみ／TRIO_ONLY 三連複のみ）: {'TRIO_ONLY': 9}
- 圧縮で消えた勝ち筋: 着順の組が役割の全組合せにあった 3R のうち、30点に収める段階（組み立て・圧縮。内訳は次の行の NOT_FORMED／REMOVED）で三連複から外れた 0R・三連単から外れた 3R
- 着順の組の経路（SELECTED 買った／REMOVED 圧縮で削除／NOT_FORMED 組み立てで作られず／OUT_OF_ROLE 役割外）: 三連複 {'OUT_OF_ROLE': 6, 'SELECTED': 5, 'REMOVED': 1}・三連単 {'OUT_OF_ROLE': 7, 'NO_EXACT': 3, 'REMOVED': 2}／役割外の馬で拾った当たり 2R／三連複を無順序の役割集合で数えた経路 {'NOT_FORMED': 2, 'OUT_OF_ROLE': 4, 'SELECTED': 5, 'REMOVED': 1}
- 役割集合と券面の構造監査（結果を使わない）: 集合外の券 三連単 12点・三連複 62点（10R）／役割の組で買わず削除記録も無い三連単 0組
- 役割の組の外の券・未採択の組の理由（12R、記録のみ）: 組の外 {'OUTSIDE_ROLE_ANA_MARK': 3, 'OUTSIDE_ROLE_EXACT_CLOSURE': 9, 'OUTSIDE_ROLE_FORMATION': 62}（理由なし 0点）／未採択 {'NOT_SELECTED_AXIS': 184, 'NOT_SELECTED_COLUMN_LIMIT': 209, 'NOT_SELECTED_COMPRESSION': 180, 'NOT_SELECTED_HEAD_LIMIT': 637, 'NOT_SELECTED_NO_EXACT_SHAPE': 320}
- P0/P1: {'P0:FEED_MISSING': 24, 'P0:NOT_FORMAL': 12, 'P1:ROLE_W_MISS': 6, 'P1:ROLE_P2_MISS': 3, 'P1:ROLE_P3_MISS': 2, 'P1:XDI_FINISHER': 1, 'P0:CHECK10_MISSED': 1}
- 成分の識別力（KCP-BAN CAL-01、3着内 AUC／1着 AUC、0.5＝識別なし、pop＝人気の基準線）: pop 0.693/0.647（12R）、tpi 0.609/0.523（12R）、win_score 0.609/0.523（12R）、place_score 0.575/0.505（12R）、wda 0.447/0.388（12R）、lis 0.435/0.508（9R）
- 役割の被覆（的中率／無作為基準・平均頭数）: W 50%／43%・4.17頭・P2 75%／62%・6.0頭・P3 83%／75%・7.25頭
- 役割と同じ頭数の人気順対照（役割／人気順・対象R）: W 50%／75%・12R・P2 75%／92%・12R・P3 83%／83%・12R
- 上位2頭の得点差（中央値 2.69）: 差が小さい 6R の◎1着 1／差が大きい 6R の◎1着 1
- 人気薄（6番人気以下）の3着内 8頭の走路: 内側1〜5 62%（3着内の全馬 56%）
- 回収の頑健性（購入 12R）: 上位払戻のレースを投資ごと除いた PFS 1R除き 17.5%・2R除き 12.6%・3R除き 7.7%（払戻だけ除き投資は残す: 16.0%・10.4%・5.7%）／収支プラス 0R／最長連敗 4R
- 同じ点数を全組合せから無作為に選んだ場合の期待（ヌルモデル、12R・投資 34,900円）: 期待払戻 17,088円・期待PFS 49.0%／実際 7,940円・PFS 22.8%
- 水分帯別（R・◎1着・◎3着内・勝ち馬∈W・PFS）: WET 12R・2・7・6・22.8%
- ◎の人気帯別（R・◎1着・◎3着内・PFS）: 1番人気 6R・0・4・20.8%／2-3番人気 5R・2・3・16.5%／4-6番人気 1R・0・0・64.3%
- 情報充足帯別（DCR平均：R・◎1着・◎3着内・勝ち馬∈W・TPI欠け頭数・PFS）: <70 12R・2・7・6・0・22.8%
- W の頭数別（R・勝ち馬∈W・2着∈P2・PFS）: W4+頭 12R・6・9・22.8%
- 確信度×W の頭数（上位2頭の得点差 中央値 2.69：R・勝ち馬∈W・PFS）: 差が大きい・W2+ 6R・2・6.9%／差が小さい・W2+ 6R・4・38.3%
- 実1〜3着馬の指数順位（着順：指数 平均順位・1位・3位内・5位内／件数）: 1着 勝 4.58・2・5・6/12・連 4.42・1・6・6/12・穴 5.75・2・3・5/12／2着 勝 3.67・2・7・10/12・連 4.17・2・7・9/12・穴 5.5・1・1・6/12／3着 勝 4.33・3・5・8/12・連 4.08・3・5・9/12・穴 4.25・1・5・9/12
- レース内で全頭同値だった成分（成分：同値R/判定R・未判定R）: idx 0/0・12／bsi 0/1・11／isv 0/1・11／lis 3/12・0／bta 0/0・12／mpa 0/0・12／brs 0/0・12／front_bonus 12/12・0／jbr 12/12・0／adf 12/12・0／bwl 12/12・0／cci 12/12・0／cpu 11/12・0／dcr 10/12・0
- 組合せオッズの取得完全性（C(n,3)/P(n,3) と件数照合、INCOMPLETE は投資割れ分析から除外）: 11R・{'COMPLETE': 11}／欠け 三連複 0組・三連単 0組
- 直前見直し後の公開（CP048 FG5：修正版でオッズ受信が締切以降＝公開も締切越え／直前見直しの未実行は別集計）: CHECK10_MISSED 1R／REV2_IN_TIME 11R
- 軸への依存（軸の頭数：R・軸を含む券の平均割合・全軸3着内・軸依存の券が全損・その点数・二頭とも3着外）: 1頭軸 4R・100%・1・3R・83点・0R／2頭軸 8R・29%・3・5R・40点・0R
- 直前2時点のオッズ（見直しのあった 11R）: 売れた馬 47頭のうち3着内 15／売れなかった馬 59頭のうち3着内 18／勝ち馬の動き {'drift': 6, 'short': 5}／◎の動き {'drift': 6, 'short': 5}
- 直前見直し（修正版のレース）: Rev1 4,770/31,900円 → Rev2 7,140/31,900円

| R | 着順 | ◎ | 結果 | PFS | 断線 | 原因 | 一番の問題 | P0/P1 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4-9-3 | 8 |  | 0.0 | ROLE | C0-INFO | P0:FEED_MISSING:kintaro | P0:FEED_MISSING:kintaro P0:FEED_MISSING:keibabook P0:NOT_FORMAL P1:ROLE_W_MISS |
| 2 | 9-2-6 | 6 |  | 0.0 | ROLE | C0-INFO | P0:FEED_MISSING:kintaro | P0:FEED_MISSING:kintaro P0:FEED_MISSING:keibabook P0:NOT_FORMAL P1:ROLE_W_MISS P1:ROLE_P2_MISS |
| 3 | 4-1-2 | 3 |  | 0.0 | PAIR-P3-TERMINAL | C3 | P0:FEED_MISSING:kintaro | P0:FEED_MISSING:kintaro P0:FEED_MISSING:keibabook P0:NOT_FORMAL P1:ROLE_P3_MISS P1:XDI_FINISHER |
| 4 | 1-8-7 | 2 |  | 0.0 | HEAD-P2-TERMINAL | C3 | P0:FEED_MISSING:kintaro | P0:FEED_MISSING:kintaro P0:FEED_MISSING:keibabook P0:NOT_FORMAL P1:ROLE_P2_MISS |
| 5 | 7-10-5 | 5 | 三連複 | 54.7 | ROLE | C0-INFO | P0:FEED_MISSING:kintaro | P0:FEED_MISSING:kintaro P0:FEED_MISSING:keibabook P0:NOT_FORMAL P1:ROLE_W_MISS |
| 6 | 2-1-3 | 1 | 三連複 | 40.0 | ROLE | C0-INFO | P0:FEED_MISSING:kintaro | P0:FEED_MISSING:kintaro P0:FEED_MISSING:keibabook P0:NOT_FORMAL P1:ROLE_W_MISS |
| 7 | 7-9-6 | 7 |  | 0.0 | PAIR-P3-TERMINAL | C3 | P0:FEED_MISSING:kintaro | P0:FEED_MISSING:kintaro P0:FEED_MISSING:keibabook P0:NOT_FORMAL P1:ROLE_P2_MISS |
| 8 | 7-2-1 | 2 |  | 0.0 | ROLE | C0-INFO | P0:FEED_MISSING:kintaro | P0:FEED_MISSING:kintaro P0:FEED_MISSING:keibabook P0:NOT_FORMAL P1:ROLE_W_MISS P1:ROLE_P3_MISS |
| 9 | 1-5-9 | 9 | 三連複 | 26.7 | EXACT | C4 | P0:FEED_MISSING:kintaro | P0:FEED_MISSING:kintaro P0:FEED_MISSING:keibabook P0:NOT_FORMAL P0:CHECK10_MISSED |
| 10 | 8-3-1 | 7 | 三連複 | 64.3 | EXACT | C4 | P0:FEED_MISSING:kintaro | P0:FEED_MISSING:kintaro P0:FEED_MISSING:keibabook P0:NOT_FORMAL |
| 11 | 9-6-3 | 2 |  | 0.0 | ROLE | C0-INFO | P0:FEED_MISSING:kintaro | P0:FEED_MISSING:kintaro P0:FEED_MISSING:keibabook P0:NOT_FORMAL P1:ROLE_W_MISS |
| 12 | 5-1-6 | 5 | 三連複 | 79.0 | NONE | C4 | P0:FEED_MISSING:kintaro | P0:FEED_MISSING:kintaro P0:FEED_MISSING:keibabook P0:NOT_FORMAL |

本番の数値は手で変えない。影の候補式と未知のレースで比べ、事前に固定した条件（registry.PROMOTE：同じ本番で100R以上ほか＋registry.PROMOTE_SPREAD：2開催期間以上かつ水分帯2つ以上、Owner 2026-12-07 決定8）を満たせば自動昇格、悪化すれば自動で戻す。P0のコード欠陥は夜間の自動作業で修正する。
