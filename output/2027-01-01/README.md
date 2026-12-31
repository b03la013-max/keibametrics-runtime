# ケイバメトリクス地方版 オートパイロット 2027-01-01

楽天競馬の公開出馬表（robots.txt許可範囲・61秒間隔）から v4.3 PAPER を自動計算し、公式29指数の算術をシャドー実行。未較正・購入なし・正式Productionではない。

## 全日Completion Gate

| 指標 | 実績 |
|---|---|
| 開催場Discovery | 3場（川崎・名古屋・高知） |
| Race Discovery | 36R |
| 発走前予測完成 | 3/36（8%） |
| 発走前GitHub push検証（実バイト照合） | 0/36（0%） |
| 本人の受領操作 | 不要（Owner 2026-11-20「配信は届いている。配信ごとの受領操作はしたくない」）。記録のみで失敗・改善項目に数えない |
| 朝版または発走前版あり | 3/36（8%） |
| 未作成（MISSED_DEADLINE） | 0R |
| 失敗・保留 | 0R |
| 最初の失敗 | なし |
| 初回起動 / Plan完成 / 初予想 / 全Race初版完成 | 21:01:35 / 21:05:42 / 21:06:44 / 未達 |
| 最早発走 | 11:00 |
| Provider要求 | 8回・待機423秒 |

## 公式29指数シャドー（候補算術 materialize_candidate・正式Consumerではない）

予想3Rのうち実行3R／36頭×29＝1044セル（期待値 1044）：CALCULATED 852・RULED-NEUTRAL 192・RULED-HOLD 0・NOT-APPLICABLE 0・UNRESOLVED 0。正式経路と同じセル検査：通過 1044／。KRS実試行 0（外部Engine未呼出）。

## PAPERエンジン vs 公式29指数シャドー（同一出馬表）

比較3R：◎一致 2/3・順位相関（Spearman平均）0.65。シャドーは消費権限なし（Prediction/KRS/Ticket/Capital=false）。

## 川崎

| R | 発走（変更） | 状態 | 版 | 取得 | 保存 | 本命 | 買い目 | 結果 |
|---|---|---|---|---|---|---|---|---|
| [1R](KAW_01.md) | 11:00 | PREDICTION_COMPLETE | 朝版 | 21:03 | 21:06 | ◎1 エストレヤドリーム | ワイド 1-9 / 1-10（2点）<br>三連複 1-3-9 / 1-2-9 / 1-9-11 / 1-7-9 / 1-9-10（5点）<br>計7点 |  |
| [2R](KAW_02.md) | 11:30 | PREDICTION_COMPLETE | 朝版 | 21:07 | 21:07 | ◎4 マイカグラ | ワイド 4-1 / 4-7（2点）<br>三連複 1-4-6 / 1-4-8 / 1-4-9 / 1-4-10 / 1-4-7（5点）<br>計7点 |  |
| [3R](KAW_03.md) | 12:00 | PREDICTION_COMPLETE | 朝版 | 21:08 | 21:08 | ◎2 キューティパエトン | ワイド 2-10 / 2-9（2点）<br>三連複 2-7-10 / 2-6-10 / 2-9-10 / 2-6-7 / 2-7-9（5点）<br>計7点 |  |
| 4R | 12:35 | DISCOVERED |  |  |  |  |  |  |
| 5R | 13:05 | DISCOVERED |  |  |  |  |  |  |
| 6R | 13:40 | DISCOVERED |  |  |  |  |  |  |
| 7R | 14:15 | DISCOVERED |  |  |  |  |  |  |
| 8R | 14:50 | DISCOVERED |  |  |  |  |  |  |
| 9R | 15:25 | DISCOVERED |  |  |  |  |  |  |
| 10R | 16:00 | DISCOVERED |  |  |  |  |  |  |
| 11R | 16:35 | DISCOVERED |  |  |  |  |  |  |
| 12R | 17:10 | DISCOVERED |  |  |  |  |  |  |

## 名古屋

| R | 発走（変更） | 状態 | 版 | 取得 | 保存 | 本命 | 買い目 | 結果 |
|---|---|---|---|---|---|---|---|---|
| 1R | 12:15 | DISCOVERED |  |  |  |  |  |  |
| 2R | 12:55 | DISCOVERED |  |  |  |  |  |  |
| 3R | 13:30 | DISCOVERED |  |  |  |  |  |  |
| 4R | 14:05 | DISCOVERED |  |  |  |  |  |  |
| 5R | 14:40 | DISCOVERED |  |  |  |  |  |  |
| 6R | 15:15 | DISCOVERED |  |  |  |  |  |  |
| 7R | 15:50 | DISCOVERED |  |  |  |  |  |  |
| 8R | 16:25 | DISCOVERED |  |  |  |  |  |  |
| 9R | 17:00 | DISCOVERED |  |  |  |  |  |  |
| 10R | 17:35 | DISCOVERED |  |  |  |  |  |  |
| 11R | 18:05 | DISCOVERED |  |  |  |  |  |  |
| 12R | 18:40 | DISCOVERED |  |  |  |  |  |  |

## 高知

| R | 発走（変更） | 状態 | 版 | 取得 | 保存 | 本命 | 買い目 | 結果 |
|---|---|---|---|---|---|---|---|---|
| 1R | 12:45 | DISCOVERED |  |  |  |  |  |  |
| 2R | 13:20 | DISCOVERED |  |  |  |  |  |  |
| 3R | 13:55 | DISCOVERED |  |  |  |  |  |  |
| 4R | 14:30 | DISCOVERED |  |  |  |  |  |  |
| 5R | 15:05 | DISCOVERED |  |  |  |  |  |  |
| 6R | 15:35 | DISCOVERED |  |  |  |  |  |  |
| 7R | 16:10 | DISCOVERED |  |  |  |  |  |  |
| 8R | 16:45 | DISCOVERED |  |  |  |  |  |  |
| 9R | 17:20 | DISCOVERED |  |  |  |  |  |  |
| 10R | 17:50 | DISCOVERED |  |  |  |  |  |  |
| 11R | 18:20 | DISCOVERED |  |  |  |  |  |  |
| 12R | 18:50 | DISCOVERED |  |  |  |  |  |  |

