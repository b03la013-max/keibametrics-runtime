# ケイバメトリクス地方版 オートパイロット 2026-12-31

楽天競馬の公開出馬表（robots.txt許可範囲・61秒間隔）から v4.3 PAPER を自動計算し、公式29指数の算術をシャドー実行。未較正・購入なし・正式Productionではない。

## 全日Completion Gate

| 指標 | 実績 |
|---|---|
| 開催場Discovery | 5場（水沢・大井・笠松・園田・高知） |
| Race Discovery | 59R |
| 発走前予測完成 | 4/59（7%） |
| 発走前GitHub push検証（実バイト照合） | 0/59（0%） |
| 本人の受領操作 | 不要（Owner 2026-11-20「配信は届いている。配信ごとの受領操作はしたくない」）。記録のみで失敗・改善項目に数えない |
| 朝版または発走前版あり | 4/59（7%） |
| 未作成（MISSED_DEADLINE） | 0R |
| 失敗・保留 | 0R |
| 最初の失敗 | なし |
| 初回起動 / Plan完成 / 初予想 / 全Race初版完成 | 21:01:41 / 21:06:48 / 21:07:51 / 未達 |
| 最早発走 | 10:20 |
| Provider要求 | 8回・待機403秒 |

## 公式29指数シャドー（候補算術 materialize_candidate・正式Consumerではない）

予想4Rのうち実行4R／40頭×29＝1160セル（期待値 1160）：CALCULATED 940・RULED-NEUTRAL 220・RULED-HOLD 0・NOT-APPLICABLE 0・UNRESOLVED 0。正式経路と同じセル検査：通過 1160／。KRS実試行 0（外部Engine未呼出）。

## PAPERエンジン vs 公式29指数シャドー（同一出馬表）

比較4R：◎一致 1/4・順位相関（Spearman平均）0.42。シャドーは消費権限なし（Prediction/KRS/Ticket/Capital=false）。

## 水沢

| R | 発走（変更） | 状態 | 版 | 取得 | 保存 | 本命 | 買い目 | 結果 |
|---|---|---|---|---|---|---|---|---|
| [1R](MIZ_01.md) | 10:30 | PREDICTION_COMPLETE | 朝版 | 21:02 | 21:08 | ◎10 トキノシャトー | ワイド 10-4 / 10-11（2点）<br>三連複 4-7-10 / 2-4-10 / 4-10-11 / 2-7-10 / 7-10-11（5点）<br>計7点 |  |
| 2R | 11:05 | DISCOVERED |  |  |  |  |  |  |
| 3R | 11:45 | DISCOVERED |  |  |  |  |  |  |
| 4R | 12:20 | DISCOVERED |  |  |  |  |  |  |
| 5R | 12:55 | DISCOVERED |  |  |  |  |  |  |
| 6R | 13:30 | DISCOVERED |  |  |  |  |  |  |
| 7R | 14:05 | DISCOVERED |  |  |  |  |  |  |
| 8R | 14:35 | DISCOVERED |  |  |  |  |  |  |
| 9R | 15:10 | DISCOVERED |  |  |  |  |  |  |
| 10R | 15:50 | DISCOVERED |  |  |  |  |  |  |
| 11R | 16:25 | DISCOVERED |  |  |  |  |  |  |
| 12R | 17:00 | DISCOVERED |  |  |  |  |  |  |

## 大井

| R | 発走（変更） | 状態 | 版 | 取得 | 保存 | 本命 | 買い目 | 結果 |
|---|---|---|---|---|---|---|---|---|
| 1R | 11:00 | DISCOVERED |  |  |  |  |  |  |
| 2R | 11:35 | DISCOVERED |  |  |  |  |  |  |
| 3R | 12:10 | DISCOVERED |  |  |  |  |  |  |
| 4R | 12:45 | DISCOVERED |  |  |  |  |  |  |
| 5R | 13:20 | DISCOVERED |  |  |  |  |  |  |
| 6R | 13:55 | DISCOVERED |  |  |  |  |  |  |
| 7R | 14:30 | DISCOVERED |  |  |  |  |  |  |
| 8R | 15:05 | DISCOVERED |  |  |  |  |  |  |
| 9R | 15:45 | DISCOVERED |  |  |  |  |  |  |
| 10R | 16:30 | DISCOVERED |  |  |  |  |  |  |
| 11R | 17:10 | DISCOVERED |  |  |  |  |  |  |
| 12R | 17:50 | DISCOVERED |  |  |  |  |  |  |

## 笠松

| R | 発走（変更） | 状態 | 版 | 取得 | 保存 | 本命 | 買い目 | 結果 |
|---|---|---|---|---|---|---|---|---|
| [1R](KSM_01.md) | 10:20 | PREDICTION_COMPLETE | 朝版 | 21:04 | 21:07 | ◎8 ガラード | ワイド 8-5 / 8-3（2点）<br>三連複 5-6-8 / 1-5-8 / 3-5-8 / 1-6-8 / 3-6-8（5点）<br>計7点 |  |
| [2R](KSM_02.md) | 10:50 | PREDICTION_COMPLETE | 朝版 | 21:08 | 21:08 | ◎9 シャンドラテ | ワイド 9-6 / 9-2（2点）<br>三連複 6-7-9 / 3-6-9 / 2-6-9 / 3-7-9 / 2-7-9（5点）<br>計7点 |  |
| 3R | 11:20 | DISCOVERED |  |  |  |  |  |  |
| 4R | 12:00 | DISCOVERED |  |  |  |  |  |  |
| 5R | 12:30 | DISCOVERED |  |  |  |  |  |  |
| 6R | 13:05 | DISCOVERED |  |  |  |  |  |  |
| 7R | 13:35 | DISCOVERED |  |  |  |  |  |  |
| 8R | 14:10 | DISCOVERED |  |  |  |  |  |  |
| 9R | 14:40 | DISCOVERED |  |  |  |  |  |  |
| 10R | 15:20 | DISCOVERED |  |  |  |  |  |  |
| 11R | 15:55 | DISCOVERED |  |  |  |  |  |  |

## 園田

| R | 発走（変更） | 状態 | 版 | 取得 | 保存 | 本命 | 買い目 | 結果 |
|---|---|---|---|---|---|---|---|---|
| [1R](SON_01.md) | 10:40 | PREDICTION_COMPLETE | 朝版 | 21:05 | 21:08 | ◎5 エンドレステイル | ワイド 5-4 / 5-6（2点）<br>三連複 3-4-5 / 1-4-5 / 4-5-10 / 4-5-8 / 4-5-6（5点）<br>計7点 |  |
| 2R | 11:10 | DISCOVERED |  |  |  |  |  |  |
| 3R | 11:40 | DISCOVERED |  |  |  |  |  |  |
| 4R | 12:10 | DISCOVERED |  |  |  |  |  |  |
| 5R | 12:40 | DISCOVERED |  |  |  |  |  |  |
| 6R | 13:10 | DISCOVERED |  |  |  |  |  |  |
| 7R | 13:45 | DISCOVERED |  |  |  |  |  |  |
| 8R | 14:20 | DISCOVERED |  |  |  |  |  |  |
| 9R | 14:55 | DISCOVERED |  |  |  |  |  |  |
| 10R | 15:30 | DISCOVERED |  |  |  |  |  |  |
| 11R | 16:05 | DISCOVERED |  |  |  |  |  |  |
| 12R | 16:42 | DISCOVERED |  |  |  |  |  |  |

## 高知

| R | 発走（変更） | 状態 | 版 | 取得 | 保存 | 本命 | 買い目 | 結果 |
|---|---|---|---|---|---|---|---|---|
| 1R | 13:45 | DISCOVERED |  |  |  |  |  |  |
| 2R | 14:15 | DISCOVERED |  |  |  |  |  |  |
| 3R | 14:45 | DISCOVERED |  |  |  |  |  |  |
| 4R | 15:15 | DISCOVERED |  |  |  |  |  |  |
| 5R | 15:50 | DISCOVERED |  |  |  |  |  |  |
| 6R | 16:20 | DISCOVERED |  |  |  |  |  |  |
| 7R | 16:55 | DISCOVERED |  |  |  |  |  |  |
| 8R | 17:30 | DISCOVERED |  |  |  |  |  |  |
| 9R | 18:10 | DISCOVERED |  |  |  |  |  |  |
| 10R | 18:40 | DISCOVERED |  |  |  |  |  |  |
| 11R | 19:15 | DISCOVERED |  |  |  |  |  |  |
| 12R | 19:50 | DISCOVERED |  |  |  |  |  |  |

