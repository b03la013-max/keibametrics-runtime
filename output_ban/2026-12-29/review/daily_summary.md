# ばんえい 反省会 2026-12-29

- 精算 11R（締切超過 1R）／投資 31,000円・払戻 16,550円・PFS 53.4%（最高配当のレースを投資ごと除くと 35.4%）
- 三連複 的中 4R・PFS 69.8%／三連単 的中 1R・PFS 34.2%
- ◎ 1着 2・3着内 7／勝ち馬∈W 6・2着∈P2 8・3着∈P3 11
- 最初の断線: {'ROLE': 5, 'EXACT': 2, 'HEAD-P2-TERMINAL': 2, 'PAIR-P3-TERMINAL': 1, 'NONE': 1}／原因コード: {'C1': 2, 'C2': 2, 'C4': 2, 'C3': 3, 'C0-INFO': 1}
- 断線の多層記録（欠けた層ごとのレース数）: {'HORSE': 1, 'ROLE_W': 5, 'ROLE_P2': 3, 'ROLE_P3': 0, 'TRIO': 7, 'HEAD': 9, 'ORDERED_PAIR': 10, 'THIRD': 10}／最初の欠損: {'HORSE': 1, 'ROLE_W': 4, 'HEAD': 1, 'ROLE_P2': 3, 'NONE': 1, 'ORDERED_PAIR': 1}／同着 0R
- 変換ファネル: 勝ち馬∈W 6 → 1-2着の組 8 → 三連複 4 → 三連単 1 → 収支プラス 3／的中したが投資割れ 1／一極集中 9・最多出現馬が3着外 4／勝ち馬が券面に無いまま買った 0R（0円）
- 1-2着の組を持っていた券（EXACTA 馬単券／TRIFECTA_ONLY 三連単のみ／TRIO_ONLY 三連複のみ）: {'TRIO_ONLY': 7, 'TRIFECTA_ONLY': 1}
- 圧縮で消えた勝ち筋: 着順の組が役割の全組合せにあった 3R のうち、30点に収める段階（組み立て・圧縮。内訳は次の行の NOT_FORMED／REMOVED）で三連複から外れた 0R・三連単から外れた 2R
- 着順の組の経路（SELECTED 買った／REMOVED 圧縮で削除／NOT_FORMED 組み立てで作られず／OUT_OF_ROLE 役割外）: 三連複 {'OUT_OF_ROLE': 6, 'SELECTED': 4, 'REMOVED': 1}・三連単 {'OUT_OF_ROLE': 8, 'NOT_FORMED': 1, 'SELECTED': 1, 'REMOVED': 1}／役割外の馬で拾った当たり 1R／三連複を無順序の役割集合で数えた経路 {'OUT_OF_ROLE': 1, 'SELECTED': 4, 'NOT_FORMED': 5, 'REMOVED': 1}
- 役割集合と券面の構造監査（結果を使わない）: 集合外の券 三連単 11点・三連複 26点（7R）／役割の組で買わず削除記録も無い三連単 0組
- 役割の組の外の券・未採択の組の理由（11R、記録のみ）: 組の外 {'OUTSIDE_ROLE_ANA_MARK': 2, 'OUTSIDE_ROLE_EXACT_CLOSURE': 8, 'OUTSIDE_ROLE_FORMATION': 27}（理由なし 0点）／未採択 {'NOT_SELECTED_AXIS': 225, 'NOT_SELECTED_COLUMN_LIMIT': 204, 'NOT_SELECTED_COMPRESSION': 73, 'NOT_SELECTED_HEAD_LIMIT': 835}
- P0/P1: {'P1:ROLE_W_MISS': 5, 'P1:ROLE_P2_MISS': 3, 'P1:XDI_FINISHER': 2, 'P0:CHECK10_MISSED': 1, 'P0:FEED_MISSING': 8, 'P0:NOT_FORMAL': 4, 'P0:MISSED_DEADLINE': 1}
- 成分の識別力（KCP-BAN CAL-01、3着内 AUC／1着 AUC、0.5＝識別なし、pop＝人気の基準線）: pop 0.701/0.609（11R）、place_score 0.654/0.564（11R）、win_score 0.654/0.564（11R）、tpi 0.644/0.574（11R）、bta 0.615/0.575（7R）、brs 0.607/0.66（7R）、wda 0.495/0.452（11R）、mpa 0.462/0.323（7R）、jbr 0.451/0.459（7R）、cci 0.414/0.465（7R）、front_bonus 0.39/0.497（7R）
- 役割の被覆（的中率／無作為基準・平均頭数）: W 55%／42%・4.0頭・P2 73%／64%・6.0頭・P3 100%／78%・7.36頭
- 上位2頭の得点差（中央値 5.7）: 差が小さい 5R の◎1着 1／差が大きい 6R の◎1着 1
- 人気薄（6番人気以下）の3着内 10頭の走路: 内側1〜5 40%（3着内の全馬 48%）
- 回収の頑健性（購入 11R）: 上位払戻のレースを投資ごと除いた PFS 1R除き 35.4%・2R除き 13.5%・3R除き 1.4%（払戻だけ除き投資は残す: 32.2%・11.1%・1.0%）／収支プラス 3R／最長連敗 4R
- 同じ点数を全組合せから無作為に選んだ場合の期待（ヌルモデル、11R・投資 31,000円）: 期待払戻 24,930円・期待PFS 80.4%／実際 16,550円・PFS 53.4%
- 水分帯別（R・◎1着・◎3着内・勝ち馬∈W・PFS）: WET 11R・2・7・6・53.4%
- ◎の人気帯別（R・◎1着・◎3着内・PFS）: 1番人気 7R・2・5・50.1%／2-3番人気 4R・0・2・59.3%
- 情報充足帯別（DCR平均：R・◎1着・◎3着内・勝ち馬∈W・TPI欠け頭数・PFS）: <70 4R・2・4・3・0・59.1%／85+ 7R・0・3・3・0・50.0%
- W の頭数別（R・勝ち馬∈W・2着∈P2・PFS）: W4+頭 11R・6・8・53.4%
- 確信度×W の頭数（上位2頭の得点差 中央値 5.7：R・勝ち馬∈W・PFS）: 差が大きい・W2+ 6R・4・78.6%／差が小さい・W2+ 5R・2・24.0%
- 実1〜3着馬の指数順位（着順：指数 平均順位・1位・3位内・5位内／件数）: 1着 勝 4.27・2・4・8/11・連 4.09・2・6・8/11・穴 4.64・2・4・8/11／2着 勝 4.09・3・5・7/11・連 4.0・3・6・8/11・穴 3.91・1・3・9/11／3着 勝 3.18・2・6・10/11・連 3.27・2・6・10/11・穴 4.64・2・4・7/11
- レース内で全頭同値だった成分（成分：同値R/判定R・未判定R）: idx 0/0・11／bsi 0/4・7／isv 0/4・7／lis 7/11・0／bta 0/7・4／mpa 0/7・4／brs 0/7・4／front_bonus 4/11・0／jbr 4/11・0／adf 11/11・0／bwl 11/11・0／cci 4/11・0／cpu 10/11・0／dcr 11/11・0
- 組合せオッズの取得完全性（C(n,3)/P(n,3) と件数照合、INCOMPLETE は投資割れ分析から除外）: 10R・{'COMPLETE': 10}／欠け 三連複 0組・三連単 0組
- 直前見直し後の公開（CP048 FG5：修正版でオッズ受信が締切以降＝公開も締切越え／直前見直しの未実行は別集計）: CHECK10_MISSED 1R／NO_REVISION 1R／REV2_IN_TIME 9R
- 軸への依存（軸の頭数：R・軸を含む券の平均割合・全軸3着内・軸依存の券が全損・その点数・二頭とも3着外）: 1頭軸 9R・100%・5・4R・110点・0R／2頭軸 2R・30%・1・1R・9点・0R
- 直前2時点のオッズ（見直しのあった 10R）: 売れた馬 45頭のうち3着内 19／売れなかった馬 49頭のうち3着内 11／勝ち馬の動き {'drift': 3, 'short': 7}／◎の動き {'short': 6, 'drift': 4}
- 直前見直し（修正版のレース）: Rev1 19,690/26,200円 → Rev2 16,550/25,300円

| R | 着順 | ◎ | 結果 | PFS | 断線 | 原因 | 一番の問題 | P0/P1 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7-6-2 | 3 |  | 0.0 | ROLE | C1 | P1:ROLE_W_MISS | P1:ROLE_W_MISS |
| 2 | 5-10-4 | 10 | 三連複 | 111.4 | ROLE | C2 | P1:ROLE_W_MISS | P1:ROLE_W_MISS |
| 3 | 8-4-1 | 4 | 三連複 | 235.0 | EXACT | C4 | OK |  |
| 4 | 1-8-7 | 7 |  | 0.0 | HEAD-P2-TERMINAL | C3 | P1:ROLE_P2_MISS | P1:ROLE_P2_MISS |
| 5 | 5-7-1 | 2 |  | 0.0 | PAIR-P3-TERMINAL | C3 | P1:ROLE_P2_MISS | P1:ROLE_P2_MISS |
| 6 | 8-6-4 | 3 |  | 0.0 | ROLE | C2 | P1:ROLE_W_MISS | P1:ROLE_W_MISS P1:XDI_FINISHER |
| 7 | 1-10-8 | 6 |  | 0.0 | ROLE | C1 | P1:ROLE_W_MISS | P0:CHECK10_MISSED P1:ROLE_W_MISS P1:XDI_FINISHER |
| 9 | 6-7-2 | 6 | 三連単 | 233.6 | NONE |  | P0:FEED_MISSING:kintaro | P0:FEED_MISSING:kintaro P0:FEED_MISSING:keibabook P0:NOT_FORMAL |
| 10 | 2-8-7 | 2 | 三連複 | 10.3 | EXACT | C4 | P0:FEED_MISSING:kintaro | P0:FEED_MISSING:kintaro P0:FEED_MISSING:keibabook P0:NOT_FORMAL |
| 11 | 8-4-5 | 4 |  | 0.0 | ROLE | C0-INFO | P0:FEED_MISSING:kintaro | P0:FEED_MISSING:kintaro P0:FEED_MISSING:keibabook P0:NOT_FORMAL P1:ROLE_W_MISS |
| 12 | 2-10-1 | 1 |  | 0.0 | HEAD-P2-TERMINAL | C3 | P0:FEED_MISSING:kintaro | P0:FEED_MISSING:kintaro P0:FEED_MISSING:keibabook P0:NOT_FORMAL P1:ROLE_P2_MISS |

本番の数値は手で変えない。影の候補式と未知のレースで比べ、事前に固定した条件（registry.PROMOTE：同じ本番で100R以上ほか＋registry.PROMOTE_SPREAD：2開催期間以上かつ水分帯2つ以上、Owner 2026-12-07 決定8）を満たせば自動昇格、悪化すれば自動で戻す。P0のコード欠陥は夜間の自動作業で修正する。
