# ケイバメトリクス地方版 オートパイロット 2026-12-22

楽天競馬の公開出馬表（robots.txt許可範囲・61秒間隔）から v4.3 PAPER を自動計算し、公式29指数の算術をシャドー実行。未較正・購入なし・正式Productionではない。

## 全日Completion Gate

| 指標 | 実績 |
|---|---|
| 開催場Discovery | 4場（浦和・金沢・名古屋・園田） |
| Race Discovery | 48R |
| 発走前予測完成 | 3/48（6%） |
| 発走前GitHub push検証（実バイト照合） | 0/48（0%） |
| 本人の受領操作 | 不要（Owner 2026-11-20「配信は届いている。配信ごとの受領操作はしたくない」）。記録のみで失敗・改善項目に数えない |
| 朝版または発走前版あり | 3/48（6%） |
| 未作成（MISSED_DEADLINE） | 0R |
| 失敗・保留 | 0R |
| 最初の失敗 | なし |
| 初回起動 / Plan完成 / 初予想 / 全Race初版完成 | 21:00:29 / 21:05:19 / 21:06:22 / 未達 |
| 最早発走 | 10:40 |
| Provider要求 | 8回・待機467秒 |

## 公式29指数シャドー（候補算術 materialize_candidate・正式Consumerではない）

予想3Rのうち実行3R／27頭×29＝783セル（期待値 783）：CALCULATED 641・RULED-NEUTRAL 142・RULED-HOLD 0・NOT-APPLICABLE 0・UNRESOLVED 0。正式経路と同じセル検査：通過 783／。KRS実試行 0（外部Engine未呼出）。

## PAPERエンジン vs 公式29指数シャドー（同一出馬表）

比較3R：◎一致 1/3・順位相関（Spearman平均）0.79。シャドーは消費権限なし（Prediction/KRS/Ticket/Capital=false）。

## 浦和

| R | 発走（変更） | 状態 | 版 | 取得 | 保存 | 本命 | 買い目 | 結果 |
|---|---|---|---|---|---|---|---|---|
| 1R | 12:20 | DISCOVERED |  |  |  |  |  |  |
| 2R | 12:50 | DISCOVERED |  |  |  |  |  |  |
| 3R | 13:20 | DISCOVERED |  |  |  |  |  |  |
| 4R | 13:50 | DISCOVERED |  |  |  |  |  |  |
| 5R | 14:20 | DISCOVERED |  |  |  |  |  |  |
| 6R | 14:50 | DISCOVERED |  |  |  |  |  |  |
| 7R | 15:25 | DISCOVERED |  |  |  |  |  |  |
| 8R | 16:00 | DISCOVERED |  |  |  |  |  |  |
| 9R | 16:35 | DISCOVERED |  |  |  |  |  |  |
| 10R | 17:10 | DISCOVERED |  |  |  |  |  |  |
| 11R | 17:45 | DISCOVERED |  |  |  |  |  |  |
| 12R | 18:20 | DISCOVERED |  |  |  |  |  |  |

## 金沢

| R | 発走（変更） | 状態 | 版 | 取得 | 保存 | 本命 | 買い目 | 結果 |
|---|---|---|---|---|---|---|---|---|
| 1R | 12:25 | DISCOVERED |  |  |  |  |  |  |
| 2R | 13:00 | DISCOVERED |  |  |  |  |  |  |
| 3R | 13:35 | DISCOVERED |  |  |  |  |  |  |
| 4R | 14:10 | DISCOVERED |  |  |  |  |  |  |
| 5R | 14:45 | DISCOVERED |  |  |  |  |  |  |
| 6R | 15:20 | DISCOVERED |  |  |  |  |  |  |
| 7R | 15:55 | DISCOVERED |  |  |  |  |  |  |
| 8R | 16:30 | DISCOVERED |  |  |  |  |  |  |
| 9R | 17:05 | DISCOVERED |  |  |  |  |  |  |
| 10R | 17:40 | DISCOVERED |  |  |  |  |  |  |
| 11R | 18:15 | DISCOVERED |  |  |  |  |  |  |
| 12R | 18:50 | DISCOVERED |  |  |  |  |  |  |

## 名古屋

| R | 発走（変更） | 状態 | 版 | 取得 | 保存 | 本命 | 買い目 | 結果 |
|---|---|---|---|---|---|---|---|---|
| 1R | 14:35 | DISCOVERED |  |  |  |  |  |  |
| 2R | 15:10 | DISCOVERED |  |  |  |  |  |  |
| 3R | 15:45 | DISCOVERED |  |  |  |  |  |  |
| 4R | 16:20 | DISCOVERED |  |  |  |  |  |  |
| 5R | 16:55 | DISCOVERED |  |  |  |  |  |  |
| 6R | 17:25 | DISCOVERED |  |  |  |  |  |  |
| 7R | 18:00 | DISCOVERED |  |  |  |  |  |  |
| 8R | 18:35 | DISCOVERED |  |  |  |  |  |  |
| 9R | 19:05 | DISCOVERED |  |  |  |  |  |  |
| 10R | 19:40 | DISCOVERED |  |  |  |  |  |  |
| 11R | 20:15 | DISCOVERED |  |  |  |  |  |  |
| 12R | 20:50 | DISCOVERED |  |  |  |  |  |  |

## 園田

| R | 発走（変更） | 状態 | 版 | 取得 | 保存 | 本命 | 買い目 | 結果 |
|---|---|---|---|---|---|---|---|---|
| [1R](SON_01.md) | 10:40 | PREDICTION_COMPLETE | 朝版 | 21:05 | 21:06 | ◎8 ピエスダルジャン | ワイド 8-6 / 8-1（2点）<br>三連複 6-8-10 / 6-8-9 / 2-6-8 / 5-6-8 / 1-6-8（5点）<br>計7点 |  |
| [2R](SON_02.md) | 11:10 | PREDICTION_COMPLETE | 朝版 | 21:07 | 21:07 | ◎8 ブザービーター | ワイド 8-3 / 8-4（2点）<br>三連複 3-6-8 / 3-5-8 / 3-4-8 / 5-6-8 / 4-6-8（5点）<br>計7点 |  |
| [3R](SON_03.md) | 11:40 | PREDICTION_COMPLETE | 朝版 | 21:08 | 21:08 | ◎4 ワキノフラッシュ | ワイド 4-8 / 4-2（2点）<br>三連複 4-8-9 / 4-6-8 / 2-4-8 / 4-6-9 / 2-4-9（5点）<br>計7点 |  |
| 4R | 12:10 | DISCOVERED |  |  |  |  |  |  |
| 5R | 12:45 | DISCOVERED |  |  |  |  |  |  |
| 6R | 13:20 | DISCOVERED |  |  |  |  |  |  |
| 7R | 14:00 | DISCOVERED |  |  |  |  |  |  |
| 8R | 14:30 | DISCOVERED |  |  |  |  |  |  |
| 9R | 15:00 | DISCOVERED |  |  |  |  |  |  |
| 10R | 15:35 | DISCOVERED |  |  |  |  |  |  |
| 11R | 16:10 | DISCOVERED |  |  |  |  |  |  |
| 12R | 16:45 | DISCOVERED |  |  |  |  |  |  |

