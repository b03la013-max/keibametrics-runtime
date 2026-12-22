# ケイバメトリクス地方版 オートパイロット 2026-12-23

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
| 初回起動 / Plan完成 / 初予想 / 全Race初版完成 | 22:50:18 / 22:55:09 / 22:56:21 / 未達 |
| 最早発走 | 10:40 |
| Provider要求 | 8回・待機457秒 |

## 公式29指数シャドー（候補算術 materialize_candidate・正式Consumerではない）

予想3Rのうち実行3R／28頭×29＝812セル（期待値 812）：CALCULATED 664・RULED-NEUTRAL 148・RULED-HOLD 0・NOT-APPLICABLE 0・UNRESOLVED 0。正式経路と同じセル検査：通過 812／。KRS実試行 0（外部Engine未呼出）。

## PAPERエンジン vs 公式29指数シャドー（同一出馬表）

比較3R：◎一致 2/3・順位相関（Spearman平均）0.76。シャドーは消費権限なし（Prediction/KRS/Ticket/Capital=false）。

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
| 1R | 12:05 | DISCOVERED |  |  |  |  |  |  |
| 2R | 12:40 | DISCOVERED |  |  |  |  |  |  |
| 3R | 13:15 | DISCOVERED |  |  |  |  |  |  |
| 4R | 13:55 | DISCOVERED |  |  |  |  |  |  |
| 5R | 14:35 | DISCOVERED |  |  |  |  |  |  |
| 6R | 15:10 | DISCOVERED |  |  |  |  |  |  |
| 7R | 15:45 | DISCOVERED |  |  |  |  |  |  |
| 8R | 16:20 | DISCOVERED |  |  |  |  |  |  |
| 9R | 16:55 | DISCOVERED |  |  |  |  |  |  |
| 10R | 17:35 | DISCOVERED |  |  |  |  |  |  |
| 11R | 18:10 | DISCOVERED |  |  |  |  |  |  |
| 12R | 18:45 | DISCOVERED |  |  |  |  |  |  |

## 名古屋

| R | 発走（変更） | 状態 | 版 | 取得 | 保存 | 本命 | 買い目 | 結果 |
|---|---|---|---|---|---|---|---|---|
| 1R | 14:40 | DISCOVERED |  |  |  |  |  |  |
| 2R | 15:15 | DISCOVERED |  |  |  |  |  |  |
| 3R | 15:50 | DISCOVERED |  |  |  |  |  |  |
| 4R | 16:25 | DISCOVERED |  |  |  |  |  |  |
| 5R | 17:00 | DISCOVERED |  |  |  |  |  |  |
| 6R | 17:30 | DISCOVERED |  |  |  |  |  |  |
| 7R | 18:00 | DISCOVERED |  |  |  |  |  |  |
| 8R | 18:30 | DISCOVERED |  |  |  |  |  |  |
| 9R | 19:00 | DISCOVERED |  |  |  |  |  |  |
| 10R | 19:35 | DISCOVERED |  |  |  |  |  |  |
| 11R | 20:15 | DISCOVERED |  |  |  |  |  |  |
| 12R | 20:50 | DISCOVERED |  |  |  |  |  |  |

## 園田

| R | 発走（変更） | 状態 | 版 | 取得 | 保存 | 本命 | 買い目 | 結果 |
|---|---|---|---|---|---|---|---|---|
| [1R](SON_01.md) | 10:40 | PREDICTION_COMPLETE | 朝版 | 22:55 | 22:56 | ◎9 グランロゼ | ワイド 9-6 / 9-7（2点）<br>三連複 5-6-9 / 6-8-9 / 2-6-9 / 4-6-9 / 6-7-9（5点）<br>計7点 |  |
| [2R](SON_02.md) | 11:10 | PREDICTION_COMPLETE | 朝版 | 22:57 | 22:57 | ◎6 ハッピーコールズ | ワイド 6-3 / 6-2（2点）<br>三連複 1-3-6 / 3-6-7 / 2-3-6 / 1-6-7 / 1-2-6（5点）<br>計7点 |  |
| [3R](SON_03.md) | 11:40 | PREDICTION_COMPLETE | 朝版 | 22:58 | 22:58 | ◎2 リアンソリッド | 馬単 2→3,5,10（3点）<br>三連単 2→3,5→3,5,10,9,8（8点）<br>三連複 2-3-5 / 2-3-10 / 2-3-8 / 2-5-10 / 2-5-8（5点）<br>計16点 |  |
| 4R | 12:10 | DISCOVERED |  |  |  |  |  |  |
| 5R | 12:45 | DISCOVERED |  |  |  |  |  |  |
| 6R | 13:20 | DISCOVERED |  |  |  |  |  |  |
| 7R | 14:00 | DISCOVERED |  |  |  |  |  |  |
| 8R | 14:30 | DISCOVERED |  |  |  |  |  |  |
| 9R | 15:00 | DISCOVERED |  |  |  |  |  |  |
| 10R | 15:35 | DISCOVERED |  |  |  |  |  |  |
| 11R | 16:10 | DISCOVERED |  |  |  |  |  |  |
| 12R | 16:45 | DISCOVERED |  |  |  |  |  |  |

