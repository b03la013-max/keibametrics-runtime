# 2026-12-30 組合せオッズ（証拠）の時刻差（B10 n461、証拠のみ）

- T-10 見直しの済んだレース 47、状態 {'PARTIAL': 15, 'NOT_STARTED': 12, 'COMPLETE': 10, 'MISSING': 10}、停止理由 {'POST_WINDOW': 11, 'TICK_BUDGET': 25, 'ROBOTS_REFRESH_DUE': 1}
- 締切（発走3分前）より後の受信 18件、T-10 完了→最初の要求 中央値 206.2秒、最後の受信→発走 中央値 98.2秒、最後の受信→締切 最小 -147.5秒
- 秒の負の値は締切・発走より後。券面・締切・署名・配信には使わない。NO_RECORD は記録なし、NOT_STARTED は予算切れで始まらなかった仕事（n516）。

| レース | 発走 | T-10完了 | 状態 | 停止 | 試行 | T-10→要求(秒) | 最後の受信→締切(秒) | 最後の受信→発走(秒) |
|---|---|---|---|---|---:|---:|---:|---:|
| KSM_01 | 10:25 | 10:16:06 | PARTIAL | POST_WINDOW | 2 | 496.0 | -142.6 | 37.4 |
| KSM_02 | 10:55 | 10:47:15 | NOT_STARTED | TICK_BUDGET | 3 | - | - | - |
| KSM_03 | 11:25 | 11:17:15 | COMPLETE |  | 2 | 203.0 | -81.8 | 98.2 |
| KSM_04 | 11:55 | 11:47:16 | COMPLETE |  | 2 | 140.8 | -21.7 | 158.3 |
| KSM_05 | 12:25 | 12:16:16 | PARTIAL | POST_WINDOW | 2 | 445.0 | -147.5 | 32.5 |
| KSM_06 | 13:00 | 12:52:32 | MISSING | TICK_BUDGET | 1 | - | - | - |
| KSM_07 | 13:35 | 13:28:12 | PARTIAL | TICK_BUDGET | 1 | 70.3 | 44.0 | 224.0 |
| KSM_08 | 14:10 | 14:04:14 | PARTIAL | ROBOTS_REFRESH_DUE | 1 | 69.9 | 34.7 | 214.7 |
| KSM_09 | 14:45 | 14:38:13 | PARTIAL | TICK_BUDGET | 1 | 136.3 | 43.1 | 223.1 |
| KSM_10 | 15:20 | 15:11:19 | MISSING | TICK_BUDGET | 1 | - | - | - |
| KSM_11 | 15:55 | 15:46:29 | MISSING | TICK_BUDGET | 1 | - | - | - |
| MIZ_01 | 10:30 | 10:22:20 | PARTIAL | TICK_BUDGET | 1 | 122.5 | 96.2 | 276.2 |
| MIZ_02 | 11:05 | 10:55:46 | NOT_STARTED | TICK_BUDGET | 3 | - | - | - |
| MIZ_03 | 11:45 | 11:37:17 | COMPLETE |  | 2 | 147.2 | -22.6 | 157.4 |
| MIZ_04 | 12:20 | 12:12:16 | COMPLETE |  | 2 | 249.4 | -142.5 | 37.5 |
| MIZ_05 | 12:55 | 12:47:18 | NOT_STARTED | TICK_BUDGET | 1 | - | - | - |
| MIZ_06 | 13:30 | 13:22:15 | MISSING | POST_WINDOW | 2 | - | - | - |
| MIZ_07 | 14:05 | 13:56:31 | NOT_STARTED | TICK_BUDGET | 1 | - | - | - |
| MIZ_08 | 14:40 | 14:31:23 | NOT_STARTED | TICK_BUDGET | 1 | - | - | - |
| MIZ_09 | 15:15 | 15:08:08 | MISSING | TICK_BUDGET | 1 | - | - | - |
| MIZ_10 | 15:50 | 15:44:15 | MISSING | TICK_BUDGET | 1 | - | - | - |
| MIZ_11 | 16:25 | 16:17:20 | NOT_STARTED | TICK_BUDGET | 1 | - | - | - |
| MIZ_12 | 17:00 | 16:52:18 | COMPLETE |  | 1 | 1.0 | 98.6 | 278.6 |
| OHI_01 | 11:00 | 10:52:32 | MISSING | TICK_BUDGET | 3 | - | - | - |
| OHI_02 | 11:35 | 11:27:18 | PARTIAL | POST_WINDOW | 2 | 322.8 | -95.9 | 84.1 |
| OHI_03 | 12:10 | 12:02:16 | PARTIAL | POST_WINDOW | 2 | 341.3 | -112.5 | 67.5 |
| OHI_04 | 12:45 | 12:38:00 | PARTIAL | TICK_BUDGET | 1 | 67.2 | 111.1 | 291.1 |
| OHI_05 | 13:20 | 13:12:17 | COMPLETE |  | 2 | 211.0 | -84.1 | 95.9 |
| OHI_06 | 13:55 | 13:47:18 | MISSING | POST_WINDOW | 2 | - | - | - |
| OHI_07 | 14:30 | 14:22:18 | NOT_STARTED | TICK_BUDGET | 1 | - | - | - |
| OHI_08 | 15:05 | 14:56:06 | NOT_STARTED | TICK_BUDGET | 2 | - | - | - |
| OHI_09 | 15:45 | 15:35:17 | NOT_STARTED | TICK_BUDGET | 1 | - | - | - |
| OHI_10 | 16:30 | 16:24:16 | PARTIAL | TICK_BUDGET | 1 | 76.7 | -18.9 | 161.1 |
| OHI_11 | 17:10 | 17:01:06 | MISSING | TICK_BUDGET | 1 | - | - | - |
| OHI_12 | 17:50 | 17:42:20 | PARTIAL | TICK_BUDGET | 2 | 193.1 | 25.2 | 205.2 |
| SON_01 | 10:40 | 10:32:15 | COMPLETE |  | 2 | 206.2 | -45.0 | 135.0 |
| SON_02 | 11:10 | 11:01:13 | COMPLETE |  | 2 | 226.1 | -2.2 | 177.8 |
| SON_03 | 11:40 | 11:31:31 | NOT_STARTED | TICK_BUDGET | 2 | - | - | - |
| SON_04 | 12:10 | 12:03:15 | MISSING | POST_WINDOW | 2 | - | - | - |
| SON_05 | 12:40 | 12:32:15 | PARTIAL | POST_WINDOW | 2 | 351.6 | -127.9 | 52.1 |
| SON_06 | 13:10 | 13:02:15 | COMPLETE |  | 2 | 210.8 | -94.8 | 85.2 |
| SON_07 | 13:45 | 13:37:17 | COMPLETE |  | 2 | 209.0 | -95.9 | 84.1 |
| SON_08 | 14:20 | 14:13:16 | PARTIAL | POST_WINDOW | 2 | 204.5 | -95.2 | 84.8 |
| SON_09 | 14:55 | 14:47:18 | PARTIAL | POST_WINDOW | 2 | 276.2 | -108.3 | 71.7 |
| SON_10 | 15:30 | 15:22:17 | NOT_STARTED | TICK_BUDGET | 2 | - | - | - |
| SON_11 | 16:05 | 15:57:17 | NOT_STARTED | TICK_BUDGET | 2 | - | - | - |
| SON_12 | 16:40 | 16:32:18 | PARTIAL | POST_WINDOW | 2 | 329.4 | -109.0 | 71.0 |
