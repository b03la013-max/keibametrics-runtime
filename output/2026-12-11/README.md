# ケイバメトリクス地方版 オートパイロット 2026-12-11

楽天競馬の公開出馬表（robots.txt許可範囲・61秒間隔）から v4.3 PAPER を自動計算し、公式29指数の算術をシャドー実行。未較正・購入なし・正式Productionではない。

## 全日Completion Gate

| 指標 | 実績 |
|---|---|
| 開催場Discovery | 4場（船橋・金沢・名古屋・園田） |
| Race Discovery | 47R |
| 発走前予測完成 | 3/47（6%） |
| 発走前GitHub push検証（実バイト照合） | 0/47（0%） |
| 本人の受領操作 | 不要（Owner 2026-11-20「配信は届いている。配信ごとの受領操作はしたくない」）。記録のみで失敗・改善項目に数えない |
| 朝版または発走前版あり | 3/47（6%） |
| 未作成（MISSED_DEADLINE） | 0R |
| 失敗・保留 | 0R |
| 最初の失敗 | なし |
| 初回起動 / Plan完成 / 初予想 / 全Race初版完成 | 21:00:05 / 21:04:10 / 21:05:11 / 未達 |
| 最早発走 | 10:40 |
| Provider要求 | 8回・待機421秒 |

## 公式29指数シャドー（候補算術 materialize_candidate・正式Consumerではない）

予想3Rのうち実行3R／26頭×29＝754セル（期待値 754）：CALCULATED 607・RULED-NEUTRAL 147・RULED-HOLD 0・NOT-APPLICABLE 0・UNRESOLVED 0。正式経路と同じセル検査：通過 754／。KRS実試行 0（外部Engine未呼出）。

## PAPERエンジン vs 公式29指数シャドー（同一出馬表）

比較3R：◎一致 3/3・順位相関（Spearman平均）0.90。シャドーは消費権限なし（Prediction/KRS/Ticket/Capital=false）。

## 船橋

| R | 発走（変更） | 状態 | 版 | 取得 | 保存 | 本命 | 買い目 | 結果 |
|---|---|---|---|---|---|---|---|---|
| 1R | 14:45 | DISCOVERED |  |  |  |  |  |  |
| 2R | 15:15 | DISCOVERED |  |  |  |  |  |  |
| 3R | 15:45 | DISCOVERED |  |  |  |  |  |  |
| 4R | 16:20 | DISCOVERED |  |  |  |  |  |  |
| 5R | 16:50 | DISCOVERED |  |  |  |  |  |  |
| 6R | 17:20 | DISCOVERED |  |  |  |  |  |  |
| 7R | 17:55 | DISCOVERED |  |  |  |  |  |  |
| 8R | 18:30 | DISCOVERED |  |  |  |  |  |  |
| 9R | 19:05 | DISCOVERED |  |  |  |  |  |  |
| 10R | 19:40 | DISCOVERED |  |  |  |  |  |  |
| 11R | 20:15 | DISCOVERED |  |  |  |  |  |  |
| 12R | 20:50 | DISCOVERED |  |  |  |  |  |  |

## 金沢

| R | 発走（変更） | 状態 | 版 | 取得 | 保存 | 本命 | 買い目 | 結果 |
|---|---|---|---|---|---|---|---|---|
| 1R | 14:40 | DISCOVERED |  |  |  |  |  |  |
| 2R | 15:20 | DISCOVERED |  |  |  |  |  |  |
| 3R | 15:55 | DISCOVERED |  |  |  |  |  |  |
| 4R | 16:30 | DISCOVERED |  |  |  |  |  |  |
| 5R | 17:05 | DISCOVERED |  |  |  |  |  |  |
| 6R | 17:40 | DISCOVERED |  |  |  |  |  |  |
| 7R | 18:15 | DISCOVERED |  |  |  |  |  |  |
| 8R | 18:50 | DISCOVERED |  |  |  |  |  |  |
| 9R | 19:25 | DISCOVERED |  |  |  |  |  |  |
| 10R | 20:00 | DISCOVERED |  |  |  |  |  |  |
| 11R | 20:35 | DISCOVERED |  |  |  |  |  |  |

## 名古屋

| R | 発走（変更） | 状態 | 版 | 取得 | 保存 | 本命 | 買い目 | 結果 |
|---|---|---|---|---|---|---|---|---|
| 1R | 12:25 | DISCOVERED |  |  |  |  |  |  |
| 2R | 12:55 | DISCOVERED |  |  |  |  |  |  |
| 3R | 13:25 | DISCOVERED |  |  |  |  |  |  |
| 4R | 14:00 | DISCOVERED |  |  |  |  |  |  |
| 5R | 14:30 | DISCOVERED |  |  |  |  |  |  |
| 6R | 15:05 | DISCOVERED |  |  |  |  |  |  |
| 7R | 15:40 | DISCOVERED |  |  |  |  |  |  |
| 8R | 16:15 | DISCOVERED |  |  |  |  |  |  |
| 9R | 16:55 | DISCOVERED |  |  |  |  |  |  |
| 10R | 17:30 | DISCOVERED |  |  |  |  |  |  |
| 11R | 18:05 | DISCOVERED |  |  |  |  |  |  |
| 12R | 18:40 | DISCOVERED |  |  |  |  |  |  |

## 園田

| R | 発走（変更） | 状態 | 版 | 取得 | 保存 | 本命 | 買い目 | 結果 |
|---|---|---|---|---|---|---|---|---|
| [1R](SON_01.md) | 10:40 | PREDICTION_COMPLETE | 朝版 | 21:04 | 21:05 | ◎6 ナリタボニー | 馬単 6→7,8,9<br>三連単 6→7,8→7,8,9,5,3 |  |
| [2R](SON_02.md) | 11:10 | PREDICTION_COMPLETE | 朝版 | 21:06 | 21:06 | ◎7 タマゴ | ワイド 7-4 / 7-5<br>三連複 1-4-7 / 3-4-7 / 4-5-7 / 1-3-7 / 1-5-7 |  |
| [3R](SON_03.md) | 11:40 | PREDICTION_COMPLETE | 朝版 | 21:07 | 21:07 | ◎2 テーオーロビンソン | ワイド 2-3 / 2-5<br>三連複 2-3-6 / 2-3-8 / 2-3-5 / 2-6-8 / 2-5-6 |  |
| 4R | 12:10 | DISCOVERED |  |  |  |  |  |  |
| 5R | 12:40 | DISCOVERED |  |  |  |  |  |  |
| 6R | 13:10 | DISCOVERED |  |  |  |  |  |  |
| 7R | 13:45 | DISCOVERED |  |  |  |  |  |  |
| 8R | 14:20 | DISCOVERED |  |  |  |  |  |  |
| 9R | 14:55 | DISCOVERED |  |  |  |  |  |  |
| 10R | 15:30 | DISCOVERED |  |  |  |  |  |  |
| 11R | 16:05 | DISCOVERED |  |  |  |  |  |  |
| 12R | 16:40 | DISCOVERED |  |  |  |  |  |  |

