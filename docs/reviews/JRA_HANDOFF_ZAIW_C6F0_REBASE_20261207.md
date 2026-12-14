# 引き継ぎ：挑戦者指数 CAND-ZAIW-c6f0732ede を現行 ZAI_WIN v1.2 と比べ直す（2026-12-07）

出典：Owner 上濵さん 2026-12-07 第1回採否判断 ③ 承認（`profiles/KM_JRA_FIRST_ADOPTION_DECISION_20261207.json`）。
状態：DONE（2026-12-14 平日の改善実装。PR #__PR__、記録 `runtime/analysis/jra_zaiw_rebase_v12.py` → `runtime/jra_zaiw_rebase_v12/`（研究ワークフローで開催日ごとに freeze / evaluate / summary を自動継続）。結果：v1.2 本番の 71R で c6f0732ede − v1.2 = +0.005（95% [−0.023, +0.038]）、勝ち馬3位内率の差 0、判定 CONTINUE（100R 未満・区間上限 ≥ 0）。11/15〜11/29 の 127R（参考）も +0.016（[−0.005, +0.037]）で、v1.1 相手に出ていた差は v1.2 にすでに取り込まれている。100R に達したら summary.json の verdict を KIEP が読む。週報 `docs/reviews/JRA_WEEKDAY_IMPROVEMENT_20261214.md`）

## 事実
- c6f0732ede は 106R で採用候補（上位3頭の平均順位 −0.195、95% [−0.289, −0.104]）。ただし比較相手は旧 ZAI_WIN v1.1。
- 本番は 11/29 から v1.2（ADOPT-20261129-ZAIW-01）。v1.2 相手の差は未測定。

## やること（記録のみ、本番は変えない）
1. `runtime/analysis/jra_index_research.py` の評価で、c6f0732ede の比較相手を v1.2 にした前向きの対差（同じ凍結済みレース、frozen_at < 結果）を出す。v1.2 が本番になった 11/30 以降のレースだけで出し、それ以前は参考として分けて書く。
2. 事前登録の採用条件（100R 以上・区間上限 < 0・勝ち馬3位内率が2ポイント超悪化しない・30R以上の馬場で0.3超悪化しない）を v1.2 相手に当てはめる。条件や係数は変えない。
3. 結果を `docs/reviews/JRA_WEEKDAY_IMPROVEMENT_<日付>.md` に書き、満たせば KIEP の共通手順（新しい版名・算式 SHA・台帳）で扱う。未達なら継続。
