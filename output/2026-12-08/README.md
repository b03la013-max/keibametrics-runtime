# ケイバメトリクス地方版 オートパイロット 2026-12-08

楽天競馬の公開出馬表（robots.txt許可範囲・61秒間隔）から v4.3 PAPER を自動計算し、公式29指数の算術をシャドー実行。未較正・購入なし・正式Productionではない。

## 全日Completion Gate

| 指標 | 実績 |
|---|---|
| 開催場Discovery | 4場（水沢・船橋・金沢・名古屋） |
| Race Discovery | 47R |
| 発走前予測完成 | 3/47（6%） |
| 発走前GitHub push検証（実バイト照合） | 0/47（0%） |
| 本人の受領操作 | 不要（Owner 2026-11-20「配信は届いている。配信ごとの受領操作はしたくない」）。記録のみで失敗・改善項目に数えない |
| 朝版または発走前版あり | 3/47（6%） |
| 未作成（MISSED_DEADLINE） | 0R |
| 失敗・保留 | 0R |
| 最初の失敗 | なし |
| 初回起動 / Plan完成 / 初予想 / 全Race初版完成 | 21:00:31 / 21:05:26 / 21:06:27 / 未達 |
| 最早発走 | 10:30 |
| Provider要求 | 8回・待機471秒 |

## 公式29指数シャドー（候補算術 materialize_candidate・正式Consumerではない）

予想3Rのうち実行3R／32頭×29＝928セル（期待値 928）：CALCULATED 752・RULED-NEUTRAL 176・RULED-HOLD 0・NOT-APPLICABLE 0・UNRESOLVED 0。正式経路と同じセル検査：通過 928／。KRS実試行 0（外部Engine未呼出）。

## PAPERエンジン vs 公式29指数シャドー（同一出馬表）

比較3R：◎一致 0/3・順位相関（Spearman平均）0.74。シャドーは消費権限なし（Prediction/KRS/Ticket/Capital=false）。

## 水沢

| R | 発走（変更） | 状態 | 版 | 取得 | 保存 | 本命 | 買い目 | 結果 |
|---|---|---|---|---|---|---|---|---|
| [1R](MIZ_01.md) | 10:30 | PREDICTION_COMPLETE | 朝版 | 21:02 | 21:06 | ◎1 ビップレジアス | ワイド 1-7 / 1-6<br>三連複 1-2-7 / 1-5-7 / 1-6-7 / 1-2-5 / 1-2-6 |  |
| [2R](MIZ_02.md) | 11:05 | PREDICTION_COMPLETE | 朝版 | 21:07 | 21:07 | ◎4 ユーベルジーク | ワイド 4-8 / 4-7<br>三連複 4-8-10 / 2-4-8 / 4-7-8 / 2-4-10 / 4-7-10 |  |
| [3R](MIZ_03.md) | 11:40 | PREDICTION_COMPLETE | 朝版 | 21:08 | 21:08 | ◎6 マトリカリア | ワイド 6-12 / 6-7<br>三連複 4-6-12 / 5-6-12 / 6-7-12 / 4-5-6 / 4-6-7 |  |
| 4R | 12:15 | DISCOVERED |  |  |  |  |  |  |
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

## 金沢

| R | 発走（変更） | 状態 | 版 | 取得 | 保存 | 本命 | 買い目 | 結果 |
|---|---|---|---|---|---|---|---|---|
| 1R | 14:30 | DISCOVERED |  |  |  |  |  |  |
| 2R | 15:05 | DISCOVERED |  |  |  |  |  |  |
| 3R | 15:45 | DISCOVERED |  |  |  |  |  |  |
| 4R | 16:20 | DISCOVERED |  |  |  |  |  |  |
| 5R | 16:55 | DISCOVERED |  |  |  |  |  |  |
| 6R | 17:30 | DISCOVERED |  |  |  |  |  |  |
| 7R | 18:10 | DISCOVERED |  |  |  |  |  |  |
| 8R | 18:45 | DISCOVERED |  |  |  |  |  |  |
| 9R | 19:20 | DISCOVERED |  |  |  |  |  |  |
| 10R | 20:00 | DISCOVERED |  |  |  |  |  |  |
| 11R | 20:40 | DISCOVERED |  |  |  |  |  |  |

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

