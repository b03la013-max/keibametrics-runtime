# 地方版 配送台帳 2026-12-28（20:20時点）

- 管理Race 22／発走予定時刻経過（既知中止を除く） 21
- 結果記録 20件（正式結果の受領フラグ 20件）。結果未確認 OHI_09。取得終了 なし。日付をまたぐ再照会予定 なし。時刻・状態の要照合 なし / なし。キューで中止判定済みの正式送信記録 なし。返還と本人受領は別途確認。
- PAPER：凍結 22・Push検証 22・送信 22（発走前 22）・読み戻し一致 22（本人の受領操作は不要＝Owner 11/20、失敗に数えない）
- 正式：試行 22・Signed FINAL 22（NO-BET 0）・発走前送信 22・読み戻し一致 22
- 発走予定時刻までのPAPER配送未確認　なし
- 発走予定時刻までの正式配送未確認（未試行を含む）　なし
- 取り止め（配送の失敗に数えない・成績から除外）：なし
- 取り止めになったレースへの正式送信（監査用の記録、失敗ではない）：なし
- 正式の停止工程：なし
- 10分前チェック：確認 21／重要変更 15／Revision 2署名 0
- 時刻の余裕（最小／中央値／最大）：10分前チェックの発走前 7.603／8.902／9.92分（21R）・PAPER送信の締切前 24.483／31.184／39.333分（22R）・正式送信の締切前 23.133／30.0／37.017分（22R）（定義：発走時刻は変更後の post_current、締切＝発走−cutoff_min）
- 停止工程：なし／配送再試行：なし

| Race | 発走 | 状態 | PAPER送信 | 発走前 | 正式 | 正式送信 | 発走前 | 停止工程 |
|---|---|---|---|---|---|---|---|---|
| KSM_01 | 10:30 | POSTRESULT_DIAGNOSTIC | 09:47 | ○ | SIGNED_FINAL | 09:49 | ○ |  |
| KSM_02 | 11:00 | POSTRESULT_DIAGNOSTIC | 10:25 | ○ | SIGNED_FINAL | 10:25 | ○ |  |
| KSM_03 | 11:30 | POSTRESULT_DIAGNOSTIC | 10:55 | ○ | SIGNED_FINAL | 10:56 | ○ |  |
| KSM_04 | 12:00 | POSTRESULT_DIAGNOSTIC | 11:24 | ○ | SIGNED_FINAL | 11:25 | ○ |  |
| KSM_05 | 12:30 | POSTRESULT_DIAGNOSTIC | 11:55 | ○ | SIGNED_FINAL | 11:56 | ○ |  |
| KSM_06 | 13:00 | POSTRESULT_DIAGNOSTIC | 12:25 | ○ | SIGNED_FINAL | 12:26 | ○ |  |
| KSM_07 | 13:35 | POSTRESULT_DIAGNOSTIC | 12:54 | ○ | SIGNED_FINAL | 12:55 | ○ |  |
| KSM_08 | 14:05 | POSTRESULT_DIAGNOSTIC | 13:31 | ○ | SIGNED_FINAL | 13:32 | ○ |  |
| KSM_09 | 14:35 | POSTRESULT_DIAGNOSTIC | 14:00 | ○ | SIGNED_FINAL | 14:01 | ○ |  |
| KSM_10 | 15:05 | POSTRESULT_DIAGNOSTIC | 14:37 | ○ | SIGNED_FINAL | 14:38 | ○ |  |
| KSM_11 | 15:40 | POSTRESULT_DIAGNOSTIC | 15:01 | ○ | SIGNED_FINAL | 15:02 | ○ |  |
| KSM_12 | 16:15 | POSTRESULT_DIAGNOSTIC | 15:40 | ○ | SIGNED_FINAL | 15:42 | ○ |  |
| OHI_01 | 15:25 | POSTRESULT_DIAGNOSTIC | 14:45 | ○ | SIGNED_FINAL | 14:46 | ○ |  |
| OHI_02 | 16:00 | POSTRESULT_DIAGNOSTIC | 15:27 | ○ | SIGNED_FINAL | 15:28 | ○ |  |
| OHI_03 | 16:35 | POSTRESULT_DIAGNOSTIC | 15:56 | ○ | SIGNED_FINAL | 15:57 | ○ |  |
| OHI_04 | 17:10 | POSTRESULT_DIAGNOSTIC | 16:41 | ○ | SIGNED_FINAL | 16:42 | ○ |  |
| OHI_05 | 17:45 | POSTRESULT_DIAGNOSTIC | 17:17 | ○ | SIGNED_FINAL | 17:18 | ○ |  |
| OHI_06 | 18:20 | POSTRESULT_DIAGNOSTIC | 17:51 | ○ | SIGNED_FINAL | 17:52 | ○ |  |
| OHI_07 | 18:55 | POSTRESULT_DIAGNOSTIC | 18:27 | ○ | SIGNED_FINAL | 18:28 | ○ |  |
| OHI_08 | 19:30 | POSTRESULT_DIAGNOSTIC | 19:01 | ○ | SIGNED_FINAL | 19:03 | ○ |  |
| OHI_09 | 20:10 | PRESTART_PUSH_VERIFIED | 19:36 | ○ | SIGNED_FINAL | 19:37 | ○ |  |
| OHI_10 | 20:50 | PRESTART_PUSH_VERIFIED | 20:16 | ○ | SIGNED_FINAL | 20:17 | ○ |  |

<sub>USER_REACHED counts only the Owner's own confirmation; GitHub post/read-back is not proof of reading.</sub>
