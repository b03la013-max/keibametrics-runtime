## 自動改善の判定（2026-11-30）

昇格中の G008-WPLUS-add3 を監視中（35R）

- C13-FORMAL-MIX-P2BOX20：35R／PFS 84.6% 対 GEN:WPLUS:add=3 88.73%／最大払戻除く 32.49% 対 42.74%／的中 21 対 21／未達：races・pfs・pfs_ex_top1・venues_better・no_venue_much_worse
- C15-FORMAL-MIX-WAXIS-TRIO：35R／PFS 84.6% 対 GEN:WPLUS:add=3 88.73%／最大払戻除く 32.49% 対 42.74%／的中 21 対 21／未達：races・pfs・pfs_ex_top1・venues_better・no_venue_much_worse
- C22-KEEP-MEC-TRIO20：35R／PFS 70.04% 対 GEN:WPLUS:add=3 88.73%／最大払戻除く 23.49% 対 42.74%／的中 17 対 21／未達：races・pfs・pfs_ex_top1・hits・venues_better・no_venue_much_worse
- C24-W-PLUS-TOP2POP-SAME-BUDGET：35R／PFS 95.17% 対 GEN:WPLUS:add=3 88.73%／最大払戻除く 49.36% 対 42.74%／的中 21 対 21／未達：races・venues_better
- C28-CORE-LAYER-60：35R／PFS 34.45% 対 GEN:WPLUS:add=3 88.73%／最大払戻除く 26.47% 対 42.74%／的中 14 対 21／未達：races・pfs・pfs_ex_top1・hits・venues_better・no_venue_much_worse
- C29-KRS-CAP-60：35R／PFS 36.59% 対 GEN:WPLUS:add=3 88.73%／最大払戻除く 28.88% 対 42.74%／的中 17 対 21／未達：races・pfs・pfs_ex_top1・hits・venues_better・no_venue_much_worse
- C30-KRS-CAP-TEMPERED-60：35R／PFS 39.75% 対 GEN:WPLUS:add=3 88.73%／最大払戻除く 32.13% 対 42.74%／的中 17 対 21／未達：races・pfs・pfs_ex_top1・hits・venues_better・no_venue_much_worse
- C31-W-PLUS-KRS-TOP1-60：35R／PFS 76.37% 対 GEN:WPLUS:add=3 88.73%／最大払戻除く 30.01% 対 42.74%／的中 17 対 21／未達：races・pfs・pfs_ex_top1・hits・venues_better・no_venue_much_worse
- C32-SCTP-TRIO10-60：35R／PFS 98.34% 対 GEN:WPLUS:add=3 88.73%／最大払戻除く 52.63% 対 42.74%／的中 21 対 21／未達：races
- C33-SCTP-TRIO20-60：35R／PFS 94.32% 対 GEN:WPLUS:add=3 88.73%／最大払戻除く 42.49% 対 42.74%／的中 21 対 21／未達：races・pfs_ex_top1・venues_better
- C34-SCTP-TRIO30-60：35R／PFS 88.04% 対 GEN:WPLUS:add=3 88.73%／最大払戻除く 36.03% 対 42.74%／的中 22 対 21／未達：races・pfs・pfs_ex_top1・venues_better
- G010-TRIOBOX-n5：35R／PFS 87.16% 対 GEN:WPLUS:add=3 88.73%／最大払戻除く 35.12% 対 42.74%／的中 19 対 21／未達：races・pfs・pfs_ex_top1・hits・venues_better
- G011-MKTP2-blend75：35R／PFS 121.99% 対 GEN:WPLUS:add=3 88.73%／最大払戻除く 85.75% 対 42.74%／的中 18 対 21／未達：races・hits

### 自動で作った改善案

- 新規登録：G012-TRIOBOX-n4（GEN:TRIOBOX:n=4）← 反省 P1:HIT_BUT_LOSS（16件・78,290円）、2026-12-01 から比較
- 新規登録：G013-P2PLUS-add2（GEN:P2PLUS:add=2）← 反省 P1:ROLE_P2_MISS（4件・24,000円）、2026-12-01 から比較
- 比較中の自動案：4／6（G010-TRIOBOX-n5・G011-MKTP2-blend75・G012-TRIOBOX-n4・G013-P2PLUS-add2）
## 自動の改善採否（承認不要・Owner 2026-11-28）

- 点数を減らす系列：変更なし
  - B2_GAP_HALF：79R・PFS 41.65%（配信 47.97%）
  - B4_ANY_HALF：79R・PFS 42.61%（配信 47.97%）
  - B5_ALL20：79R・PFS 35.05%（配信 47.97%）
  - B6_ALL30：79R・PFS 42.4%（配信 47.97%）
- KRS の入力：変更なし
  - HOLD15：74R・対数損失 2.0532（正式 2.0445）
### 競馬場ごとの改善（全レース個別の反省から・承認不要）

- 金沢：11R 計測中
- 水沢：12R 計測中
- OHI：12R 計測中
- 新しい場別の改善案：V005-KNZ-CORE-n4
- 新しい場別の改善案：V006-MIZ-CORE-n2
- 新しい場別の改善案：V007-OHI-WPLUS-add1
