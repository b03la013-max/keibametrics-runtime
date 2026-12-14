# 地方版 配送台帳 2026-12-14（17:06時点）

- 管理Race 35／発走済み 22
- PAPER：凍結 35・Push検証 35・送信 16（発走前 16）・読み戻し一致 16（本人の受領操作は不要＝Owner 11/20、失敗に数えない）
- 正式：試行 24・Signed FINAL 24（NO-BET 0）・発走前送信 16・読み戻し一致 16
- 発走前PAPER配送なしで発走：['KAW_04', 'KAW_05', 'KNZ_04', 'KNZ_05', 'MIZ_11', 'MIZ_12']
- 発走前の正式配送なしで発走（未試行を含む）：['KAW_04', 'KAW_05', 'KNZ_04', 'KNZ_05', 'MIZ_11', 'MIZ_12']
- 取り止め（配送の失敗に数えない・成績から除外）：なし
- 取り止めになったレースへの正式送信（監査用の記録、失敗ではない）：なし
- 正式の停止工程：{'KAW_04': 'DELIVERY_SUBMITTED', 'KAW_05': 'DELIVERY_SUBMITTED', 'KAW_06': 'DELIVERY_SUBMITTED', 'KNZ_04': 'DELIVERY_SUBMITTED', 'KNZ_05': 'DELIVERY_SUBMITTED', 'KNZ_06': 'DELIVERY_SUBMITTED', 'MIZ_11': 'DELIVERY_SUBMITTED', 'MIZ_12': 'DELIVERY_SUBMITTED'}
- 10分前チェック：確認 21／重要変更 19／Revision 2署名 0
- 停止工程：{'KAW_04': 'DELIVERY_SUBMITTED', 'KAW_05': 'DELIVERY_SUBMITTED', 'KNZ_04': 'DELIVERY_SUBMITTED', 'KNZ_05': 'DELIVERY_SUBMITTED', 'MIZ_11': 'DELIVERY_SUBMITTED', 'MIZ_12': 'DELIVERY_SUBMITTED'}／配送再試行：['KAW_05', 'KAW_06', 'KNZ_04', 'KNZ_05', 'KNZ_06', 'MIZ_11', 'MIZ_12']

| Race | 発走 | 状態 | PAPER送信 | 発走前 | 正式 | 正式送信 | 発走前 | 停止工程 |
|---|---|---|---|---|---|---|---|---|
| KAW_01 | 15:00 | POSTRESULT_DIAGNOSTIC | 14:26 | ○ | SIGNED_FINAL | 14:29 | ○ |  |
| KAW_02 | 15:30 | POSTRESULT_DIAGNOSTIC | 14:54 | ○ | SIGNED_FINAL | 14:54 | ○ |  |
| KAW_03 | 16:00 | POSTRESULT_DIAGNOSTIC | 15:23 | ○ | SIGNED_FINAL | 15:22 | ○ |  |
| KAW_04 | 16:30 | POSTRESULT_DIAGNOSTIC |  | × | SIGNED_FINAL |  | × | DELIVERY_SUBMITTED |
| KAW_05 | 17:00 | PRESTART_PUSH_VERIFIED |  | × | SIGNED_FINAL |  | × | DELIVERY_SUBMITTED |
| KAW_06 | 17:30 | PRESTART_PUSH_VERIFIED |  | … | SIGNED_FINAL |  | … |  |
| KAW_07 | 18:00 | PRESTART_PUSH_VERIFIED |  | … | - | - | - |  |
| KAW_08 | 18:30 | PRESTART_PUSH_VERIFIED |  | … | - | - | - |  |
| KAW_09 | 19:05 | PRESTART_PUSH_VERIFIED |  | … | - | - | - |  |
| KAW_10 | 19:40 | PRESTART_PUSH_VERIFIED |  | … | - | - | - |  |
| KAW_11 | 20:15 | PRESTART_PUSH_VERIFIED |  | … | - | - | - |  |
| KAW_12 | 20:50 | PRESTART_PUSH_VERIFIED |  | … | - | - | - |  |
| KNZ_01 | 14:30 | POSTRESULT_DIAGNOSTIC | 13:56 | ○ | SIGNED_FINAL | 13:57 | ○ |  |
| KNZ_02 | 15:05 | POSTRESULT_DIAGNOSTIC | 14:26 | ○ | SIGNED_FINAL | 14:30 | ○ |  |
| KNZ_03 | 15:40 | POSTRESULT_DIAGNOSTIC | 15:10 | ○ | SIGNED_FINAL | 15:12 | ○ |  |
| KNZ_04 | 16:15 | POSTRESULT_DIAGNOSTIC |  | × | SIGNED_FINAL |  | × | DELIVERY_SUBMITTED |
| KNZ_05 | 16:55 | PRESTART_PUSH_VERIFIED |  | × | SIGNED_FINAL |  | × | DELIVERY_SUBMITTED |
| KNZ_06 | 17:35 | PRESTART_PUSH_VERIFIED |  | … | SIGNED_FINAL |  | … |  |
| KNZ_07 | 18:10 | PRESTART_PUSH_VERIFIED |  | … | - | - | - |  |
| KNZ_08 | 18:50 | PRESTART_PUSH_VERIFIED |  | … | - | - | - |  |
| KNZ_09 | 19:30 | PRESTART_PUSH_VERIFIED |  | … | - | - | - |  |
| KNZ_10 | 20:05 | PRESTART_PUSH_VERIFIED |  | … | - | - | - |  |
| KNZ_11 | 20:40 | PRESTART_PUSH_VERIFIED |  | … | - | - | - |  |
| MIZ_01 | 10:30 | POSTRESULT_DIAGNOSTIC | 09:47 | ○ | SIGNED_FINAL | 09:48 | ○ |  |
| MIZ_02 | 11:05 | POSTRESULT_DIAGNOSTIC | 10:24 | ○ | SIGNED_FINAL | 10:24 | ○ |  |
| MIZ_03 | 11:40 | POSTRESULT_DIAGNOSTIC | 10:59 | ○ | SIGNED_FINAL | 10:59 | ○ |  |
| MIZ_04 | 12:15 | POSTRESULT_DIAGNOSTIC | 11:35 | ○ | SIGNED_FINAL | 11:35 | ○ |  |
| MIZ_05 | 12:50 | POSTRESULT_DIAGNOSTIC | 12:09 | ○ | SIGNED_FINAL | 12:10 | ○ |  |
| MIZ_06 | 13:25 | POSTRESULT_DIAGNOSTIC | 12:45 | ○ | SIGNED_FINAL | 12:45 | ○ |  |
| MIZ_07 | 14:00 | POSTRESULT_DIAGNOSTIC | 13:22 | ○ | SIGNED_FINAL | 13:24 | ○ |  |
| MIZ_08 | 14:35 | POSTRESULT_DIAGNOSTIC | 13:56 | ○ | SIGNED_FINAL | 13:58 | ○ |  |
| MIZ_09 | 15:10 | POSTRESULT_DIAGNOSTIC | 14:38 | ○ | SIGNED_FINAL | 14:39 | ○ |  |
| MIZ_10 | 15:45 | POSTRESULT_DIAGNOSTIC | 15:16 | ○ | SIGNED_FINAL | 15:19 | ○ |  |
| MIZ_11 | 16:20 | POSTRESULT_DIAGNOSTIC |  | × | SIGNED_FINAL |  | × | DELIVERY_SUBMITTED |
| MIZ_12 | 16:50 | PRESTART_PUSH_VERIFIED |  | × | SIGNED_FINAL |  | × | DELIVERY_SUBMITTED |

<sub>USER_REACHED counts only the Owner's own confirmation; GitHub post/read-back is not proof of reading.</sub>
