# 地方版 配送台帳 2026-12-17（20:17時点）

- 管理Race 35／発走済み 34
- PAPER：凍結 35・Push検証 35・送信 31（発走前 31）・読み戻し一致 31（本人の受領操作は不要＝Owner 11/20、失敗に数えない）
- 正式：試行 31・Signed FINAL 31（NO-BET 0）・発走前送信 31・読み戻し一致 31
- 発走前PAPER配送なしで発走：['KAW_06', 'KSM_02', 'SON_02', 'SON_03']
- 発走前の正式配送なしで発走（未試行を含む）：['KAW_06', 'KSM_02', 'SON_02', 'SON_03']
- 取り止め（配送の失敗に数えない・成績から除外）：なし
- 取り止めになったレースへの正式送信（監査用の記録、失敗ではない）：なし
- 正式の停止工程：なし
- 10分前チェック：確認 27／重要変更 23／Revision 2署名 23
- 時刻の余裕（最小／中央値／最大）：10分前チェックの発走前 4.081／8.888／9.918分（27R）・PAPER送信の締切前 12.683／32.833／47.2分（31R）・正式送信の締切前 2.0／4.517／37.6分（31R）（定義：発走時刻は変更後の post_current、締切＝発走−cutoff_min）
- 停止工程：{'KAW_06': 'DELIVERY_SUBMITTED', 'KSM_02': 'DELIVERY_SUBMITTED', 'SON_02': 'DELIVERY_SUBMITTED', 'SON_03': 'DELIVERY_SUBMITTED'}／配送再試行：なし

| Race | 発走 | 状態 | PAPER送信 | 発走前 | 正式 | 正式送信 | 発走前 | 停止工程 |
|---|---|---|---|---|---|---|---|---|
| KAW_01 | 14:45 | POSTRESULT_DIAGNOSTIC | 14:14 | ○ | SIGNED_FINAL | 14:37 | ○ |  |
| KAW_02 | 15:15 | POSTRESULT_DIAGNOSTIC | 14:43 | ○ | SIGNED_FINAL | 15:07 | ○ |  |
| KAW_03 | 15:45 | POSTRESULT_DIAGNOSTIC | 15:09 | ○ | SIGNED_FINAL | 15:09 | ○ |  |
| KAW_04 | 16:25 | POSTRESULT_DIAGNOSTIC | 15:59 | ○ | SIGNED_FINAL | 16:18 | ○ |  |
| KAW_05 | 16:55 | POSTRESULT_DIAGNOSTIC | 16:19 | ○ | SIGNED_FINAL | 16:19 | ○ |  |
| KAW_06 | 17:25 | POSTRESULT_DIAGNOSTIC |  | × | - | - | - | DELIVERY_SUBMITTED |
| KAW_07 | 17:55 | POSTRESULT_DIAGNOSTIC | 17:29 | ○ | SIGNED_FINAL | 17:47 | ○ |  |
| KAW_08 | 18:25 | POSTRESULT_DIAGNOSTIC | 17:51 | ○ | SIGNED_FINAL | 18:16 | ○ |  |
| KAW_09 | 18:55 | POSTRESULT_DIAGNOSTIC | 18:19 | ○ | SIGNED_FINAL | 18:46 | ○ |  |
| KAW_10 | 19:30 | POSTRESULT_DIAGNOSTIC | 18:49 | ○ | SIGNED_FINAL | 19:22 | ○ |  |
| KAW_11 | 20:10 | PRESTART_PUSH_VERIFIED | 19:30 | ○ | SIGNED_FINAL | 20:02 | ○ |  |
| KAW_12 | 20:50 | PRESTART_PUSH_VERIFIED | 20:10 | ○ | SIGNED_FINAL | 20:12 | ○ |  |
| KSM_01 | 10:55 | POSTRESULT_DIAGNOSTIC | 10:12 | ○ | SIGNED_FINAL | 10:14 | ○ |  |
| KSM_02 | 11:25 | POSTRESULT_DIAGNOSTIC |  | × | - | - | - | DELIVERY_SUBMITTED |
| KSM_03 | 11:55 | POSTRESULT_DIAGNOSTIC | 11:39 | ○ | SIGNED_FINAL | 11:48 | ○ |  |
| KSM_04 | 12:33 | POSTRESULT_DIAGNOSTIC | 11:50 | ○ | SIGNED_FINAL | 12:25 | ○ |  |
| KSM_05 | 13:03 | POSTRESULT_DIAGNOSTIC | 12:12 | ○ | SIGNED_FINAL | 12:54 | ○ |  |
| KSM_06 | 13:37 | POSTRESULT_DIAGNOSTIC | 12:56 | ○ | SIGNED_FINAL | 12:56 | ○ |  |
| KSM_07 | 14:06 | POSTRESULT_DIAGNOSTIC | 13:31 | ○ | SIGNED_FINAL | 13:58 | ○ |  |
| KSM_08 | 14:35 | POSTRESULT_DIAGNOSTIC | 13:59 | ○ | SIGNED_FINAL | 14:27 | ○ |  |
| KSM_09 | 15:05 | POSTRESULT_DIAGNOSTIC | 14:28 | ○ | SIGNED_FINAL | 14:29 | ○ |  |
| KSM_10 | 15:40 | POSTRESULT_DIAGNOSTIC | 14:57 | ○ | SIGNED_FINAL | 15:32 | ○ |  |
| KSM_11 | 16:15 | POSTRESULT_DIAGNOSTIC | 15:34 | ○ | SIGNED_FINAL | 16:07 | ○ |  |
| SON_01 | 10:40 | POSTRESULT_DIAGNOSTIC | 09:57 | ○ | SIGNED_FINAL | 09:59 | ○ |  |
| SON_02 | 11:10 | POSTRESULT_DIAGNOSTIC |  | × | - | - | - | DELIVERY_SUBMITTED |
| SON_03 | 11:40 | POSTRESULT_DIAGNOSTIC |  | × | - | - | - | DELIVERY_SUBMITTED |
| SON_04 | 12:10 | POSTRESULT_DIAGNOSTIC | 11:39 | ○ | SIGNED_FINAL | 12:02 | ○ |  |
| SON_05 | 12:40 | POSTRESULT_DIAGNOSTIC | 12:04 | ○ | SIGNED_FINAL | 12:34 | ○ |  |
| SON_06 | 13:10 | POSTRESULT_DIAGNOSTIC | 12:36 | ○ | SIGNED_FINAL | 13:03 | ○ |  |
| SON_07 | 13:45 | POSTRESULT_DIAGNOSTIC | 13:07 | ○ | SIGNED_FINAL | 13:40 | ○ |  |
| SON_08 | 14:20 | POSTRESULT_DIAGNOSTIC | 13:45 | ○ | SIGNED_FINAL | 14:12 | ○ |  |
| SON_09 | 14:55 | POSTRESULT_DIAGNOSTIC | 14:14 | ○ | SIGNED_FINAL | 14:46 | ○ |  |
| SON_10 | 15:30 | POSTRESULT_DIAGNOSTIC | 14:52 | ○ | SIGNED_FINAL | 15:23 | ○ |  |
| SON_11 | 16:05 | POSTRESULT_DIAGNOSTIC | 15:34 | ○ | SIGNED_FINAL | 15:33 | ○ |  |
| SON_12 | 16:40 | POSTRESULT_DIAGNOSTIC | 15:59 | ○ | SIGNED_FINAL | 16:31 | ○ |  |

<sub>USER_REACHED counts only the Owner's own confirmation; GitHub post/read-back is not proof of reading.</sub>
