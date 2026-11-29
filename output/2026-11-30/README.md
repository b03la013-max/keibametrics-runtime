# ケイバメトリクス地方版 オートパイロット 2026-11-30

楽天競馬の公開出馬表（robots.txt許可範囲・61秒間隔）から v4.3 PAPER を自動計算し、公式29指数の算術をシャドー実行。未較正・購入なし・正式Productionではない。

## 全日Completion Gate

| 指標 | 実績 |
|---|---|
| 開催場Discovery | 3場（水沢・大井・金沢） |
| Race Discovery | 35R |
| 発走前予測完成 | 5/35（14%） |
| 発走前GitHub push検証（実バイト照合） | 0/35（0%） |
| 本人Delivery／到達／ACK | 未接続（GitHub保存は本人受領の証拠ではない） |
| 朝版または発走前版あり | 5/35（14%） |
| 未作成（MISSED_DEADLINE） | 0R |
| 失敗・保留 | 0R |
| 最初の失敗 | なし |
| 初回起動 / Plan完成 / 初予想 / 全Race初版完成 | 21:01:03 / 21:05:01 / 21:05:02 / 未達 |
| 最早発走 | 11:50 |
| Provider要求 | 7回・待機404秒 |

## 公式29指数シャドー（候補算術 materialize_candidate・正式Consumerではない）

予想5Rのうち実行5R／48頭×29＝1392セル（期待値 1392）：CALCULATED 1139・RULED-NEUTRAL 253・RULED-HOLD 0・NOT-APPLICABLE 0・UNRESOLVED 0。正式経路と同じセル検査：通過 1392／。KRS実試行 0（外部Engine未呼出）。

## PAPERエンジン vs 公式29指数シャドー（同一出馬表）

比較5R：◎一致 2/5・順位相関（Spearman平均）0.75。シャドーは消費権限なし（Prediction/KRS/Ticket/Capital=false）。

## 水沢

| R | 発走（変更） | 状態 | 版 | 取得 | 保存 | 本命 | 買い目 | 結果 |
|---|---|---|---|---|---|---|---|---|
| [1R](MIZ_01.md) | 11:50 | PREDICTION_COMPLETE | 朝版 | 21:02 | 21:05 | ◎10 アロウカリア | ワイド 10-4 / 10-3<br>三連複 4-9-10 / 4-5-10 / 3-4-10 / 5-9-10 / 3-9-10 |  |
| [2R](MIZ_02.md) | 12:25 | PREDICTION_COMPLETE | 朝版 | 21:06 | 21:06 | ◎6 ホカミテダメ | ワイド 6-9 / 6-1<br>三連複 3-6-9 / 6-9-10 / 6-8-9 / 4-6-9 / 1-6-9 |  |
| [3R](MIZ_03.md) | 13:00 | PREDICTION_COMPLETE | 朝版 | 21:07 | 21:07 | ◎3 ミノホタテ | ワイド 3-1 / 3-2<br>三連複 1-6-10 / 1-3-6 / 1-3-10 / 1-3-5 / 1-3-7 |  |
| 4R | 13:30 | DISCOVERED |  |  |  |  |  |  |
| 5R | 14:05 | DISCOVERED |  |  |  |  |  |  |
| 6R | 14:35 | DISCOVERED |  |  |  |  |  |  |
| 7R | 15:10 | DISCOVERED |  |  |  |  |  |  |
| 8R | 15:45 | DISCOVERED |  |  |  |  |  |  |
| 9R | 16:20 | DISCOVERED |  |  |  |  |  |  |
| 10R | 16:55 | DISCOVERED |  |  |  |  |  |  |
| 11R | 17:30 | DISCOVERED |  |  |  |  |  |  |
| 12R | 18:05 | DISCOVERED |  |  |  |  |  |  |

## 大井

| R | 発走（変更） | 状態 | 版 | 取得 | 保存 | 本命 | 買い目 | 結果 |
|---|---|---|---|---|---|---|---|---|
| 1R | 14:20 | DISCOVERED |  |  |  |  |  |  |
| 2R | 14:52 | DISCOVERED |  |  |  |  |  |  |
| 3R | 15:25 | DISCOVERED |  |  |  |  |  |  |
| 4R | 15:57 | DISCOVERED |  |  |  |  |  |  |
| 5R | 16:30 | DISCOVERED |  |  |  |  |  |  |
| 6R | 17:02 | DISCOVERED |  |  |  |  |  |  |
| 7R | 17:35 | DISCOVERED |  |  |  |  |  |  |
| 8R | 18:10 | DISCOVERED |  |  |  |  |  |  |
| 9R | 18:50 | DISCOVERED |  |  |  |  |  |  |
| 10R | 19:30 | DISCOVERED |  |  |  |  |  |  |
| 11R | 20:10 | DISCOVERED |  |  |  |  |  |  |
| 12R | 20:50 | DISCOVERED |  |  |  |  |  |  |

## 金沢

| R | 発走（変更） | 状態 | 版 | 取得 | 保存 | 本命 | 買い目 | 結果 |
|---|---|---|---|---|---|---|---|---|
| [1R](KNZ_01.md) | 12:40 | PREDICTION_COMPLETE | 朝版 | 21:05 | 21:06 | ◎10 ハンターワディー | ワイド 10-6 / 10-7<br>三連複 2-6-10 / 6-8-10 / 6-7-10 / 2-8-10 / 2-7-10 |  |
| [2R](KNZ_02.md) | 13:20 | PREDICTION_COMPLETE | 朝版 | 21:08 | 21:08 | ◎4 オニギリ | ワイド 4-3 / 4-5<br>三連複 1-3-4 / 3-4-8 / 3-4-5 / 1-4-8 / 1-4-5 |  |
| 3R | 13:55 | DISCOVERED |  |  |  |  |  |  |
| 4R | 14:30 | DISCOVERED |  |  |  |  |  |  |
| 5R | 15:05 | DISCOVERED |  |  |  |  |  |  |
| 6R | 15:40 | DISCOVERED |  |  |  |  |  |  |
| 7R | 16:15 | DISCOVERED |  |  |  |  |  |  |
| 8R | 16:50 | DISCOVERED |  |  |  |  |  |  |
| 9R | 17:25 | DISCOVERED |  |  |  |  |  |  |
| 10R | 18:00 | DISCOVERED |  |  |  |  |  |  |
| 11R | 18:35 | DISCOVERED |  |  |  |  |  |  |

