# 2027-01-02 組合せオッズ（証拠）の時刻差（B10 n461、証拠のみ）

- T-10 見直しの済んだレース 36、状態 {'COMPLETE': 12, 'MISSING': 13, 'NOT_STARTED': 6, 'PARTIAL': 5}、停止理由 {'POST_WINDOW': 5, 'TICK_BUDGET': 14, 'CHECK10_SOON': 5}
- 締切（発走3分前）より後の受信 7件、T-10 完了→最初の要求 中央値 135.8秒、最後の受信→発走 中央値 205.8秒、最後の受信→締切 最小 -145.1秒
- 秒の負の値は締切・発走より後。券面・締切・署名・配信には使わない。NO_RECORD は記録なし、NOT_STARTED は予算切れで始まらなかった仕事（n516）。

| レース | 発走 | T-10完了 | 状態 | 停止 | 試行 | T-10→要求(秒) | 最後の受信→締切(秒) | 最後の受信→発走(秒) |
|---|---|---|---|---|---:|---:|---:|---:|
| KAW_01 | 11:00 | 10:52:21 | COMPLETE |  | 2 | 91.1 | 34.0 | 214.0 |
| KAW_02 | 11:30 | 11:22:35 | COMPLETE |  | 2 | 278.6 | -145.1 | 34.9 |
| KAW_03 | 12:00 | 11:53:43 | MISSING | POST_WINDOW | 2 | - | - | - |
| KAW_04 | 12:35 | 12:27:24 | MISSING | TICK_BUDGET | 2 | - | - | - |
| KAW_05 | 13:05 | 12:59:44 | NOT_STARTED | TICK_BUDGET | 1 | - | - | - |
| KAW_06 | 13:40 | 13:31:23 | MISSING | TICK_BUDGET | 1 | - | - | - |
| KAW_07 | 14:15 | 14:08:00 | PARTIAL | TICK_BUDGET | 1 | 16.1 | 162.3 | 342.3 |
| KAW_08 | 14:50 | 14:42:25 | COMPLETE |  | 2 | 174.9 | -43.6 | 136.4 |
| KAW_09 | 15:25 | 15:17:25 | COMPLETE |  | 2 | 135.8 | 16.1 | 196.1 |
| KAW_10 | 16:00 | 15:52:24 | COMPLETE |  | 2 | 173.3 | -44.1 | 135.9 |
| KAW_11 | 16:35 | 16:27:24 | COMPLETE |  | 2 | 184.0 | -46.4 | 133.6 |
| KAW_12 | 17:10 | 17:02:23 | COMPLETE |  | 1 | 56.2 | 97.7 | 277.7 |
| NGY_01 | 12:25 | 12:16:24 | PARTIAL | POST_WINDOW | 2 | 382.9 | -109.3 | 70.7 |
| NGY_02 | 12:58 | 12:49:26 | COMPLETE |  | 1 | 7.6 | 144.1 | 324.1 |
| NGY_03 | 13:33 | 13:24:47 | MISSING | POST_WINDOW | 3 | - | - | - |
| NGY_04 | 14:08 | 14:00:22 | NOT_STARTED | TICK_BUDGET | 1 | - | - | - |
| NGY_05 | 14:40 | 14:31:28 | MISSING | CHECK10_SOON | 2 | - | - | - |
| NGY_06 | 15:15 | 15:06:07 | MISSING | CHECK10_SOON | 2 | - | - | - |
| NGY_07 | 15:50 | 15:41:23 | MISSING | CHECK10_SOON | 2 | - | - | - |
| NGY_08 | 16:25 | 16:17:25 | MISSING | CHECK10_SOON | 2 | - | - | - |
| NGY_09 | 17:00 | 16:52:25 | PARTIAL | TICK_BUDGET | 1 | 0.2 | 150.4 | 330.4 |
| NGY_10 | 17:40 | 17:32:20 | COMPLETE |  | 1 | 62.9 | 34.8 | 214.8 |
| NGY_11 | 18:15 | 18:07:25 | MISSING | TICK_BUDGET | 1 | - | - | - |
| NGY_12 | 18:50 | 18:42:25 | COMPLETE |  | 2 | 187.2 | -35.2 | 144.8 |
| SON_01 | 10:45 | 10:37:23 | COMPLETE |  | 2 | 88.2 | 31.6 | 211.6 |
| SON_02 | 11:15 | 11:07:26 | COMPLETE |  | 2 | 234.2 | -104.3 | 75.7 |
| SON_03 | 11:45 | 11:39:22 | MISSING | POST_WINDOW | 2 | - | - | - |
| SON_04 | 12:15 | 12:07:24 | MISSING | POST_WINDOW | 2 | - | - | - |
| SON_05 | 12:50 | 12:42:23 | MISSING | TICK_BUDGET | 1 | - | - | - |
| SON_06 | 13:25 | 13:15:44 | MISSING | CHECK10_SOON | 2 | - | - | - |
| SON_07 | 14:00 | 13:52:23 | PARTIAL | TICK_BUDGET | 1 | 122.5 | 92.7 | 272.7 |
| SON_08 | 14:30 | 14:22:23 | NOT_STARTED | TICK_BUDGET | 1 | - | - | - |
| SON_09 | 15:05 | 14:57:23 | NOT_STARTED | TICK_BUDGET | 1 | - | - | - |
| SON_10 | 15:36 | 15:29:23 | NOT_STARTED | TICK_BUDGET | 2 | - | - | - |
| SON_11 | 16:12 | 16:04:21 | NOT_STARTED | TICK_BUDGET | 2 | - | - | - |
| SON_12 | 16:45 | 16:36:23 | PARTIAL | TICK_BUDGET | 2 | 188.4 | 25.8 | 205.8 |
