# 地方版 配送台帳 2026-12-17（13:07時点）

- 管理Race 35／発走済み 10
- PAPER：凍結 35・Push検証 35・送信 10（発走前 10）・読み戻し一致 10（本人の受領操作は不要＝Owner 11/20、失敗に数えない）
- 正式：試行 10・Signed FINAL 10（NO-BET 0）・発走前送信 10・読み戻し一致 10
- 発走前PAPER配送なしで発走：['KSM_02', 'SON_02', 'SON_03']
- 発走前の正式配送なしで発走（未試行を含む）：['KSM_02', 'SON_02', 'SON_03']
- 取り止め（配送の失敗に数えない・成績から除外）：なし
- 取り止めになったレースへの正式送信（監査用の記録、失敗ではない）：なし
- 正式の停止工程：なし
- 10分前チェック：確認 6／重要変更 6／Revision 2署名 6
- 時刻の余裕（最小／中央値／最大）：10分前チェックの発走前 6.559／8.31／9.909分（6R）・PAPER送信の締切前 12.683／36.416／47.2分（10R）・正式送信の締切前 2.183／5.033／37.6分（10R）（定義：発走時刻は変更後の post_current、締切＝発走−cutoff_min）
- 停止工程：{'KSM_02': 'DELIVERY_SUBMITTED', 'SON_02': 'DELIVERY_SUBMITTED', 'SON_03': 'DELIVERY_SUBMITTED'}／配送再試行：なし

| Race | 発走 | 状態 | PAPER送信 | 発走前 | 正式 | 正式送信 | 発走前 | 停止工程 |
|---|---|---|---|---|---|---|---|---|
| KAW_01 | 14:45 | PRESTART_PUSH_VERIFIED |  | … | - | - | - |  |
| KAW_02 | 15:15 | PRESTART_PUSH_VERIFIED |  | … | - | - | - |  |
| KAW_03 | 15:45 | PRESTART_PUSH_VERIFIED |  | … | - | - | - |  |
| KAW_04 | 16:25 | PRESTART_PUSH_VERIFIED |  | … | - | - | - |  |
| KAW_05 | 16:55 | PRESTART_PUSH_VERIFIED |  | … | - | - | - |  |
| KAW_06 | 17:25 | PRESTART_PUSH_VERIFIED |  | … | - | - | - |  |
| KAW_07 | 17:55 | PRESTART_PUSH_VERIFIED |  | … | - | - | - |  |
| KAW_08 | 18:25 | PRESTART_PUSH_VERIFIED |  | … | - | - | - |  |
| KAW_09 | 18:55 | PRESTART_PUSH_VERIFIED |  | … | - | - | - |  |
| KAW_10 | 19:30 | PRESTART_PUSH_VERIFIED |  | … | - | - | - |  |
| KAW_11 | 20:10 | PRESTART_PUSH_VERIFIED |  | … | - | - | - |  |
| KAW_12 | 20:50 | PRESTART_PUSH_VERIFIED |  | … | - | - | - |  |
| KSM_01 | 10:55 | POSTRESULT_DIAGNOSTIC | 10:12 | ○ | SIGNED_FINAL | 10:14 | ○ |  |
| KSM_02 | 11:25 | POSTRESULT_DIAGNOSTIC |  | × | - | - | - | DELIVERY_SUBMITTED |
| KSM_03 | 11:55 | POSTRESULT_DIAGNOSTIC | 11:39 | ○ | SIGNED_FINAL | 11:48 | ○ |  |
| KSM_04 | 12:33 | POSTRESULT_DIAGNOSTIC | 11:50 | ○ | SIGNED_FINAL | 12:25 | ○ |  |
| KSM_05 | 13:03 | PRESTART_PUSH_VERIFIED | 12:12 | ○ | SIGNED_FINAL | 12:54 | ○ |  |
| KSM_06 | 13:37 | PRESTART_PUSH_VERIFIED | 12:56 | ○ | SIGNED_FINAL | 12:56 | ○ |  |
| KSM_07 | 14:05 | PRESTART_PUSH_VERIFIED |  | … | - | - | - |  |
| KSM_08 | 14:35 | PRESTART_PUSH_VERIFIED |  | … | - | - | - |  |
| KSM_09 | 15:05 | PRESTART_PUSH_VERIFIED |  | … | - | - | - |  |
| KSM_10 | 15:40 | PRESTART_PUSH_VERIFIED |  | … | - | - | - |  |
| KSM_11 | 16:15 | PRESTART_PUSH_VERIFIED |  | … | - | - | - |  |
| SON_01 | 10:40 | POSTRESULT_DIAGNOSTIC | 09:57 | ○ | SIGNED_FINAL | 09:59 | ○ |  |
| SON_02 | 11:10 | POSTRESULT_DIAGNOSTIC |  | × | - | - | - | DELIVERY_SUBMITTED |
| SON_03 | 11:40 | POSTRESULT_DIAGNOSTIC |  | × | - | - | - | DELIVERY_SUBMITTED |
| SON_04 | 12:10 | POSTRESULT_DIAGNOSTIC | 11:39 | ○ | SIGNED_FINAL | 12:02 | ○ |  |
| SON_05 | 12:40 | POSTRESULT_DIAGNOSTIC | 12:04 | ○ | SIGNED_FINAL | 12:34 | ○ |  |
| SON_06 | 13:10 | PRESTART_PUSH_VERIFIED | 12:36 | ○ | SIGNED_FINAL | 13:03 | ○ |  |
| SON_07 | 13:45 | PRESTART_PUSH_VERIFIED | 13:07 | ○ | SIGNED_FINAL | 13:07 | ○ |  |
| SON_08 | 14:20 | PRESTART_PUSH_VERIFIED |  | … | - | - | - |  |
| SON_09 | 14:55 | PRESTART_PUSH_VERIFIED |  | … | - | - | - |  |
| SON_10 | 15:30 | PRESTART_PUSH_VERIFIED |  | … | - | - | - |  |
| SON_11 | 16:05 | PRESTART_PUSH_VERIFIED |  | … | - | - | - |  |
| SON_12 | 16:40 | PRESTART_PUSH_VERIFIED |  | … | - | - | - |  |

<sub>USER_REACHED counts only the Owner's own confirmation; GitHub post/read-back is not proof of reading.</sub>
