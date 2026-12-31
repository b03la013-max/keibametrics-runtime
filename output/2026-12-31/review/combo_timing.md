# 2026-12-31 組合せオッズ（証拠）の時刻差（B10 n461、証拠のみ）

- T-10 見直しの済んだレース 59、状態 {'NOT_STARTED': 15, 'COMPLETE': 17, 'MISSING': 12, 'PARTIAL': 15}、停止理由 {'TICK_BUDGET': 28, 'POST_WINDOW': 9, 'CHECK10_SOON': 5}
- 締切（発走3分前）より後の受信 23件、T-10 完了→最初の要求 中央値 202.2秒、最後の受信→発走 中央値 111.5秒、最後の受信→締切 最小 -146.0秒
- 秒の負の値は締切・発走より後。券面・締切・署名・配信には使わない。NO_RECORD は記録なし、NOT_STARTED は予算切れで始まらなかった仕事（n516）。

| レース | 発走 | T-10完了 | 状態 | 停止 | 試行 | T-10→要求(秒) | 最後の受信→締切(秒) | 最後の受信→発走(秒) |
|---|---|---|---|---|---:|---:|---:|---:|
| KOC_01 | 13:45 | 13:37:15 | NOT_STARTED | TICK_BUDGET | 1 | - | - | - |
| KOC_02 | 14:15 | 14:06:06 | COMPLETE |  | 2 | 330.6 | -146.0 | 34.0 |
| KOC_03 | 14:45 | 14:36:23 | MISSING | TICK_BUDGET | 1 | - | - | - |
| KOC_04 | 15:15 | 15:06:27 | PARTIAL | POST_WINDOW | 2 | 351.4 | -134.6 | 45.4 |
| KOC_05 | 15:50 | 15:43:30 | NOT_STARTED | TICK_BUDGET | 2 | - | - | - |
| KOC_06 | 16:20 | 16:12:53 | PARTIAL | CHECK10_SOON | 2 | 284.0 | -90.5 | 89.5 |
| KOC_07 | 16:55 | 16:47:17 | PARTIAL | POST_WINDOW | 2 | 324.4 | -102.8 | 77.2 |
| KOC_08 | 17:30 | 17:22:16 | NOT_STARTED | TICK_BUDGET | 1 | - | - | - |
| KOC_09 | 18:10 | 18:00:05 | PARTIAL | TICK_BUDGET | 1 | 71.8 | 281.2 | 461.2 |
| KOC_10 | 18:40 | 18:32:14 | NOT_STARTED | TICK_BUDGET | 1 | - | - | - |
| KOC_11 | 19:15 | 19:06:05 | COMPLETE |  | 2 | 340.5 | -108.7 | 71.3 |
| KOC_12 | 19:50 | 19:41:16 | PARTIAL | TICK_BUDGET | 1 | 0.8 | 282.0 | 462.0 |
| KSM_01 | 10:20 | 10:12:15 | COMPLETE |  | 2 | 134.6 | -20.7 | 159.3 |
| KSM_02 | 10:50 | 10:42:15 | COMPLETE |  | 2 | 138.2 | -21.6 | 158.4 |
| KSM_03 | 11:20 | 11:11:06 | MISSING | TICK_BUDGET | 1 | - | - | - |
| KSM_04 | 12:00 | 11:52:15 | COMPLETE |  | 2 | 140.6 | -21.2 | 158.8 |
| KSM_05 | 12:30 | 12:22:16 | COMPLETE |  | 2 | 208.0 | -82.4 | 97.6 |
| KSM_06 | 13:05 | 12:56:06 | COMPLETE |  | 2 | 326.4 | -95.3 | 84.7 |
| KSM_07 | 13:35 | 13:25:53 | PARTIAL | TICK_BUDGET | 1 | 182.1 | 123.1 | 303.1 |
| KSM_08 | 14:10 | 14:01:30 | NOT_STARTED | TICK_BUDGET | 2 | - | - | - |
| KSM_09 | 14:40 | 14:31:07 | NOT_STARTED | TICK_BUDGET | 1 | - | - | - |
| KSM_10 | 15:20 | 15:11:11 | PARTIAL | TICK_BUDGET | 1 | 183.1 | 104.4 | 284.4 |
| KSM_11 | 15:55 | 15:46:15 | PARTIAL | CHECK10_SOON | 2 | 317.1 | -87.5 | 92.5 |
| MIZ_01 | 10:30 | 10:22:18 | COMPLETE |  | 2 | 202.5 | -43.6 | 136.4 |
| MIZ_02 | 11:05 | 10:56:25 | NOT_STARTED | TICK_BUDGET | 3 | - | - | - |
| MIZ_03 | 11:45 | 11:37:18 | COMPLETE |  | 2 | 153.6 | -23.5 | 156.5 |
| MIZ_04 | 12:20 | 12:12:16 | COMPLETE |  | 2 | 188.3 | -80.7 | 99.3 |
| MIZ_05 | 12:55 | 12:47:16 | COMPLETE |  | 2 | 201.8 | -95.1 | 84.9 |
| MIZ_06 | 13:30 | 13:22:16 | COMPLETE |  | 2 | 225.5 | -115.8 | 64.2 |
| MIZ_07 | 14:05 | 13:57:17 | PARTIAL | POST_WINDOW | 2 | 340.2 | -96.2 | 83.8 |
| MIZ_08 | 14:35 | 14:27:05 | NOT_STARTED | TICK_BUDGET | 2 | - | - | - |
| MIZ_09 | 15:10 | 15:02:23 | NOT_STARTED | TICK_BUDGET | 3 | - | - | - |
| MIZ_10 | 15:50 | 15:42:30 | NOT_STARTED | TICK_BUDGET | 2 | - | - | - |
| MIZ_11 | 16:25 | 16:16:37 | NOT_STARTED | TICK_BUDGET | 2 | - | - | - |
| MIZ_12 | 17:00 | 16:52:32 | PARTIAL | TICK_BUDGET | 1 | 70.8 | 136.1 | 316.1 |
| OHI_01 | 11:00 | 10:52:19 | MISSING | TICK_BUDGET | 3 | - | - | - |
| OHI_02 | 11:35 | 11:26:17 | MISSING | POST_WINDOW | 2 | - | - | - |
| OHI_03 | 12:10 | 12:02:17 | PARTIAL | POST_WINDOW | 2 | 339.3 | -111.5 | 68.5 |
| OHI_04 | 12:45 | 12:37:30 | PARTIAL | TICK_BUDGET | 1 | 67.2 | 141.3 | 321.3 |
| OHI_05 | 13:20 | 13:11:06 | MISSING | CHECK10_SOON | 2 | - | - | - |
| OHI_06 | 13:55 | 13:47:47 | PARTIAL | POST_WINDOW | 2 | 246.9 | -111.0 | 69.0 |
| OHI_07 | 14:30 | 14:23:21 | MISSING | CHECK10_SOON | 2 | - | - | - |
| OHI_08 | 15:05 | 14:56:07 | NOT_STARTED | TICK_BUDGET | 3 | - | - | - |
| OHI_09 | 15:45 | 15:37:16 | MISSING | POST_WINDOW | 2 | - | - | - |
| OHI_10 | 16:30 | 16:22:20 | COMPLETE |  | 2 | 161.8 | -50.0 | 130.0 |
| OHI_11 | 17:10 | 17:02:20 | MISSING | TICK_BUDGET | 1 | - | - | - |
| OHI_12 | 17:50 | 17:42:29 | NOT_STARTED | TICK_BUDGET | 1 | - | - | - |
| SON_01 | 10:40 | 10:32:18 | COMPLETE |  | 2 | 72.3 | 36.7 | 216.7 |
| SON_02 | 11:10 | 11:01:14 | COMPLETE |  | 2 | 222.3 | 1.3 | 181.3 |
| SON_03 | 11:40 | 11:31:34 | NOT_STARTED | TICK_BUDGET | 2 | - | - | - |
| SON_04 | 12:10 | 12:03:17 | MISSING | POST_WINDOW | 2 | - | - | - |
| SON_05 | 12:40 | 12:32:17 | PARTIAL | POST_WINDOW | 2 | 318.5 | -98.1 | 81.9 |
| SON_06 | 13:10 | 13:01:20 | PARTIAL | TICK_BUDGET | 1 | 134.9 | 143.6 | 323.6 |
| SON_07 | 13:45 | 13:38:14 | NOT_STARTED | TICK_BUDGET | 1 | - | - | - |
| SON_08 | 14:20 | 14:11:20 | MISSING | TICK_BUDGET | 1 | - | - | - |
| SON_09 | 14:55 | 14:47:17 | MISSING | CHECK10_SOON | 2 | - | - | - |
| SON_10 | 15:30 | 15:22:18 | COMPLETE |  | 2 | 210.2 | -98.1 | 81.9 |
| SON_11 | 16:05 | 15:57:19 | MISSING | TICK_BUDGET | 1 | - | - | - |
| SON_12 | 16:42 | 16:34:22 | COMPLETE |  | 2 | 151.2 | -56.3 | 123.7 |
