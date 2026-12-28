# 地方版 配送台帳 2026-12-27（19:48時点）

- 管理Race 33／発走予定時刻経過（既知中止を除く） 30
- 結果記録 28件（正式結果の受領フラグ 28件）。結果未確認 KNZ_05、KNZ_10。取得終了 KNZ_05。日付をまたぐ再照会予定 KNZ_10 2026-12-28 21:33:03 JST。時刻・状態の要照合 なし / なし。キューで中止判定済みの正式送信記録 なし。返還と本人受領は別途確認。
- PAPER：凍結 33・Push検証 33・送信 30（発走前 30）・読み戻し一致 30（本人の受領操作は不要＝Owner 11/20、失敗に数えない）
- 正式：試行 30・Signed FINAL 30（NO-BET 0）・発走前送信 30・読み戻し一致 30
- 発走予定時刻までのPAPER配送未確認　なし
- 発走予定時刻までの正式配送未確認（未試行を含む）　なし
- 取り止め（配送の失敗に数えない・成績から除外）：KNZ_01・KNZ_02・KNZ_03
- 取り止めになったレースへの正式送信（監査用の記録、失敗ではない）：なし
- 正式の停止工程：なし
- 10分前チェック：確認 30／重要変更 21／Revision 2署名 0
- 時刻の余裕（最小／中央値／最大）：10分前チェックの発走前 7.862／8.896／9.918分（30R）・PAPER送信の締切前 23.817／35.142／39.3分（30R）・正式送信の締切前 22.083／34.033／38.317分（30R）（定義：発走時刻は変更後の post_current、締切＝発走−cutoff_min）
- 停止工程：なし／配送再試行：なし

| Race | 発走 | 状態 | PAPER送信 | 発走前 | 正式 | 正式送信 | 発走前 | 停止工程 |
|---|---|---|---|---|---|---|---|---|
| KNZ_01 | 12:35 | ABANDONED |  | × | - | - | - | DELIVERY_SUBMITTED |
| KNZ_02 | 13:15 | ABANDONED |  | × | - | - | - | DELIVERY_SUBMITTED |
| KNZ_03 | 13:50 | ABANDONED |  | × | - | - | - | DELIVERY_SUBMITTED |
| KNZ_04 | 14:25 | POSTRESULT_DIAGNOSTIC | 13:43 | ○ | SIGNED_FINAL | 13:44 | ○ |  |
| KNZ_05 | 15:00 | RESULT_UNAVAILABLE | 14:27 | ○ | SIGNED_FINAL | 14:28 | ○ |  |
| KNZ_06 | 16:20 | POSTRESULT_DIAGNOSTIC | 15:49 | ○ | SIGNED_FINAL | 15:49 | ○ |  |
| KNZ_07 | 16:55 | POSTRESULT_DIAGNOSTIC | 16:13 | ○ | SIGNED_FINAL | 16:13 | ○ |  |
| KNZ_08 | 17:30 | POSTRESULT_DIAGNOSTIC | 16:49 | ○ | SIGNED_FINAL | 16:50 | ○ |  |
| KNZ_09 | 18:05 | POSTRESULT_DIAGNOSTIC | 17:24 | ○ | SIGNED_FINAL | 17:24 | ○ |  |
| KNZ_10 | 18:45 | PRESTART_PUSH_VERIFIED | 18:18 | ○ | SIGNED_FINAL | 18:19 | ○ |  |
| MIZ_01 | 10:30 | POSTRESULT_DIAGNOSTIC | 09:47 | ○ | SIGNED_FINAL | 09:49 | ○ |  |
| MIZ_02 | 11:10 | POSTRESULT_DIAGNOSTIC | 10:27 | ○ | SIGNED_FINAL | 10:29 | ○ |  |
| MIZ_03 | 11:45 | POSTRESULT_DIAGNOSTIC | 11:13 | ○ | SIGNED_FINAL | 11:15 | ○ |  |
| MIZ_04 | 12:20 | POSTRESULT_DIAGNOSTIC | 11:39 | ○ | SIGNED_FINAL | 11:40 | ○ |  |
| MIZ_05 | 13:00 | POSTRESULT_DIAGNOSTIC | 12:26 | ○ | SIGNED_FINAL | 12:27 | ○ |  |
| MIZ_06 | 13:35 | POSTRESULT_DIAGNOSTIC | 13:03 | ○ | SIGNED_FINAL | 13:04 | ○ |  |
| MIZ_07 | 14:10 | POSTRESULT_DIAGNOSTIC | 13:29 | ○ | SIGNED_FINAL | 13:29 | ○ |  |
| MIZ_08 | 14:45 | POSTRESULT_DIAGNOSTIC | 14:04 | ○ | SIGNED_FINAL | 14:04 | ○ |  |
| MIZ_09 | 15:20 | POSTRESULT_DIAGNOSTIC | 14:39 | ○ | SIGNED_FINAL | 14:40 | ○ |  |
| MIZ_10 | 15:55 | POSTRESULT_DIAGNOSTIC | 15:14 | ○ | SIGNED_FINAL | 15:14 | ○ |  |
| MIZ_11 | 16:30 | POSTRESULT_DIAGNOSTIC | 15:49 | ○ | SIGNED_FINAL | 15:50 | ○ |  |
| MIZ_12 | 17:05 | POSTRESULT_DIAGNOSTIC | 16:24 | ○ | SIGNED_FINAL | 16:24 | ○ |  |
| SAG_01 | 15:30 | POSTRESULT_DIAGNOSTIC | 15:01 | ○ | SIGNED_FINAL | 15:03 | ○ |  |
| SAG_02 | 16:10 | POSTRESULT_DIAGNOSTIC | 15:34 | ○ | SIGNED_FINAL | 15:35 | ○ |  |
| SAG_03 | 16:40 | POSTRESULT_DIAGNOSTIC | 16:04 | ○ | SIGNED_FINAL | 16:05 | ○ |  |
| SAG_04 | 17:10 | POSTRESULT_DIAGNOSTIC | 16:34 | ○ | SIGNED_FINAL | 16:35 | ○ |  |
| SAG_05 | 17:40 | POSTRESULT_DIAGNOSTIC | 16:59 | ○ | SIGNED_FINAL | 16:59 | ○ |  |
| SAG_06 | 18:15 | POSTRESULT_DIAGNOSTIC | 17:42 | ○ | SIGNED_FINAL | 17:44 | ○ |  |
| SAG_07 | 18:50 | POSTRESULT_DIAGNOSTIC | 18:18 | ○ | SIGNED_FINAL | 18:20 | ○ |  |
| SAG_08 | 19:20 | POSTRESULT_DIAGNOSTIC | 18:39 | ○ | SIGNED_FINAL | 18:39 | ○ |  |
| SAG_09 | 19:50 | POSTRESULT_DIAGNOSTIC | 19:14 | ○ | SIGNED_FINAL | 19:16 | ○ |  |
| SAG_10 | 20:20 | POSTRESULT_DIAGNOSTIC | 19:43 | ○ | SIGNED_FINAL | 19:45 | ○ |  |
| SAG_11 | 20:50 | POSTRESULT_DIAGNOSTIC | 20:15 | ○ | SIGNED_FINAL | 20:15 | ○ |  |

<sub>USER_REACHED counts only the Owner's own confirmation; GitHub post/read-back is not proof of reading.</sub>
