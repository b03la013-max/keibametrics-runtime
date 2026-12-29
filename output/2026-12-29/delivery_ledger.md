# 地方版 配送台帳 2026-12-29（18:03時点）

- 管理Race 59／発走予定時刻経過（既知中止を除く） 53
- 結果記録 47件（正式結果の受領フラグ 47件）。結果未確認 KOC_05、KOC_06、MIZ_11、MIZ_12、OHI_11、OHI_12。取得終了 なし。日付をまたぐ再照会予定 なし。時刻・状態の要照合 なし / なし。キューで中止判定済みの正式送信記録 なし。返還と本人受領は別途確認。
- PAPER：凍結 59・Push検証 58・送信 51（発走前 51）・読み戻し一致 51（本人の受領操作は不要＝Owner 11/20、失敗に数えない）
- 正式：試行 52・Signed FINAL 52（NO-BET 0）・発走前送信 52・読み戻し一致 52
- 発走予定時刻までのPAPER配送未確認　['KOC_06', 'OHI_12']
- 発走予定時刻までの正式配送未確認（未試行を含む）　['OHI_12']
- 取り止め（配送の失敗に数えない・成績から除外）：なし
- 取り止めになったレースへの正式送信（監査用の記録、失敗ではない）：なし
- 正式の停止工程：なし
- 10分前チェック：確認 50／重要変更 42／Revision 2署名 0
- 時刻の余裕（最小／中央値／最大）：10分前チェックの発走前 5.682／8.888／9.921分（50R）・PAPER送信の締切前 20.367／31.733／41.333分（51R）・正式送信の締切前 12.5／29.75／41.033分（52R）（定義：発走時刻は変更後の post_current、締切＝発走−cutoff_min）
- 停止工程：{'KOC_06': 'DELIVERY_SUBMITTED', 'OHI_12': 'DELIVERY_SUBMITTED'}／配送再試行：なし

| Race | 発走 | 状態 | PAPER送信 | 発走前 | 正式 | 正式送信 | 発走前 | 停止工程 |
|---|---|---|---|---|---|---|---|---|
| KOC_01 | 15:00 | POSTRESULT_DIAGNOSTIC | 14:26 | ○ | SIGNED_FINAL | 14:36 | ○ |  |
| KOC_02 | 15:30 | POSTRESULT_DIAGNOSTIC | 14:55 | ○ | SIGNED_FINAL | 14:59 | ○ |  |
| KOC_03 | 16:00 | POSTRESULT_DIAGNOSTIC | 15:31 | ○ | SIGNED_FINAL | 15:35 | ○ |  |
| KOC_04 | 16:30 | POSTRESULT_DIAGNOSTIC | 16:00 | ○ | SIGNED_FINAL | 16:02 | ○ |  |
| KOC_05 | 17:00 | PRESTART_PUSH_VERIFIED | 16:30 | ○ | SIGNED_FINAL | 16:33 | ○ |  |
| KOC_06 | 17:35 | PRESTART_PUSH_VERIFIED |  | × | SIGNED_FINAL | 16:56 | ○ | DELIVERY_SUBMITTED |
| KOC_07 | 18:10 | PREDICTION_COMPLETE |  | … | - | - | - |  |
| KOC_08 | 18:40 | PRESTART_PUSH_VERIFIED |  | … | - | - | - |  |
| KOC_09 | 19:15 | PRESTART_PUSH_VERIFIED |  | … | - | - | - |  |
| KOC_10 | 19:45 | PRESTART_PUSH_VERIFIED |  | … | - | - | - |  |
| KOC_11 | 20:20 | PRESTART_PUSH_VERIFIED |  | … | - | - | - |  |
| KOC_12 | 20:50 | PRESTART_PUSH_VERIFIED |  | … | - | - | - |  |
| KSM_01 | 10:45 | POSTRESULT_DIAGNOSTIC | 10:00 | ○ | SIGNED_FINAL | 10:00 | ○ |  |
| KSM_02 | 11:20 | POSTRESULT_DIAGNOSTIC | 10:38 | ○ | SIGNED_FINAL | 10:38 | ○ |  |
| KSM_03 | 11:50 | POSTRESULT_DIAGNOSTIC | 11:15 | ○ | SIGNED_FINAL | 11:18 | ○ |  |
| KSM_04 | 12:25 | POSTRESULT_DIAGNOSTIC | 11:54 | ○ | SIGNED_FINAL | 11:54 | ○ |  |
| KSM_05 | 12:55 | POSTRESULT_DIAGNOSTIC | 12:20 | ○ | SIGNED_FINAL | 12:23 | ○ |  |
| KSM_06 | 13:25 | POSTRESULT_DIAGNOSTIC | 12:50 | ○ | SIGNED_FINAL | 12:51 | ○ |  |
| KSM_07 | 13:55 | POSTRESULT_DIAGNOSTIC | 13:20 | ○ | SIGNED_FINAL | 13:21 | ○ |  |
| KSM_08 | 14:30 | POSTRESULT_DIAGNOSTIC | 13:50 | ○ | SIGNED_FINAL | 13:53 | ○ |  |
| KSM_09 | 15:05 | POSTRESULT_DIAGNOSTIC | 14:33 | ○ | SIGNED_FINAL | 14:37 | ○ |  |
| KSM_10 | 15:35 | POSTRESULT_DIAGNOSTIC | 14:55 | ○ | SIGNED_FINAL | 15:00 | ○ |  |
| KSM_11 | 16:10 | POSTRESULT_DIAGNOSTIC | 15:31 | ○ | SIGNED_FINAL | 15:37 | ○ |  |
| MIZ_01 | 10:35 | POSTRESULT_DIAGNOSTIC | 09:50 | ○ | SIGNED_FINAL | 09:52 | ○ |  |
| MIZ_02 | 11:15 | POSTRESULT_DIAGNOSTIC | 10:33 | ○ | SIGNED_FINAL | 10:33 | ○ |  |
| MIZ_03 | 11:50 | POSTRESULT_DIAGNOSTIC | 11:15 | ○ | SIGNED_FINAL | 11:19 | ○ |  |
| MIZ_04 | 12:30 | POSTRESULT_DIAGNOSTIC | 11:54 | ○ | SIGNED_FINAL | 11:55 | ○ |  |
| MIZ_05 | 13:05 | POSTRESULT_DIAGNOSTIC | 12:29 | ○ | SIGNED_FINAL | 12:33 | ○ |  |
| MIZ_06 | 13:35 | POSTRESULT_DIAGNOSTIC | 12:59 | ○ | SIGNED_FINAL | 12:59 | ○ |  |
| MIZ_07 | 14:10 | POSTRESULT_DIAGNOSTIC | 13:31 | ○ | SIGNED_FINAL | 13:34 | ○ |  |
| MIZ_08 | 14:50 | POSTRESULT_DIAGNOSTIC | 14:26 | ○ | SIGNED_FINAL | 14:28 | ○ |  |
| MIZ_09 | 15:25 | POSTRESULT_DIAGNOSTIC | 14:55 | ○ | SIGNED_FINAL | 14:58 | ○ |  |
| MIZ_10 | 16:05 | POSTRESULT_DIAGNOSTIC | 15:31 | ○ | SIGNED_FINAL | 15:36 | ○ |  |
| MIZ_11 | 16:40 | PRESTART_PUSH_VERIFIED | 15:59 | ○ | SIGNED_FINAL | 16:05 | ○ |  |
| MIZ_12 | 17:10 | PRESTART_PUSH_VERIFIED | 16:30 | ○ | SIGNED_FINAL | 16:35 | ○ |  |
| OHI_01 | 10:50 | POSTRESULT_DIAGNOSTIC | 10:07 | ○ | SIGNED_FINAL | 10:08 | ○ |  |
| OHI_02 | 11:25 | POSTRESULT_DIAGNOSTIC | 10:44 | ○ | SIGNED_FINAL | 10:45 | ○ |  |
| OHI_03 | 12:00 | POSTRESULT_DIAGNOSTIC | 11:34 | ○ | SIGNED_FINAL | 11:34 | ○ |  |
| OHI_04 | 12:35 | POSTRESULT_DIAGNOSTIC | 11:54 | ○ | SIGNED_FINAL | 11:56 | ○ |  |
| OHI_05 | 13:10 | POSTRESULT_DIAGNOSTIC | 12:29 | ○ | SIGNED_FINAL | 12:34 | ○ |  |
| OHI_06 | 13:45 | POSTRESULT_DIAGNOSTIC | 13:20 | ○ | SIGNED_FINAL | 13:20 | ○ |  |
| OHI_07 | 14:20 | POSTRESULT_DIAGNOSTIC | 13:50 | ○ | SIGNED_FINAL | 13:51 | ○ |  |
| OHI_08 | 14:55 | POSTRESULT_DIAGNOSTIC | 14:26 | ○ | SIGNED_FINAL | 14:35 | ○ |  |
| OHI_09 | 15:40 | POSTRESULT_DIAGNOSTIC | 15:16 | ○ | SIGNED_FINAL | 15:19 | ○ |  |
| OHI_10 | 16:25 | POSTRESULT_DIAGNOSTIC | 15:47 | ○ | SIGNED_FINAL | 15:50 | ○ |  |
| OHI_11 | 17:05 | PRESTART_PUSH_VERIFIED | 16:30 | ○ | SIGNED_FINAL | 16:34 | ○ |  |
| OHI_12 | 17:45 | PRESTART_PUSH_VERIFIED |  | × | - | - | - | DELIVERY_SUBMITTED |
| SON_01 | 10:40 | POSTRESULT_DIAGNOSTIC | 09:56 | ○ | SIGNED_FINAL | 09:57 | ○ |  |
| SON_02 | 11:10 | POSTRESULT_DIAGNOSTIC | 10:28 | ○ | SIGNED_FINAL | 10:29 | ○ |  |
| SON_03 | 11:40 | POSTRESULT_DIAGNOSTIC | 11:04 | ○ | SIGNED_FINAL | 11:04 | ○ |  |
| SON_04 | 12:10 | POSTRESULT_DIAGNOSTIC | 11:34 | ○ | SIGNED_FINAL | 11:35 | ○ |  |
| SON_05 | 12:40 | POSTRESULT_DIAGNOSTIC | 12:04 | ○ | SIGNED_FINAL | 12:04 | ○ |  |
| SON_06 | 13:10 | POSTRESULT_DIAGNOSTIC | 12:35 | ○ | SIGNED_FINAL | 12:35 | ○ |  |
| SON_07 | 13:40 | POSTRESULT_DIAGNOSTIC | 12:59 | ○ | SIGNED_FINAL | 13:00 | ○ |  |
| SON_08 | 14:20 | POSTRESULT_DIAGNOSTIC | 13:50 | ○ | SIGNED_FINAL | 13:51 | ○ |  |
| SON_09 | 14:50 | POSTRESULT_DIAGNOSTIC | 14:26 | ○ | SIGNED_FINAL | 14:34 | ○ |  |
| SON_10 | 15:20 | POSTRESULT_DIAGNOSTIC | 14:55 | ○ | SIGNED_FINAL | 14:57 | ○ |  |
| SON_11 | 15:55 | POSTRESULT_DIAGNOSTIC | 15:31 | ○ | SIGNED_FINAL | 15:34 | ○ |  |
| SON_12 | 16:35 | POSTRESULT_DIAGNOSTIC | 16:00 | ○ | SIGNED_FINAL | 16:04 | ○ |  |

<sub>USER_REACHED counts only the Owner's own confirmation; GitHub post/read-back is not proof of reading.</sub>
