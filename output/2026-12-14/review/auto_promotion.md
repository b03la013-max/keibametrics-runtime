## 自動改善の判定（2026-12-14）

昇格中の C29-KRS-CAP-60 を監視中（67R）

- 試用中の判定：KEEP_PROMOTED_UNDER_MIN_RACES（降格条件 PFS_AND_PFS_EX_TOP1_BELOW_R54_60、67R／最低 100R、降格条件不成立）。detail.checks は昇格条件の形での参考比較で、試用中の継続・降格には使わない

- C13-FORMAL-MIX-P2BOX20：67R／PFS 61.36% 対 GEN:KRSCAP:mode=1 64.21%／最大払戻除く 54.37% 対 55.92%／的中 45 対 36／未達：races・pfs・pfs_ex_top1・no_venue_much_worse・delivered_budget_pfs・delivered_budget_pfs_ex_top1
- C15-FORMAL-MIX-WAXIS-TRIO：67R／PFS 61.36% 対 GEN:KRSCAP:mode=1 64.21%／最大払戻除く 54.37% 対 55.92%／的中 45 対 36／未達：races・pfs・pfs_ex_top1・no_venue_much_worse・delivered_budget_pfs・delivered_budget_pfs_ex_top1
- C22-KEEP-MEC-TRIO20：67R／PFS 62.96% 対 GEN:KRSCAP:mode=1 64.21%／最大払戻除く 54.64% 対 55.92%／的中 36 対 36／未達：races・pfs・pfs_ex_top1・delivered_budget_pfs・delivered_budget_pfs_ex_top1
- C24-W-PLUS-TOP2POP-SAME-BUDGET：67R／PFS 62.0% 対 GEN:KRSCAP:mode=1 64.21%／最大払戻除く 53.83% 対 55.92%／的中 45 対 36／未達：races・pfs・pfs_ex_top1・venues_better・delivered_budget_pfs・delivered_budget_pfs_ex_top1
- C28-CORE-LAYER-60：67R／PFS 45.02% 対 GEN:KRSCAP:mode=1 64.21%／最大払戻除く 38.44% 対 55.92%／的中 29 対 36／未達：races・pfs・pfs_ex_top1・hits・venues_better・no_venue_much_worse・delivered_budget_pfs・delivered_budget_pfs_ex_top1
- C30-KRS-CAP-TEMPERED-60：67R／PFS 64.21% 対 GEN:KRSCAP:mode=1 64.21%／最大払戻除く 55.92% 対 55.92%／的中 36 対 36／未達：races・pfs・pfs_ex_top1・venues_better・delivered_budget_pfs・delivered_budget_pfs_ex_top1
- C31-W-PLUS-KRS-TOP1-60：67R／PFS 60.08% 対 GEN:KRSCAP:mode=1 64.21%／最大払戻除く 51.89% 対 55.92%／的中 35 対 36／未達：races・pfs・pfs_ex_top1・hits・no_venue_much_worse・delivered_budget_pfs・delivered_budget_pfs_ex_top1
- C32-SCTP-TRIO10-60：67R／PFS 68.46% 対 GEN:KRSCAP:mode=1 64.21%／最大払戻除く 60.39% 対 55.92%／的中 46 対 36／未達：races・delivered_budget_pfs・delivered_budget_pfs_ex_top1
- C33-SCTP-TRIO20-60：67R／PFS 69.39% 対 GEN:KRSCAP:mode=1 64.21%／最大払戻除く 59.21% 対 55.92%／的中 46 対 36／未達：races・delivered_budget_pfs・delivered_budget_pfs_ex_top1
- C34-SCTP-TRIO30-60：67R／PFS 61.38% 対 GEN:KRSCAP:mode=1 64.21%／最大払戻除く 54.39% 対 55.92%／的中 48 対 36／未達：races・pfs・pfs_ex_top1・venues_better・no_venue_much_worse・delivered_budget_pfs・delivered_budget_pfs_ex_top1
- C35-G008-PLUS-KRS1-P20-60：67R／PFS 52.42% 対 GEN:KRSCAP:mode=1 64.21%／最大払戻除く 46.34% 対 55.92%／的中 50 対 36／未達：races・pfs・pfs_ex_top1・venues_better・no_venue_much_worse・delivered_budget_pfs・delivered_budget_pfs_ex_top1
- C37-STATRANK-OWN-60：67R／PFS 66.47% 対 GEN:KRSCAP:mode=1 64.21%／最大払戻除く 56.63% 対 55.92%／的中 36 対 36／未達：races・venues_better・delivered_budget_pfs・delivered_budget_pfs_ex_top1
- C38-STATRANK-BENTER-60：67R／PFS 63.98% 対 GEN:KRSCAP:mode=1 64.21%／最大払戻除く 55.84% 対 55.92%／的中 35 対 36／未達：races・pfs・pfs_ex_top1・hits・no_venue_much_worse・delivered_budget_pfs・delivered_budget_pfs_ex_top1
- C39-EXCL-STAT-K3-60：67R／PFS 65.93% 対 GEN:KRSCAP:mode=1 64.21%／最大払戻除く 57.01% 対 55.92%／的中 34 対 36／未達：races・same_budget・hits・no_venue_much_worse・delivered_budget_pfs・delivered_budget_pfs_ex_top1

### 多重比較と検出力（証拠のみ、候補 k=14、Bonferroni 0.00357）

- C13-FORMAL-MIX-P2BOX20：差 -2.86pt（90% -18.27〜13.19）／片側p 0.565／k補正 有意でない／100Rで検出できる最小差 19.88pt／符号一致 開催日 1/2 で上・場 3/5 で上
- C15-FORMAL-MIX-WAXIS-TRIO：差 -2.86pt（90% -19.54〜11.35）／片側p 0.6275／k補正 有意でない／100Rで検出できる最小差 19.42pt／符号一致 開催日 1/2 で上・場 3/5 で上
- C22-KEEP-MEC-TRIO20：差 -1.26pt（90% -9.88〜7.78）／片側p 0.595／k補正 有意でない／100Rで検出できる最小差 11.46pt／符号一致 開催日 1/2 で上・場 2/5 で上
- C24-W-PLUS-TOP2POP-SAME-BUDGET：差 -2.22pt（90% -16.86〜10.05）／片側p 0.62／k補正 有意でない／100Rで検出できる最小差 17.41pt／符号一致 開催日 1/2 で上・場 1/5 で上
- C28-CORE-LAYER-60：差 -19.19pt（90% -39.42〜3.1）／片側p 0.925／k補正 有意でない／100Rで検出できる最小差 25.83pt／符号一致 開催日 0/2 で上・場 2/5 で上
- C30-KRS-CAP-TEMPERED-60：差 +0.0pt（90% 0.0〜0.0）／片側p 1.0／k補正 有意でない／100Rで検出できる最小差 0.0pt／符号一致 開催日 0/2 で上・場 0/5 で上
- C31-W-PLUS-KRS-TOP1-60：差 -4.13pt（90% -13.68〜7.26）／片側p 0.705／k補正 有意でない／100Rで検出できる最小差 13.24pt／符号一致 開催日 1/2 で上・場 2/5 で上
- C32-SCTP-TRIO10-60：差 +4.24pt（90% -9.2〜18.0）／片側p 0.2875／k補正 有意でない／100Rで検出できる最小差 16.82pt／符号一致 開催日 1/2 で上・場 3/5 で上
- C33-SCTP-TRIO20-60：差 +5.17pt（90% -10.72〜18.87）／片側p 0.2875／k補正 有意でない／100Rで検出できる最小差 17.77pt／符号一致 開催日 1/2 で上・場 4/5 で上
- C34-SCTP-TRIO30-60：差 -2.84pt（90% -20.41〜14.07）／片側p 0.5475／k補正 有意でない／100Rで検出できる最小差 22.09pt／符号一致 開催日 1/2 で上・場 2/5 で上
- C35-G008-PLUS-KRS1-P20-60：差 -11.8pt（90% -29.65〜7.74）／片側p 0.8425／k補正 有意でない／100Rで検出できる最小差 23.22pt／符号一致 開催日 0/2 で上・場 2/5 で上
- C37-STATRANK-OWN-60：差 +2.26pt（90% -19.55〜28.4）／片側p 0.4425／k補正 有意でない／100Rで検出できる最小差 29.64pt／符号一致 開催日 1/2 で上・場 2/5 で上
- C38-STATRANK-BENTER-60：差 -0.24pt（90% -19.68〜17.35）／片側p 0.4925／k補正 有意でない／100Rで検出できる最小差 24.19pt／符号一致 開催日 1/2 で上・場 3/5 で上
- C39-EXCL-STAT-K3-60：差 +1.71pt（90% -19.04〜19.51）／片側p 0.465／k補正 有意でない／100Rで検出できる最小差 24.61pt／符号一致 開催日 1/2 で上・場 3/5 で上

### 自動で作った改善案

- 比較中の自動案：0／6（なし）
## 自動の改善採否（承認不要・Owner 2026-11-28）

- 点数を減らす系列：試用中 B6_ALL30（174R）
- KRS の入力：変更なし
  - HOLD15：564R・対数損失 2.1842（正式 2.1738）
- 直前の再予想（Rev2）：変更なし
  - 同じ287R：Rev1 PFS 67.72%（最大払戻除く 64.06%）／Rev2 PFS 61.98%（58.29%）
### 競馬場ごとの改善（全レース個別の反省から・承認不要）

- FNB：場別方式 C30-KRS-CAP-TEMPERED-60 を試用中（0R）
- 川崎：12R 計測中
- 金沢：65R 計測中（最良 C39-EXCL-STAT-K3-60 75.75% 対 配信 68.51%、31R）
- 高知：39R 計測中（最良 C22-KEEP-MEC-TRIO20 139.28% 対 配信 122.5%、39R）
- KSM：36R 計測中（最良 C24-W-PLUS-TOP2POP-SAME-BUDGET 69.09% 対 配信 54.41%、36R）
- 水沢：72R 計測中（最良 V026-MIZ-IDXABL-CFIg-L 108.89% 対 配信 100.07%、36R）
- 名古屋：場別方式 C38-STATRANK-BENTER-60 を試用中（0R）
- OHI：場別方式 C32-SCTP-TRIO10-60 を試用中（0R）
- 佐賀：50R 計測中（最良 C24-W-PLUS-TOP2POP-SAME-BUDGET 70.14% 対 配信 46.44%、50R）
- 園田：72R 計測中（最良 V017-SON-IDXABL-EVICEV 158.57% 対 配信 108.01%、48R）
- 新しい場別の改善案：V037-KAW-IDXABL-ASI
- 新しい場別の改善案：V038-KAW-WPLUS-add1
## 4群比較（指数 × 点数、同じレース・凍結券の再生）

- 対象 982R（2026-11-16〜2026-12-14）。A=60点方式×60点／B=G018（ASI除去）×60点／C=60点方式×30点／D=G018×30点（12/10〜12/12の配信）／E=C29×60点／F=C29×30点（12/13からの配信）

| 群 | 投資 | 払戻 | 回収率 | 最大払戻除外 | 的中R |
|---|---|---|---|---|---|
| A_R54x60 | 5,879,400 | 4,270,710 | 72.64% | 62.66% | 455 |
| B_G018x60 | 5,879,400 | 4,310,630 | 73.32% | 63.34% | 454 |
| C_R54x30 | 2,943,900 | 2,724,840 | 92.56% | 72.62% | 426 |
| D_G018x30 | 2,943,900 | 2,743,220 | 93.18% | 73.25% | 425 |
| E_C29x60 | 5,879,700 | 3,780,480 | 64.3% | 61.29% | 482 |
| F_C29x30 | 2,943,900 | 2,208,320 | 75.01% | 71.58% | 441 |

- ASI除去の効果：60点で +0.68pt／30点で +0.62pt
- 30点化の効果：60点方式で +19.92pt／G018で +19.86pt（記述統計。採否は auto_promote・auto_policy の事前登録条件）
- C29（12/13から）と G018 の差：60点で -9.02pt／30点で -18.17pt
## 独立統計モデルとの競争（walk-forward・その日より前のレースだけで学習）

| 方式 | R | 勝ち馬1位 | 勝ち馬3位内 | 勝ち馬平均順位 | 上位3頭の重なり | 勝ち馬の対数損失 |
|---|---|---|---|---|---|---|
| 正式ランキング | 817 | 34.0% | 62.3% | 3.49 | 1.56 | — |
| 統計モデル（29指数のみ） | 817 | 40.4% | 75.4% | 2.66 | 1.71 | 1.7249 |
| 市場のみ | 817 | 45.3% | 75.6% | 2.62 | 1.73 | 1.6342 |
| 統計モデル（29指数＋市場） | 817 | 44.8% | 76.7% | 2.54 | 1.74 | 1.6235 |
## 独立統計モデル A/B（記録のみ・発走前凍結）

340R（2026-12-05〜2026-12-14）

| 方式 | 勝ち馬の対数損失 | Brier | 勝ち馬1位 | 勝ち馬平均順位 | 3着内捕捉 |
|---|---|---|---|---|---|
| 正式 Static | 2.1677 | 0.8572 | 23.8% | 4.12 | 1.5 |
| PAPER | 1.7309 | 0.7364 | 37.9% | 2.95 | 1.67 |
| 市場（1/オッズ） | 1.705 | 0.7217 | 42.1% | 2.82 | 1.68 |
| 市場（β較正） | 1.7075 | 0.7232 | 42.1% | 2.82 | 1.68 |
| モデルA（29指数EN） | 1.741 | 0.749 | 39.7% | 2.79 | 1.69 |
| モデルB（A＋市場 Benter） | 1.6849 | 0.7174 | 42.4% | 2.78 | 1.69 |

| 券面（同じレース・同点数） | PFS | 最大払戻除く | 的中R | 的中でも赤字 | 点/R |
|---|---|---|---|---|---|
| 配信券（予算で絞る前の60点） | 68.01% | 63.23% | 174 | 113 | 60.0 |
| 実際の配信券（参考） | 77.01% | 70.5% | 172 | 107 | 44.9 |
| A の馬単18＋三連単42 | 69.72% | 64.95% | 238 | 169 | 60.0 |
| B の馬単18＋三連単42 | 68.36% | 62.26% | 244 | 170 | 60.0 |
