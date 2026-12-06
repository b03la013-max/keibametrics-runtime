# ケイバメトリクス地方版 オートパイロット 2026-12-07

楽天競馬の公開出馬表（robots.txt許可範囲・61秒間隔）から v4.3 PAPER を自動計算し、公式29指数の算術をシャドー実行。未較正・購入なし・正式Productionではない。

## 全日Completion Gate

| 指標 | 実績 |
|---|---|
| 開催場Discovery | 4場（水沢・船橋・名古屋・佐賀） |
| Race Discovery | 48R |
| 発走前予測完成 | 4/48（8%） |
| 発走前GitHub push検証（実バイト照合） | 0/48（0%） |
| 本人の受領操作 | 不要（Owner 2026-11-20「配信は届いている。配信ごとの受領操作はしたくない」）。記録のみで失敗・改善項目に数えない |
| 朝版または発走前版あり | 4/48（8%） |
| 未作成（MISSED_DEADLINE） | 0R |
| 失敗・保留 | 0R |
| 最初の失敗 | なし |
| 初回起動 / Plan完成 / 初予想 / 全Race初版完成 | 00:00:10 / 00:04:15 / 00:04:25 / 未達 |
| 最早発走 | 10:35 |
| Provider要求 | 8回・待機412秒 |

## 公式29指数シャドー（候補算術 materialize_candidate・正式Consumerではない）

予想4Rのうち実行4R／41頭×29＝1189セル（期待値 1189）：CALCULATED 956・RULED-NEUTRAL 233・RULED-HOLD 0・NOT-APPLICABLE 0・UNRESOLVED 0。正式経路と同じセル検査：通過 1189／。KRS実試行 0（外部Engine未呼出）。

## PAPERエンジン vs 公式29指数シャドー（同一出馬表）

比較4R：◎一致 1/4・順位相関（Spearman平均）0.56。シャドーは消費権限なし（Prediction/KRS/Ticket/Capital=false）。

## 水沢

| R | 発走（変更） | 状態 | 版 | 取得 | 保存 | 本命 | 買い目 | 結果 |
|---|---|---|---|---|---|---|---|---|
| [1R](MIZ_01.md) | 10:35 | PREDICTION_COMPLETE | 朝版 | 00:01 | 00:04 | ◎7 ファミリーアイ | ワイド 7-3 / 7-8<br>三連複 3-5-7 / 3-7-9 / 1-3-7 / 3-6-7 / 3-7-8 |  |
| [2R](MIZ_02.md) | 11:10 | PREDICTION_COMPLETE | 朝版 | 00:05 | 00:05 | ◎5 カイノマクアケ | ワイド 5-8 / 5-1<br>三連複 3-5-8 / 2-5-8 / 1-5-8 / 2-3-5 / 1-3-5 |  |
| [3R](MIZ_03.md) | 11:45 | PREDICTION_COMPLETE | 朝版 | 00:06 | 00:06 | ◎4 クレバー | ワイド 4-11 / 4-10<br>三連複 4-6-11 / 4-8-11 / 4-10-11 / 4-6-8 / 4-6-10 |  |
| [4R](MIZ_04.md) | 12:20 | PREDICTION_COMPLETE | 朝版 | 00:07 | 00:07 | ◎10 ピースラッキー | ワイド 10-8 / 10-7<br>三連複 5-8-10 / 3-8-10 / 7-8-10 / 3-5-10 / 5-7-10 |  |
| 5R | 12:55 | DISCOVERED |  |  |  |  |  |  |
| 6R | 13:30 | DISCOVERED |  |  |  |  |  |  |
| 7R | 14:05 | DISCOVERED |  |  |  |  |  |  |
| 8R | 14:40 | DISCOVERED |  |  |  |  |  |  |
| 9R | 15:20 | DISCOVERED |  |  |  |  |  |  |
| 10R | 15:55 | DISCOVERED |  |  |  |  |  |  |
| 11R | 16:30 | DISCOVERED |  |  |  |  |  |  |
| 12R | 17:05 | DISCOVERED |  |  |  |  |  |  |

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

## 名古屋

| R | 発走（変更） | 状態 | 版 | 取得 | 保存 | 本命 | 買い目 | 結果 |
|---|---|---|---|---|---|---|---|---|
| 1R | 14:25 | DISCOVERED |  |  |  |  |  |  |
| 2R | 15:00 | DISCOVERED |  |  |  |  |  |  |
| 3R | 15:30 | DISCOVERED |  |  |  |  |  |  |
| 4R | 16:05 | DISCOVERED |  |  |  |  |  |  |
| 5R | 16:35 | DISCOVERED |  |  |  |  |  |  |
| 6R | 17:10 | DISCOVERED |  |  |  |  |  |  |
| 7R | 17:40 | DISCOVERED |  |  |  |  |  |  |
| 8R | 18:10 | DISCOVERED |  |  |  |  |  |  |
| 9R | 18:45 | DISCOVERED |  |  |  |  |  |  |
| 10R | 19:20 | DISCOVERED |  |  |  |  |  |  |
| 11R | 19:55 | DISCOVERED |  |  |  |  |  |  |
| 12R | 20:30 | DISCOVERED |  |  |  |  |  |  |

## 佐賀

| R | 発走（変更） | 状態 | 版 | 取得 | 保存 | 本命 | 買い目 | 結果 |
|---|---|---|---|---|---|---|---|---|
| 1R | 14:35 | DISCOVERED |  |  |  |  |  |  |
| 2R | 15:10 | DISCOVERED |  |  |  |  |  |  |
| 3R | 15:40 | DISCOVERED |  |  |  |  |  |  |
| 4R | 16:15 | DISCOVERED |  |  |  |  |  |  |
| 5R | 16:45 | DISCOVERED |  |  |  |  |  |  |
| 6R | 17:15 | DISCOVERED |  |  |  |  |  |  |
| 7R | 17:50 | DISCOVERED |  |  |  |  |  |  |
| 8R | 18:20 | DISCOVERED |  |  |  |  |  |  |
| 9R | 18:55 | DISCOVERED |  |  |  |  |  |  |
| 10R | 19:30 | DISCOVERED |  |  |  |  |  |  |
| 11R | 20:05 | DISCOVERED |  |  |  |  |  |  |
| 12R | 20:40 | DISCOVERED |  |  |  |  |  |  |

