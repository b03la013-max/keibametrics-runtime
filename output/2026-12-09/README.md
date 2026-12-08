# ケイバメトリクス地方版 オートパイロット 2026-12-09

楽天競馬の公開出馬表（robots.txt許可範囲・61秒間隔）から v4.3 PAPER を自動計算し、公式29指数の算術をシャドー実行。未較正・購入なし・正式Productionではない。

## 全日Completion Gate

| 指標 | 実績 |
|---|---|
| 開催場Discovery | 4場（水沢・船橋・名古屋・園田） |
| Race Discovery | 48R |
| 発走前予測完成 | 4/48（8%） |
| 発走前GitHub push検証（実バイト照合） | 0/48（0%） |
| 本人の受領操作 | 不要（Owner 2026-11-20「配信は届いている。配信ごとの受領操作はしたくない」）。記録のみで失敗・改善項目に数えない |
| 朝版または発走前版あり | 4/48（8%） |
| 未作成（MISSED_DEADLINE） | 0R |
| 失敗・保留 | 0R |
| 最初の失敗 | なし |
| 初回起動 / Plan完成 / 初予想 / 全Race初版完成 | 21:01:17 / 21:06:12 / 21:07:13 / 未達 |
| 最早発走 | 10:30 |
| Provider要求 | 8回・待機461秒 |

## 公式29指数シャドー（候補算術 materialize_candidate・正式Consumerではない）

予想4Rのうち実行4R／39頭×29＝1131セル（期待値 1131）：CALCULATED 925・RULED-NEUTRAL 206・RULED-HOLD 0・NOT-APPLICABLE 0・UNRESOLVED 0。正式経路と同じセル検査：通過 1131／。KRS実試行 0（外部Engine未呼出）。

## PAPERエンジン vs 公式29指数シャドー（同一出馬表）

比較4R：◎一致 2/4・順位相関（Spearman平均）0.76。シャドーは消費権限なし（Prediction/KRS/Ticket/Capital=false）。

## 水沢

| R | 発走（変更） | 状態 | 版 | 取得 | 保存 | 本命 | 買い目 | 結果 |
|---|---|---|---|---|---|---|---|---|
| [1R](MIZ_01.md) | 10:30 | PREDICTION_COMPLETE | 朝版 | 21:03 | 21:07 | ◎3 メイショウオタモイ | 馬単 3→6,5,1<br>三連単 3→6,5→6,5,1,4,10 |  |
| [2R](MIZ_02.md) | 11:05 | PREDICTION_COMPLETE | 朝版 | 21:08 | 21:08 | ◎4 ロジマンボ | ワイド 4-11 / 4-9<br>三連複 4-10-11 / 2-4-11 / 4-9-11 / 2-4-10 / 4-9-10 |  |
| 3R | 11:45 | DISCOVERED |  |  |  |  |  |  |
| 4R | 12:20 | DISCOVERED |  |  |  |  |  |  |
| 5R | 12:50 | DISCOVERED |  |  |  |  |  |  |
| 6R | 13:25 | DISCOVERED |  |  |  |  |  |  |
| 7R | 14:00 | DISCOVERED |  |  |  |  |  |  |
| 8R | 14:35 | DISCOVERED |  |  |  |  |  |  |
| 9R | 15:15 | DISCOVERED |  |  |  |  |  |  |
| 10R | 15:50 | DISCOVERED |  |  |  |  |  |  |
| 11R | 16:25 | DISCOVERED |  |  |  |  |  |  |
| 12R | 17:00 | DISCOVERED |  |  |  |  |  |  |

## 船橋

| R | 発走（変更） | 状態 | 版 | 取得 | 保存 | 本命 | 買い目 | 結果 |
|---|---|---|---|---|---|---|---|---|
| 1R | 14:40 | DISCOVERED |  |  |  |  |  |  |
| 2R | 15:10 | DISCOVERED |  |  |  |  |  |  |
| 3R | 15:40 | DISCOVERED |  |  |  |  |  |  |
| 4R | 16:15 | DISCOVERED |  |  |  |  |  |  |
| 5R | 16:45 | DISCOVERED |  |  |  |  |  |  |
| 6R | 17:15 | DISCOVERED |  |  |  |  |  |  |
| 7R | 17:45 | DISCOVERED |  |  |  |  |  |  |
| 8R | 18:15 | DISCOVERED |  |  |  |  |  |  |
| 9R | 18:50 | DISCOVERED |  |  |  |  |  |  |
| 10R | 19:25 | DISCOVERED |  |  |  |  |  |  |
| 11R | 20:05 | DISCOVERED |  |  |  |  |  |  |
| 12R | 20:50 | DISCOVERED |  |  |  |  |  |  |

## 名古屋

| R | 発走（変更） | 状態 | 版 | 取得 | 保存 | 本命 | 買い目 | 結果 |
|---|---|---|---|---|---|---|---|---|
| 1R | 14:10 | DISCOVERED |  |  |  |  |  |  |
| 2R | 14:45 | DISCOVERED |  |  |  |  |  |  |
| 3R | 15:20 | DISCOVERED |  |  |  |  |  |  |
| 4R | 15:55 | DISCOVERED |  |  |  |  |  |  |
| 5R | 16:30 | DISCOVERED |  |  |  |  |  |  |
| 6R | 17:05 | DISCOVERED |  |  |  |  |  |  |
| 7R | 17:35 | DISCOVERED |  |  |  |  |  |  |
| 8R | 18:05 | DISCOVERED |  |  |  |  |  |  |
| 9R | 18:35 | DISCOVERED |  |  |  |  |  |  |
| 10R | 19:10 | DISCOVERED |  |  |  |  |  |  |
| 11R | 19:50 | DISCOVERED |  |  |  |  |  |  |
| 12R | 20:30 | DISCOVERED |  |  |  |  |  |  |

## 園田

| R | 発走（変更） | 状態 | 版 | 取得 | 保存 | 本命 | 買い目 | 結果 |
|---|---|---|---|---|---|---|---|---|
| [1R](SON_01.md) | 10:35 | PREDICTION_COMPLETE | 朝版 | 21:06 | 21:07 | ◎9 フッカツラヴ | 馬単 9→5,10,7<br>三連単 9→5,10→5,10,7,4,6 |  |
| [2R](SON_02.md) | 11:05 | PREDICTION_COMPLETE | 朝版 | 21:09 | 21:09 | ◎6 ルジュエ | 馬単 6→5,4,7<br>三連単 6→5,4→5,4,7,2,3 |  |
| 3R | 11:35 | DISCOVERED |  |  |  |  |  |  |
| 4R | 12:05 | DISCOVERED |  |  |  |  |  |  |
| 5R | 12:35 | DISCOVERED |  |  |  |  |  |  |
| 6R | 13:10 | DISCOVERED |  |  |  |  |  |  |
| 7R | 13:45 | DISCOVERED |  |  |  |  |  |  |
| 8R | 14:20 | DISCOVERED |  |  |  |  |  |  |
| 9R | 14:55 | DISCOVERED |  |  |  |  |  |  |
| 10R | 15:30 | DISCOVERED |  |  |  |  |  |  |
| 11R | 16:05 | DISCOVERED |  |  |  |  |  |  |
| 12R | 16:40 | DISCOVERED |  |  |  |  |  |  |

