# ケイバメトリクス地方版 オートパイロット 2026-12-21

楽天競馬の公開出馬表（robots.txt許可範囲・61秒間隔）から v4.3 PAPER を自動計算し、公式29指数の算術をシャドー実行。未較正・購入なし・正式Productionではない。

## 全日Completion Gate

| 指標 | 実績 |
|---|---|
| 開催場Discovery | 4場（水沢・浦和・名古屋・佐賀） |
| Race Discovery | 48R |
| 発走前予測完成 | 3/48（6%） |
| 発走前GitHub push検証（実バイト照合） | 0/48（0%） |
| 本人の受領操作 | 不要（Owner 2026-11-20「配信は届いている。配信ごとの受領操作はしたくない」）。記録のみで失敗・改善項目に数えない |
| 朝版または発走前版あり | 3/48（6%） |
| 未作成（MISSED_DEADLINE） | 0R |
| 失敗・保留 | 0R |
| 最初の失敗 | なし |
| 初回起動 / Plan完成 / 初予想 / 全Race初版完成 | 21:01:50 / 21:06:39 / 21:07:42 / 未達 |
| 最早発走 | 10:30 |
| Provider要求 | 8回・待機465秒 |

## 公式29指数シャドー（候補算術 materialize_candidate・正式Consumerではない）

予想3Rのうち実行3R／32頭×29＝928セル（期待値 928）：CALCULATED 757・RULED-NEUTRAL 171・RULED-HOLD 0・NOT-APPLICABLE 0・UNRESOLVED 0。正式経路と同じセル検査：通過 928／。KRS実試行 0（外部Engine未呼出）。

## PAPERエンジン vs 公式29指数シャドー（同一出馬表）

比較3R：◎一致 1/3・順位相関（Spearman平均）0.22。シャドーは消費権限なし（Prediction/KRS/Ticket/Capital=false）。

## 水沢

| R | 発走（変更） | 状態 | 版 | 取得 | 保存 | 本命 | 買い目 | 結果 |
|---|---|---|---|---|---|---|---|---|
| [1R](MIZ_01.md) | 10:30 | PREDICTION_COMPLETE | 朝版 | 21:03 | 21:07 | ◎6 シンギュラーレディ | ワイド 6-9 / 6-1（2点）<br>三連複 6-9-10 / 6-8-9 / 1-6-9 / 6-8-10 / 1-6-10（5点）<br>計7点 |  |
| [2R](MIZ_02.md) | 11:05 | PREDICTION_COMPLETE | 朝版 | 21:08 | 21:08 | ◎6 カンフーダンス | ワイド 6-7 / 6-1（2点）<br>三連複 5-6-7 / 4-6-7 / 1-6-7 / 4-5-6 / 1-5-6（5点）<br>計7点 |  |
| [3R](MIZ_03.md) | 11:35 | PREDICTION_COMPLETE | 朝版 | 21:09 | 21:09 | ◎12 キャンプファイヤー | ワイド 12-4 / 12-6（2点）<br>三連複 2-4-12 / 4-10-12 / 4-6-12 / 2-10-12 / 2-6-12（5点）<br>計7点 |  |
| 4R | 12:10 | DISCOVERED |  |  |  |  |  |  |
| 5R | 12:45 | DISCOVERED |  |  |  |  |  |  |
| 6R | 13:25 | DISCOVERED |  |  |  |  |  |  |
| 7R | 14:00 | DISCOVERED |  |  |  |  |  |  |
| 8R | 14:35 | DISCOVERED |  |  |  |  |  |  |
| 9R | 15:10 | DISCOVERED |  |  |  |  |  |  |
| 10R | 15:45 | DISCOVERED |  |  |  |  |  |  |
| 11R | 16:20 | DISCOVERED |  |  |  |  |  |  |
| 12R | 16:55 | DISCOVERED |  |  |  |  |  |  |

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

## 名古屋

| R | 発走（変更） | 状態 | 版 | 取得 | 保存 | 本命 | 買い目 | 結果 |
|---|---|---|---|---|---|---|---|---|
| 1R | 14:30 | DISCOVERED |  |  |  |  |  |  |
| 2R | 15:00 | DISCOVERED |  |  |  |  |  |  |
| 3R | 15:35 | DISCOVERED |  |  |  |  |  |  |
| 4R | 16:10 | DISCOVERED |  |  |  |  |  |  |
| 5R | 16:45 | DISCOVERED |  |  |  |  |  |  |
| 6R | 17:20 | DISCOVERED |  |  |  |  |  |  |
| 7R | 17:55 | DISCOVERED |  |  |  |  |  |  |
| 8R | 18:30 | DISCOVERED |  |  |  |  |  |  |
| 9R | 19:00 | DISCOVERED |  |  |  |  |  |  |
| 10R | 19:30 | DISCOVERED |  |  |  |  |  |  |
| 11R | 20:05 | DISCOVERED |  |  |  |  |  |  |
| 12R | 20:40 | DISCOVERED |  |  |  |  |  |  |

## 佐賀

| R | 発走（変更） | 状態 | 版 | 取得 | 保存 | 本命 | 買い目 | 結果 |
|---|---|---|---|---|---|---|---|---|
| 1R | 14:45 | DISCOVERED |  |  |  |  |  |  |
| 2R | 15:15 | DISCOVERED |  |  |  |  |  |  |
| 3R | 15:50 | DISCOVERED |  |  |  |  |  |  |
| 4R | 16:25 | DISCOVERED |  |  |  |  |  |  |
| 5R | 17:00 | DISCOVERED |  |  |  |  |  |  |
| 6R | 17:35 | DISCOVERED |  |  |  |  |  |  |
| 7R | 18:10 | DISCOVERED |  |  |  |  |  |  |
| 8R | 18:45 | DISCOVERED |  |  |  |  |  |  |
| 9R | 19:15 | DISCOVERED |  |  |  |  |  |  |
| 10R | 19:45 | DISCOVERED |  |  |  |  |  |  |
| 11R | 20:20 | DISCOVERED |  |  |  |  |  |  |
| 12R | 20:50 | DISCOVERED |  |  |  |  |  |  |

