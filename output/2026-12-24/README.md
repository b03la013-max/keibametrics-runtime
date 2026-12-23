# ケイバメトリクス地方版 オートパイロット 2026-12-24

楽天競馬の公開出馬表（robots.txt許可範囲・61秒間隔）から v4.3 PAPER を自動計算し、公式29指数の算術をシャドー実行。未較正・購入なし・正式Productionではない。

## 全日Completion Gate

| 指標 | 実績 |
|---|---|
| 開催場Discovery | 4場（浦和・大井・名古屋・園田） |
| Race Discovery | 47R |
| 発走前予測完成 | 3/47（6%） |
| 発走前GitHub push検証（実バイト照合） | 0/47（0%） |
| 本人の受領操作 | 不要（Owner 2026-11-20「配信は届いている。配信ごとの受領操作はしたくない」）。記録のみで失敗・改善項目に数えない |
| 朝版または発走前版あり | 3/47（6%） |
| 未作成（MISSED_DEADLINE） | 0R |
| 失敗・保留 | 0R |
| 最初の失敗 | なし |
| 初回起動 / Plan完成 / 初予想 / 全Race初版完成 | 21:00:02 / 21:04:09 / 21:05:11 / 未達 |
| 最早発走 | 10:45 |
| Provider要求 | 8回・待機422秒 |

## 公式29指数シャドー（候補算術 materialize_candidate・正式Consumerではない）

予想3Rのうち実行3R／25頭×29＝725セル（期待値 725）：CALCULATED 592・RULED-NEUTRAL 133・RULED-HOLD 0・NOT-APPLICABLE 0・UNRESOLVED 0。正式経路と同じセル検査：通過 725／。KRS実試行 0（外部Engine未呼出）。

## PAPERエンジン vs 公式29指数シャドー（同一出馬表）

比較3R：◎一致 1/3・順位相関（Spearman平均）0.56。シャドーは消費権限なし（Prediction/KRS/Ticket/Capital=false）。

## 浦和

| R | 発走（変更） | 状態 | 版 | 取得 | 保存 | 本命 | 買い目 | 結果 |
|---|---|---|---|---|---|---|---|---|
| 1R | 12:10 | DISCOVERED |  |  |  |  |  |  |
| 2R | 12:40 | DISCOVERED |  |  |  |  |  |  |
| 3R | 13:10 | DISCOVERED |  |  |  |  |  |  |
| 4R | 13:40 | DISCOVERED |  |  |  |  |  |  |
| 5R | 14:10 | DISCOVERED |  |  |  |  |  |  |
| 6R | 14:40 | DISCOVERED |  |  |  |  |  |  |
| 7R | 15:15 | DISCOVERED |  |  |  |  |  |  |
| 8R | 15:50 | DISCOVERED |  |  |  |  |  |  |
| 9R | 16:25 | DISCOVERED |  |  |  |  |  |  |
| 10R | 17:00 | DISCOVERED |  |  |  |  |  |  |
| 11R | 17:35 | DISCOVERED |  |  |  |  |  |  |
| 12R | 18:10 | DISCOVERED |  |  |  |  |  |  |

## 大井

| R | 発走（変更） | 状態 | 版 | 取得 | 保存 | 本命 | 買い目 | 結果 |
|---|---|---|---|---|---|---|---|---|
| 1R | 14:55 | DISCOVERED |  |  |  |  |  |  |
| 2R | 15:30 | DISCOVERED |  |  |  |  |  |  |
| 3R | 16:05 | DISCOVERED |  |  |  |  |  |  |
| 4R | 16:40 | DISCOVERED |  |  |  |  |  |  |
| 5R | 17:15 | DISCOVERED |  |  |  |  |  |  |
| 6R | 17:50 | DISCOVERED |  |  |  |  |  |  |
| 7R | 18:25 | DISCOVERED |  |  |  |  |  |  |
| 8R | 19:00 | DISCOVERED |  |  |  |  |  |  |
| 9R | 19:35 | DISCOVERED |  |  |  |  |  |  |
| 10R | 20:10 | DISCOVERED |  |  |  |  |  |  |
| 11R | 20:50 | DISCOVERED |  |  |  |  |  |  |

## 名古屋

| R | 発走（変更） | 状態 | 版 | 取得 | 保存 | 本命 | 買い目 | 結果 |
|---|---|---|---|---|---|---|---|---|
| 1R | 14:18 | DISCOVERED |  |  |  |  |  |  |
| 2R | 14:48 | DISCOVERED |  |  |  |  |  |  |
| 3R | 15:23 | DISCOVERED |  |  |  |  |  |  |
| 4R | 15:58 | DISCOVERED |  |  |  |  |  |  |
| 5R | 16:33 | DISCOVERED |  |  |  |  |  |  |
| 6R | 17:08 | DISCOVERED |  |  |  |  |  |  |
| 7R | 17:43 | DISCOVERED |  |  |  |  |  |  |
| 8R | 18:20 | DISCOVERED |  |  |  |  |  |  |
| 9R | 18:50 | DISCOVERED |  |  |  |  |  |  |
| 10R | 19:25 | DISCOVERED |  |  |  |  |  |  |
| 11R | 20:00 | DISCOVERED |  |  |  |  |  |  |
| 12R | 20:40 | DISCOVERED |  |  |  |  |  |  |

## 園田

| R | 発走（変更） | 状態 | 版 | 取得 | 保存 | 本命 | 買い目 | 結果 |
|---|---|---|---|---|---|---|---|---|
| [1R](SON_01.md) | 10:45 | PREDICTION_COMPLETE | 朝版 | 21:04 | 21:05 | ◎2 テイケイウェリナ | ワイド 2-1 / 2-7（2点）<br>三連複 1-2-4 / 1-2-6 / 1-2-7 / 2-4-6 / 2-4-7（5点）<br>計7点 |  |
| [2R](SON_02.md) | 11:15 | PREDICTION_COMPLETE | 朝版 | 21:06 | 21:06 | ◎2 コスモアンタレス | ワイド 2-4 / 2-3（2点）<br>三連複 2-4-6 / 2-4-5 / 2-3-4 / 2-5-6 / 2-3-6（5点）<br>計7点 |  |
| [3R](SON_03.md) | 11:45 | PREDICTION_COMPLETE | 朝版 | 21:07 | 21:07 | ◎7 アドフランマム | ワイド 7-8 / 7-1（2点）<br>三連複 5-7-8 / 4-7-8 / 1-7-8 / 4-5-7 / 1-5-7（5点）<br>計7点 |  |
| 4R | 12:20 | DISCOVERED |  |  |  |  |  |  |
| 5R | 12:55 | DISCOVERED |  |  |  |  |  |  |
| 6R | 13:30 | DISCOVERED |  |  |  |  |  |  |
| 7R | 14:00 | DISCOVERED |  |  |  |  |  |  |
| 8R | 14:30 | DISCOVERED |  |  |  |  |  |  |
| 9R | 15:05 | DISCOVERED |  |  |  |  |  |  |
| 10R | 15:40 | DISCOVERED |  |  |  |  |  |  |
| 11R | 16:15 | DISCOVERED |  |  |  |  |  |  |
| 12R | 16:45 | DISCOVERED |  |  |  |  |  |  |

