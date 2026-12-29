# 2026-12-29 組合せオッズ（証拠）の時刻差（B10 n461、証拠のみ）

- T-10 見直しの済んだレース 55、状態 {'NOT_STARTED': 29, 'MISSING': 13, 'COMPLETE': 6, 'PARTIAL': 6, 'NO_RECORD': 1}、停止理由 {'TICK_BUDGET': 40, 'POST_WINDOW': 5, 'CHECK10_SOON': 3}
- 締切（発走3分前）より後の受信 11件、T-10 完了→最初の要求 中央値 267.6秒、最後の受信→発走 中央値 85.3秒、最後の受信→締切 最小 -118.6秒
- 秒の負の値は締切・発走より後。券面・締切・署名・配信には使わない。NO_RECORD は記録なし、NOT_STARTED は予算切れで始まらなかった仕事（n516）。

| レース | 発走 | T-10完了 | 状態 | 停止 | 試行 | T-10→要求(秒) | 最後の受信→締切(秒) | 最後の受信→発走(秒) |
|---|---|---|---|---|---:|---:|---:|---:|
| KOC_01 | 15:00 | 14:51:26 | NOT_STARTED | TICK_BUDGET | 1 | - | - | - |
| KOC_02 | 15:30 | 15:21:33 | NOT_STARTED | TICK_BUDGET | 2 | - | - | - |
| KOC_03 | 16:00 | 15:50:29 | NOT_STARTED | TICK_BUDGET | 2 | - | - | - |
| KOC_04 | 16:30 | 16:22:28 | NOT_STARTED | TICK_BUDGET | 2 | - | - | - |
| KOC_05 | 17:00 | 16:53:18 | MISSING | TICK_BUDGET | 2 | - | - | - |
| KOC_08 | 18:40 | 18:31:15 | MISSING | TICK_BUDGET | 1 | - | - | - |
| KOC_09 | 19:15 | 19:06:15 | COMPLETE |  | 2 | 318.6 | -96.3 | 83.7 |
| KOC_10 | 19:45 | 19:38:14 | PARTIAL | TICK_BUDGET | 1 | 61.7 | 42.7 | 222.7 |
| KOC_11 | 20:20 | 20:12:16 | NOT_STARTED | TICK_BUDGET | 1 | - | - | - |
| KOC_12 | 20:50 | 20:42:16 | COMPLETE |  | 2 | 187.5 | -26.3 | 153.7 |
| KSM_01 | 10:45 | 10:36:19 | MISSING | TICK_BUDGET | 3 | - | - | - |
| KSM_02 | 11:20 | 11:11:21 | NOT_STARTED | TICK_BUDGET | 1 | - | - | - |
| KSM_03 | 11:50 | 11:42:20 | PARTIAL | POST_WINDOW | 2 | 290.4 | -118.6 | 61.4 |
| KSM_04 | 12:25 | 12:16:07 | MISSING | CHECK10_SOON | 2 | - | - | - |
| KSM_05 | 12:55 | 12:46:07 | COMPLETE |  | 2 | 337.3 | -106.7 | 73.3 |
| KSM_06 | 13:25 | 13:17:21 | MISSING | CHECK10_SOON | 2 | - | - | - |
| KSM_07 | 13:55 | 13:47:21 | NOT_STARTED | TICK_BUDGET | 2 | - | - | - |
| KSM_08 | 14:30 | 14:22:20 | NOT_STARTED | TICK_BUDGET | 2 | - | - | - |
| KSM_09 | 15:05 | 14:56:31 | MISSING | TICK_BUDGET | 1 | - | - | - |
| KSM_10 | 15:35 | 15:27:19 | NOT_STARTED | TICK_BUDGET | 1 | - | - | - |
| KSM_11 | 16:10 | 16:01:11 | NOT_STARTED | TICK_BUDGET | 1 | - | - | - |
| MIZ_01 | 10:35 | 10:26:06 | MISSING | TICK_BUDGET | 3 | - | - | - |
| MIZ_02 | 11:15 | 11:07:37 | NOT_STARTED | TICK_BUDGET | 2 | - | - | - |
| MIZ_03 | 11:50 | 11:43:19 | MISSING | POST_WINDOW | 2 | - | - | - |
| MIZ_04 | 12:30 | 12:22:30 | NOT_STARTED | TICK_BUDGET | 2 | - | - | - |
| MIZ_05 | 13:05 | 12:57:22 | NOT_STARTED | TICK_BUDGET | 1 | - | - | - |
| MIZ_06 | 13:35 | 13:27:22 | NOT_STARTED | TICK_BUDGET | 1 | - | - | - |
| MIZ_07 | 14:10 | 14:02:24 | NOT_STARTED | TICK_BUDGET | 1 | - | - | - |
| MIZ_08 | 14:50 | 14:44:18 | NOT_STARTED | TICK_BUDGET | 1 | - | - | - |
| MIZ_09 | 15:25 | 15:18:18 | NOT_STARTED | TICK_BUDGET | 1 | - | - | - |
| MIZ_10 | 16:05 | 15:57:51 | NOT_STARTED | TICK_BUDGET | 1 | - | - | - |
| MIZ_11 | 16:40 | 16:32:29 | NOT_STARTED | TICK_BUDGET | 1 | - | - | - |
| OHI_01 | 10:50 | 10:42:23 | COMPLETE |  | 2 | 171.3 | -52.0 | 128.0 |
| OHI_02 | 11:25 | 11:17:28 | MISSING | TICK_BUDGET | 1 | - | - | - |
| OHI_03 | 12:00 | 11:52:23 | PARTIAL | POST_WINDOW | 2 | 274.9 | -118.6 | 61.4 |
| OHI_04 | 12:35 | 12:26:21 | NOT_STARTED | TICK_BUDGET | 1 | - | - | - |
| OHI_05 | 13:10 | 13:01:47 | MISSING | TICK_BUDGET | 1 | - | - | - |
| OHI_06 | 13:45 | 13:36:37 | NOT_STARTED | TICK_BUDGET | 1 | - | - | - |
| OHI_07 | 14:20 | 14:12:26 | NOT_STARTED | TICK_BUDGET | 1 | - | - | - |
| OHI_08 | 14:55 | 14:46:18 | NOT_STARTED | TICK_BUDGET | 2 | - | - | - |
| OHI_09 | 15:40 | 15:33:43 | NOT_STARTED | TICK_BUDGET | 1 | - | - | - |
| OHI_10 | 16:25 | 16:16:07 | MISSING | CHECK10_SOON | 2 | - | - | - |
| OHI_11 | 17:05 | 16:55:39 | MISSING | TICK_BUDGET | 1 | - | - | - |
| SON_01 | 10:40 | 10:31:06 | PARTIAL | TICK_BUDGET | 3 | 321.6 | -21.8 | 158.2 |
| SON_02 | 11:10 | 11:02:20 | PARTIAL | POST_WINDOW | 2 | 316.5 | -98.4 | 81.6 |
| SON_03 | 11:40 | 11:32:21 | COMPLETE |  | 2 | 225.9 | -115.5 | 64.5 |
| SON_04 | 12:10 | 12:02:22 | COMPLETE |  | 2 | 170.4 | -28.2 | 151.8 |
| SON_05 | 12:40 | 12:32:28 | PARTIAL | POST_WINDOW | 2 | 260.4 | -93.1 | 86.9 |
| SON_06 | 13:10 | 13:03:47 | MISSING | TICK_BUDGET | 1 | - | - | - |
| SON_07 | 13:40 | 13:33:18 | NOT_STARTED | TICK_BUDGET | 1 | - | - | - |
| SON_08 | 14:20 | 14:13:18 | NOT_STARTED | TICK_BUDGET | 1 | - | - | - |
| SON_09 | 14:50 | 14:45:17 | NOT_STARTED | TICK_BUDGET | 1 | - | - | - |
| SON_10 | 15:20 | 15:12:24 | NOT_STARTED | TICK_BUDGET | 1 | - | - | - |
| SON_11 | 15:55 | 15:49:24 | NO_RECORD |  | 0 | - | - | - |
| SON_12 | 16:35 | 16:26:22 | NOT_STARTED | TICK_BUDGET | 1 | - | - | - |
