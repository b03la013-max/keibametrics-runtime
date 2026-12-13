## 自動改善の判定（2026-12-13）

昇格中の C29-KRS-CAP-60 を監視中（32R）

- 試用中の判定：KEEP_PROMOTED_UNDER_MIN_RACES（降格条件 PFS_AND_PFS_EX_TOP1_BELOW_R54_60、32R／最低 100R、降格条件不成立）。detail.checks は昇格条件の形での参考比較で、試用中の継続・降格には使わない

- C13-FORMAL-MIX-P2BOX20：32R／PFS 46.42% 対 GEN:KRSCAP:mode=1 57.3%／最大払戻除く 38.07% 対 39.41%／的中 23 対 19／未達：races・pfs・pfs_ex_top1・venues_better・no_venue_much_worse・delivered_budget_pfs・delivered_budget_pfs_ex_top1
- C15-FORMAL-MIX-WAXIS-TRIO：32R／PFS 46.42% 対 GEN:KRSCAP:mode=1 57.3%／最大払戻除く 38.07% 対 39.41%／的中 23 対 19／未達：races・pfs・pfs_ex_top1・venues_better・no_venue_much_worse・delivered_budget_pfs・delivered_budget_pfs_ex_top1
- C22-KEEP-MEC-TRIO20：32R／PFS 48.13% 対 GEN:KRSCAP:mode=1 57.3%／最大払戻除く 29.95% 対 39.41%／的中 19 対 19／未達：races・pfs・pfs_ex_top1・venues_better・delivered_budget_pfs・delivered_budget_pfs_ex_top1
- C24-W-PLUS-TOP2POP-SAME-BUDGET：32R／PFS 41.69% 対 GEN:KRSCAP:mode=1 57.3%／最大払戻除く 33.19% 対 39.41%／的中 25 対 19／未達：races・pfs・pfs_ex_top1・venues_better・delivered_budget_pfs・delivered_budget_pfs_ex_top1
- C28-CORE-LAYER-60：32R／PFS 45.23% 対 GEN:KRSCAP:mode=1 57.3%／最大払戻除く 31.21% 対 39.41%／的中 15 対 19／未達：races・pfs・pfs_ex_top1・hits・venues_better・delivered_budget_pfs・delivered_budget_pfs_ex_top1
- C30-KRS-CAP-TEMPERED-60：32R／PFS 57.3% 対 GEN:KRSCAP:mode=1 57.3%／最大払戻除く 39.41% 対 39.41%／的中 19 対 19／未達：races・pfs・pfs_ex_top1・venues_better・delivered_budget_pfs・delivered_budget_pfs_ex_top1
- C31-W-PLUS-KRS-TOP1-60：32R／PFS 44.76% 対 GEN:KRSCAP:mode=1 57.3%／最大払戻除く 36.35% 対 39.41%／的中 19 対 19／未達：races・pfs・pfs_ex_top1・venues_better・no_venue_much_worse・delivered_budget_pfs・delivered_budget_pfs_ex_top1
- C32-SCTP-TRIO10-60：32R／PFS 49.38% 対 GEN:KRSCAP:mode=1 57.3%／最大払戻除く 41.13% 対 39.41%／的中 25 対 19／未達：races・pfs・venues_better・delivered_budget_pfs・delivered_budget_pfs_ex_top1
- C33-SCTP-TRIO20-60：32R／PFS 49.48% 対 GEN:KRSCAP:mode=1 57.3%／最大払戻除く 41.24% 対 39.41%／的中 25 対 19／未達：races・pfs・venues_better・delivered_budget_pfs・delivered_budget_pfs_ex_top1
- C34-SCTP-TRIO30-60：32R／PFS 50.53% 対 GEN:KRSCAP:mode=1 57.3%／最大払戻除く 42.32% 対 39.41%／的中 26 対 19／未達：races・pfs・venues_better・no_venue_much_worse・delivered_budget_pfs・delivered_budget_pfs_ex_top1
- C35-G008-PLUS-KRS1-P20-60：32R／PFS 44.81% 対 GEN:KRSCAP:mode=1 57.3%／最大払戻除く 36.41% 対 39.41%／的中 28 対 19／未達：races・pfs・pfs_ex_top1・venues_better・delivered_budget_pfs・delivered_budget_pfs_ex_top1
- C37-STATRANK-OWN-60：32R／PFS 56.21% 対 GEN:KRSCAP:mode=1 57.3%／最大払戻除く 42.55% 対 39.41%／的中 19 対 19／未達：races・pfs・venues_better・delivered_budget_pfs・delivered_budget_pfs_ex_top1
- C38-STATRANK-BENTER-60：32R／PFS 45.18% 対 GEN:KRSCAP:mode=1 57.3%／最大払戻除く 31.16% 対 39.41%／的中 18 対 19／未達：races・pfs・pfs_ex_top1・hits・venues_better・no_venue_much_worse・delivered_budget_pfs・delivered_budget_pfs_ex_top1
- C39-EXCL-STAT-K3-60：32R／PFS 54.59% 対 GEN:KRSCAP:mode=1 57.3%／最大払戻除く 39.63% 対 39.41%／的中 18 対 19／未達：races・same_budget・pfs・hits・venues_better・no_venue_much_worse・delivered_budget_pfs・delivered_budget_pfs_ex_top1

### 多重比較と検出力（証拠のみ、候補 k=14、Bonferroni 0.00357）

- C13-FORMAL-MIX-P2BOX20：差 -10.88pt（90% -30.3〜6.95）／片側p 0.82／k補正 有意でない／100Rで検出できる最小差 16.29pt／符号一致 開催日 0/1 で上・場 1/3 で上
- C15-FORMAL-MIX-WAXIS-TRIO：差 -10.88pt（90% -33.08〜8.04）／片側p 0.785／k補正 有意でない／100Rで検出できる最小差 17.77pt／符号一致 開催日 0/1 で上・場 1/3 で上
- C22-KEEP-MEC-TRIO20：差 -9.17pt（90% -19.1〜-1.23）／片側p 1.0／k補正 有意でない／100Rで検出できる最小差 7.94pt／符号一致 開催日 0/1 で上・場 0/3 で上
- C24-W-PLUS-TOP2POP-SAME-BUDGET：差 -15.6pt（90% -35.72〜2.53）／片側p 0.905／k補正 有意でない／100Rで検出できる最小差 16.32pt／符号一致 開催日 0/1 で上・場 0/3 で上
- C28-CORE-LAYER-60：差 -12.07pt（90% -39.46〜19.04）／片側p 0.7975／k補正 有意でない／100Rで検出できる最小差 25.1pt／符号一致 開催日 0/1 で上・場 1/3 で上
- C30-KRS-CAP-TEMPERED-60：差 +0.0pt（90% 0.0〜0.0）／片側p 1.0／k補正 有意でない／100Rで検出できる最小差 0.0pt／符号一致 開催日 0/1 で上・場 0/3 で上
- C31-W-PLUS-KRS-TOP1-60：差 -12.54pt（90% -28.73〜0.0）／片側p 1.0／k補正 有意でない／100Rで検出できる最小差 13.66pt／符号一致 開催日 0/1 で上・場 0/3 で上
- C32-SCTP-TRIO10-60：差 -7.92pt（90% -29.23〜9.38）／片側p 0.73／k補正 有意でない／100Rで検出できる最小差 17.39pt／符号一致 開催日 0/1 で上・場 1/3 で上
- C33-SCTP-TRIO20-60：差 -7.81pt（90% -30.4〜11.69）／片側p 0.6775／k補正 有意でない／100Rで検出できる最小差 18.27pt／符号一致 開催日 0/1 で上・場 1/3 で上
- C34-SCTP-TRIO30-60：差 -6.77pt（90% -29.35〜11.16）／片側p 0.7325／k補正 有意でない／100Rで検出できる最小差 17.37pt／符号一致 開催日 0/1 で上・場 1/3 で上
- C35-G008-PLUS-KRS1-P20-60：差 -12.49pt（90% -36.07〜9.5）／片側p 0.8175／k補正 有意でない／100Rで検出できる最小差 19.27pt／符号一致 開催日 0/1 で上・場 1/3 で上
- C37-STATRANK-OWN-60：差 -1.08pt（90% -27.31〜32.31）／片側p 0.5075／k補正 有意でない／100Rで検出できる最小差 25.3pt／符号一致 開催日 0/1 で上・場 1/3 で上
- C38-STATRANK-BENTER-60：差 -12.12pt（90% -59.43〜25.19）／片側p 0.725／k補正 有意でない／100Rで検出できる最小差 36.4pt／符号一致 開催日 0/1 で上・場 1/3 で上
- C39-EXCL-STAT-K3-60：差 -2.7pt（90% -39.83〜33.88）／片側p 0.505／k補正 有意でない／100Rで検出できる最小差 33.82pt／符号一致 開催日 0/1 で上・場 2/3 で上

### 自動で作った改善案

- 比較中の自動案：0／6（なし）
## 自動の改善採否（承認不要・Owner 2026-11-28）

- 点数を減らす系列：試用中 B6_ALL30（139R）
- KRS の入力：変更なし
  - HOLD15：533R・対数損失 2.2017（正式 2.191）
- 直前の再予想（Rev2）：変更なし
  - 同じ258R：Rev1 PFS 68.27%（最大払戻除く 64.34%）／Rev2 PFS 61.46%（57.51%）
### 競馬場ごとの改善（全レース個別の反省から・承認不要）

- FNB：場別方式 C30-KRS-CAP-TEMPERED-60 を試用中（0R）
- 金沢：54R 計測中（最良 C33-SCTP-TRIO20-60 45.4% 対 配信 39.22%、54R）
- 高知：39R 計測中（最良 C22-KEEP-MEC-TRIO20 139.28% 対 配信 122.5%、39R）
- KSM：36R 計測中（最良 C24-W-PLUS-TOP2POP-SAME-BUDGET 69.09% 対 配信 54.41%、36R）
- 水沢：60R 計測中（最良 V003-MIZ-WPLUS-add1 109.21% 対 配信 84.32%、60R）
- 名古屋：場別方式 C38-STATRANK-BENTER-60 を試用中（0R）
- OHI：場別方式 C32-SCTP-TRIO10-60 を試用中（0R）
- 佐賀：50R 計測中（最良 C24-W-PLUS-TOP2POP-SAME-BUDGET 70.14% 対 配信 46.44%、50R）
- 園田：72R 計測中（最良 V017-SON-IDXABL-EVICEV 158.57% 対 配信 108.01%、48R）
## 4群比較（指数 × 点数、同じレース・凍結券の再生）

- 対象 947R（2026-11-16〜2026-12-13）。A=60点方式×60点／B=G018（ASI除去）×60点／C=60点方式×30点／D=G018×30点（12/10〜12/12の配信）／E=C29×60点／F=C29×30点（12/13からの配信）

| 群 | 投資 | 払戻 | 回収率 | 最大払戻除外 | 的中R |
|---|---|---|---|---|---|
| A_R54x60 | 5,669,400 | 4,115,100 | 72.58% | 62.23% | 439 |
| B_G018x60 | 5,669,400 | 4,155,020 | 73.29% | 62.94% | 438 |
| C_R54x30 | 2,838,900 | 2,648,100 | 93.28% | 72.61% | 411 |
| D_G018x30 | 2,838,900 | 2,666,480 | 93.93% | 73.26% | 410 |
| E_C29x60 | 5,669,700 | 3,632,350 | 64.07% | 60.95% | 465 |
| F_C29x30 | 2,838,900 | 2,124,180 | 74.82% | 71.26% | 425 |

- ASI除去の効果：60点で +0.71pt／30点で +0.65pt
- 30点化の効果：60点方式で +20.7pt／G018で +20.64pt（記述統計。採否は auto_promote・auto_policy の事前登録条件）
- C29（12/13から）と G018 の差：60点で -9.22pt／30点で -19.11pt
## 独立統計モデルとの競争（walk-forward・その日より前のレースだけで学習）

| 方式 | R | 勝ち馬1位 | 勝ち馬3位内 | 勝ち馬平均順位 | 上位3頭の重なり | 勝ち馬の対数損失 |
|---|---|---|---|---|---|---|
| 正式ランキング | 782 | 33.8% | 62.7% | 3.49 | 1.56 | — |
| 統計モデル（29指数のみ） | 782 | 40.2% | 75.6% | 2.66 | 1.71 | 1.7232 |
| 市場のみ | 782 | 45.5% | 75.7% | 2.61 | 1.74 | 1.6302 |
| 統計モデル（29指数＋市場） | 782 | 44.6% | 77.0% | 2.54 | 1.74 | 1.6219 |
## 独立統計モデル A/B（記録のみ・発走前凍結）

306R（2026-12-05〜2026-12-13）

| 方式 | 勝ち馬の対数損失 | Brier | 勝ち馬1位 | 勝ち馬平均順位 | 3着内捕捉 |
|---|---|---|---|---|---|
| 正式 Static | 2.1737 | 0.8583 | 23.2% | 4.12 | 1.53 |
| PAPER | 1.7327 | 0.7366 | 37.9% | 2.99 | 1.69 |
| 市場（1/オッズ） | 1.7032 | 0.7219 | 42.2% | 2.82 | 1.7 |
| 市場（β較正） | 1.7048 | 0.7234 | 42.2% | 2.82 | 1.7 |
| モデルA（29指数EN） | 1.7425 | 0.749 | 39.2% | 2.81 | 1.69 |
| モデルB（A＋市場 Benter） | 1.6849 | 0.7181 | 42.5% | 2.78 | 1.7 |

| 券面（同じレース・同点数） | PFS | 最大払戻除く | 的中R | 的中でも赤字 | 点/R |
|---|---|---|---|---|---|
| 配信券（予算で絞る前の60点） | 67.5% | 62.18% | 157 | 105 | 60.0 |
| 実際の配信券（参考） | 76.61% | 69.64% | 156 | 98 | 46.6 |
| A の馬単18＋三連単42 | 71.07% | 65.76% | 214 | 152 | 60.0 |
| B の馬単18＋三連単42 | 69.96% | 63.18% | 220 | 154 | 60.0 |
