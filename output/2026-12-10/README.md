# ケイバメトリクス地方版 オートパイロット 2026-12-10

楽天競馬の公開出馬表（robots.txt許可範囲・61秒間隔）から v4.3 PAPER を自動計算し、公式29指数の算術をシャドー実行。未較正・購入なし・正式Productionではない。

## 全日Completion Gate

| 指標 | 実績 |
|---|---|
| 開催場Discovery | 3場（船橋・名古屋・園田） |
| Race Discovery | 36R |
| 発走前予測完成 | 4/36（11%） |
| 発走前GitHub push検証（実バイト照合） | 0/36（0%） |
| 本人の受領操作 | 不要（Owner 2026-11-20「配信は届いている。配信ごとの受領操作はしたくない」）。記録のみで失敗・改善項目に数えない |
| 朝版または発走前版あり | 4/36（11%） |
| 未作成（MISSED_DEADLINE） | 0R |
| 失敗・保留 | 0R |
| 最初の失敗 | なし |
| 初回起動 / Plan完成 / 初予想 / 全Race初版完成 | 21:00:33 / 21:03:37 / 21:04:38 / 未達 |
| 最早発走 | 10:40 |
| Provider要求 | 8回・待機421秒 |

## 公式29指数シャドー（候補算術 materialize_candidate・正式Consumerではない）

予想4Rのうち実行4R／35頭×29＝1015セル（期待値 1015）：CALCULATED 823・RULED-NEUTRAL 192・RULED-HOLD 0・NOT-APPLICABLE 0・UNRESOLVED 0。正式経路と同じセル検査：通過 1015／。KRS実試行 0（外部Engine未呼出）。

## PAPERエンジン vs 公式29指数シャドー（同一出馬表）

比較4R：◎一致 2/4・順位相関（Spearman平均）0.58。シャドーは消費権限なし（Prediction/KRS/Ticket/Capital=false）。

## 船橋

| R | 発走（変更） | 状態 | 版 | 取得 | 保存 | 本命 | 買い目 | 結果 |
|---|---|---|---|---|---|---|---|---|
| 1R | 14:45 | DISCOVERED |  |  |  |  |  |  |
| 2R | 15:15 | DISCOVERED |  |  |  |  |  |  |
| 3R | 15:45 | DISCOVERED |  |  |  |  |  |  |
| 4R | 16:20 | DISCOVERED |  |  |  |  |  |  |
| 5R | 16:50 | DISCOVERED |  |  |  |  |  |  |
| 6R | 17:20 | DISCOVERED |  |  |  |  |  |  |
| 7R | 17:50 | DISCOVERED |  |  |  |  |  |  |
| 8R | 18:25 | DISCOVERED |  |  |  |  |  |  |
| 9R | 18:55 | DISCOVERED |  |  |  |  |  |  |
| 10R | 19:35 | DISCOVERED |  |  |  |  |  |  |
| 11R | 20:15 | DISCOVERED |  |  |  |  |  |  |
| 12R | 20:50 | DISCOVERED |  |  |  |  |  |  |

## 名古屋

| R | 発走（変更） | 状態 | 版 | 取得 | 保存 | 本命 | 買い目 | 結果 |
|---|---|---|---|---|---|---|---|---|
| 1R | 14:05 | DISCOVERED |  |  |  |  |  |  |
| 2R | 14:40 | DISCOVERED |  |  |  |  |  |  |
| 3R | 15:20 | DISCOVERED |  |  |  |  |  |  |
| 4R | 15:55 | DISCOVERED |  |  |  |  |  |  |
| 5R | 16:30 | DISCOVERED |  |  |  |  |  |  |
| 6R | 17:05 | DISCOVERED |  |  |  |  |  |  |
| 7R | 17:40 | DISCOVERED |  |  |  |  |  |  |
| 8R | 18:15 | DISCOVERED |  |  |  |  |  |  |
| 9R | 18:45 | DISCOVERED |  |  |  |  |  |  |
| 10R | 19:25 | DISCOVERED |  |  |  |  |  |  |
| 11R | 20:00 | DISCOVERED |  |  |  |  |  |  |
| 12R | 20:35 | DISCOVERED |  |  |  |  |  |  |

## 園田

| R | 発走（変更） | 状態 | 版 | 取得 | 保存 | 本命 | 買い目 | 結果 |
|---|---|---|---|---|---|---|---|---|
| [1R](SON_01.md) | 10:40 | PREDICTION_COMPLETE | 朝版 | 21:03 | 21:04 | ◎6 フェイスナイン | ワイド 6-10 / 6-2<br>三連複 4-6-10 / 5-6-10 / 2-6-10 / 4-5-6 / 2-4-6 |  |
| [2R](SON_02.md) | 11:10 | PREDICTION_COMPLETE | 朝版 | 21:05 | 21:05 | ◎1 マミーユウガ | ワイド 1-4 / 1-3<br>三連複 1-2-4 / 1-4-5 / 1-3-4 / 1-2-5 / 1-2-3 |  |
| [3R](SON_03.md) | 11:40 | PREDICTION_COMPLETE | 朝版 | 21:06 | 21:06 | ◎7 マカロンブルー | ワイド 7-3 / 7-4<br>三連複 1-3-7 / 3-7-8 / 3-4-7 / 1-7-8 / 1-4-7 |  |
| [4R](SON_04.md) | 12:10 | PREDICTION_COMPLETE | 朝版 | 21:07 | 21:07 | ◎3 リアンソリッド | 馬単 3→8,9,4<br>三連単 3→8,9→8,9,4,1,10 |  |
| 5R | 12:40 | DISCOVERED |  |  |  |  |  |  |
| 6R | 13:10 | DISCOVERED |  |  |  |  |  |  |
| 7R | 13:45 | DISCOVERED |  |  |  |  |  |  |
| 8R | 14:20 | DISCOVERED |  |  |  |  |  |  |
| 9R | 14:55 | DISCOVERED |  |  |  |  |  |  |
| 10R | 15:30 | DISCOVERED |  |  |  |  |  |  |
| 11R | 16:05 | DISCOVERED |  |  |  |  |  |  |
| 12R | 16:40 | DISCOVERED |  |  |  |  |  |  |

