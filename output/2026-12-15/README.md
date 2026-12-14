# ケイバメトリクス地方版 オートパイロット 2026-12-15

楽天競馬の公開出馬表（robots.txt許可範囲・61秒間隔）から v4.3 PAPER を自動計算し、公式29指数の算術をシャドー実行。未較正・購入なし・正式Productionではない。

## 全日Completion Gate

| 指標 | 実績 |
|---|---|
| 開催場Discovery | 4場（水沢・川崎・金沢・笠松） |
| Race Discovery | 46R |
| 発走前予測完成 | 3/46（7%） |
| 発走前GitHub push検証（実バイト照合） | 0/46（0%） |
| 本人の受領操作 | 不要（Owner 2026-11-20「配信は届いている。配信ごとの受領操作はしたくない」）。記録のみで失敗・改善項目に数えない |
| 朝版または発走前版あり | 3/46（7%） |
| 未作成（MISSED_DEADLINE） | 0R |
| 失敗・保留 | 0R |
| 最初の失敗 | なし |
| 初回起動 / Plan完成 / 初予想 / 全Race初版完成 | 21:01:11 / 21:06:04 / 21:07:06 / 未達 |
| 最早発走 | 10:30 |
| Provider要求 | 7回・待機396秒 |

## 公式29指数シャドー（候補算術 materialize_candidate・正式Consumerではない）

予想3Rのうち実行3R／27頭×29＝783セル（期待値 783）：CALCULATED 634・RULED-NEUTRAL 149・RULED-HOLD 0・NOT-APPLICABLE 0・UNRESOLVED 0。正式経路と同じセル検査：通過 783／。KRS実試行 0（外部Engine未呼出）。

## PAPERエンジン vs 公式29指数シャドー（同一出馬表）

比較3R：◎一致 1/3・順位相関（Spearman平均）0.54。シャドーは消費権限なし（Prediction/KRS/Ticket/Capital=false）。

## 水沢

| R | 発走（変更） | 状態 | 版 | 取得 | 保存 | 本命 | 買い目 | 結果 |
|---|---|---|---|---|---|---|---|---|
| [1R](MIZ_01.md) | 10:30 | PREDICTION_COMPLETE | 朝版 | 21:03 | 21:07 | ◎6 ソアサージュ | ワイド 6-5 / 6-7（2点）<br>三連複 5-6-10 / 2-5-6 / 3-5-6 / 5-6-8 / 5-6-7（5点）<br>計7点 |  |
| [2R](MIZ_02.md) | 11:05 | PREDICTION_COMPLETE | 朝版 | 21:08 | 21:08 | ◎8 エイシンウィゾール | ワイド 8-3 / 8-6（2点）<br>三連複 3-5-8 / 2-3-8 / 3-8-10 / 3-7-8 / 3-6-8（5点）<br>計7点 |  |
| 3R | 11:40 | DISCOVERED |  |  |  |  |  |  |
| 4R | 12:15 | DISCOVERED |  |  |  |  |  |  |
| 5R | 12:50 | DISCOVERED |  |  |  |  |  |  |
| 6R | 13:25 | DISCOVERED |  |  |  |  |  |  |
| 7R | 14:00 | DISCOVERED |  |  |  |  |  |  |
| 8R | 14:35 | DISCOVERED |  |  |  |  |  |  |
| 9R | 15:10 | DISCOVERED |  |  |  |  |  |  |
| 10R | 15:45 | DISCOVERED |  |  |  |  |  |  |
| 11R | 16:20 | DISCOVERED |  |  |  |  |  |  |
| 12R | 16:50 | DISCOVERED |  |  |  |  |  |  |

## 川崎

| R | 発走（変更） | 状態 | 版 | 取得 | 保存 | 本命 | 買い目 | 結果 |
|---|---|---|---|---|---|---|---|---|
| 1R | 15:00 | DISCOVERED |  |  |  |  |  |  |
| 2R | 15:30 | DISCOVERED |  |  |  |  |  |  |
| 3R | 16:00 | DISCOVERED |  |  |  |  |  |  |
| 4R | 16:30 | DISCOVERED |  |  |  |  |  |  |
| 5R | 17:00 | DISCOVERED |  |  |  |  |  |  |
| 6R | 17:30 | DISCOVERED |  |  |  |  |  |  |
| 7R | 18:00 | DISCOVERED |  |  |  |  |  |  |
| 8R | 18:30 | DISCOVERED |  |  |  |  |  |  |
| 9R | 19:05 | DISCOVERED |  |  |  |  |  |  |
| 10R | 19:40 | DISCOVERED |  |  |  |  |  |  |
| 11R | 20:15 | DISCOVERED |  |  |  |  |  |  |
| 12R | 20:50 | DISCOVERED |  |  |  |  |  |  |

## 金沢

| R | 発走（変更） | 状態 | 版 | 取得 | 保存 | 本命 | 買い目 | 結果 |
|---|---|---|---|---|---|---|---|---|
| 1R | 14:10 | DISCOVERED |  |  |  |  |  |  |
| 2R | 14:45 | DISCOVERED |  |  |  |  |  |  |
| 3R | 15:20 | DISCOVERED |  |  |  |  |  |  |
| 4R | 15:55 | DISCOVERED |  |  |  |  |  |  |
| 5R | 16:35 | DISCOVERED |  |  |  |  |  |  |
| 6R | 17:10 | DISCOVERED |  |  |  |  |  |  |
| 7R | 17:45 | DISCOVERED |  |  |  |  |  |  |
| 8R | 18:20 | DISCOVERED |  |  |  |  |  |  |
| 9R | 18:55 | DISCOVERED |  |  |  |  |  |  |
| 10R | 19:30 | DISCOVERED |  |  |  |  |  |  |
| 11R | 20:05 | DISCOVERED |  |  |  |  |  |  |
| 12R | 20:40 | DISCOVERED |  |  |  |  |  |  |

## 笠松

| R | 発走（変更） | 状態 | 版 | 取得 | 保存 | 本命 | 買い目 | 結果 |
|---|---|---|---|---|---|---|---|---|
| [1R](KSM_01.md) | 10:55 | PREDICTION_COMPLETE | 朝版 | 21:06 | 21:07 | ◎7 キナコチャン | 馬単 7→4,5,2（3点）<br>三連単 7→4,5→4,5,2,1,6（8点）<br>三連複 4-5-7 / 2-4-7 / 4-6-7 / 2-5-7 / 5-6-7（5点）<br>計16点 |  |
| 2R | 11:30 | DISCOVERED |  |  |  |  |  |  |
| 3R | 12:05 | DISCOVERED |  |  |  |  |  |  |
| 4R | 12:40 | DISCOVERED |  |  |  |  |  |  |
| 5R | 13:15 | DISCOVERED |  |  |  |  |  |  |
| 6R | 13:50 | DISCOVERED |  |  |  |  |  |  |
| 7R | 14:30 | DISCOVERED |  |  |  |  |  |  |
| 8R | 15:10 | DISCOVERED |  |  |  |  |  |  |
| 9R | 15:40 | DISCOVERED |  |  |  |  |  |  |
| 10R | 16:15 | DISCOVERED |  |  |  |  |  |  |

