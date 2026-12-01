## 自動改善の判定（2026-12-01）

昇格中の G008-WPLUS-add3 を監視中（71R）

- C13-FORMAL-MIX-P2BOX20：71R／PFS 58.54% 対 GEN:WPLUS:add=3 63.98%／最大払戻除く 32.85% 対 41.28%／的中 44 対 46／未達：races・pfs・pfs_ex_top1・hits・venues_better
- C15-FORMAL-MIX-WAXIS-TRIO：71R／PFS 58.54% 対 GEN:WPLUS:add=3 63.98%／最大払戻除く 32.85% 対 41.28%／的中 44 対 46／未達：races・pfs・pfs_ex_top1・hits・venues_better
- C22-KEEP-MEC-TRIO20：71R／PFS 47.3% 対 GEN:WPLUS:add=3 63.98%／最大払戻除く 24.31% 対 41.28%／的中 37 対 46／未達：races・pfs・pfs_ex_top1・hits・venues_better・no_venue_much_worse
- C24-W-PLUS-TOP2POP-SAME-BUDGET：71R／PFS 59.01% 対 GEN:WPLUS:add=3 63.98%／最大払戻除く 36.24% 対 41.28%／的中 43 対 46／未達：races・pfs・pfs_ex_top1・hits
- C28-CORE-LAYER-60：71R／PFS 34.43% 対 GEN:WPLUS:add=3 63.98%／最大払戻除く 30.0% 対 41.28%／的中 28 対 46／未達：races・pfs・pfs_ex_top1・hits・venues_better・no_venue_much_worse
- C29-KRS-CAP-60：71R／PFS 46.37% 対 GEN:WPLUS:add=3 63.98%／最大払戻除く 36.06% 対 41.28%／的中 37 対 46／未達：races・pfs・pfs_ex_top1・hits・venues_better
- C30-KRS-CAP-TEMPERED-60：71R／PFS 49.53% 対 GEN:WPLUS:add=3 63.98%／最大払戻除く 39.27% 対 41.28%／的中 37 対 46／未達：races・pfs・pfs_ex_top1・hits・venues_better
- C31-W-PLUS-KRS-TOP1-60：71R／PFS 58.93% 対 GEN:WPLUS:add=3 63.98%／最大払戻除く 36.09% 対 41.28%／的中 36 対 46／未達：races・pfs・pfs_ex_top1・hits
- C32-SCTP-TRIO10-60：71R／PFS 61.36% 対 GEN:WPLUS:add=3 63.98%／最大払戻除く 38.62% 対 41.28%／的中 43 対 46／未達：races・pfs・pfs_ex_top1・hits
- C33-SCTP-TRIO20-60：71R／PFS 62.41% 対 GEN:WPLUS:add=3 63.98%／最大払戻除く 36.78% 対 41.28%／的中 45 対 46／未達：races・pfs・pfs_ex_top1・hits・venues_better
- C34-SCTP-TRIO30-60：71R／PFS 57.72% 対 GEN:WPLUS:add=3 63.98%／最大払戻除く 32.01% 対 41.28%／的中 46 対 46／未達：races・pfs・pfs_ex_top1・venues_better
- G010-TRIOBOX-n5：71R／PFS 65.14% 対 GEN:WPLUS:add=3 63.98%／最大払戻除く 39.54% 対 41.28%／的中 42 対 46／未達：races・pfs_ex_top1・hits
- G011-MKTP2-blend75：71R／PFS 80.88% 対 GEN:WPLUS:add=3 63.98%／最大払戻除く 62.64% 対 41.28%／的中 34 対 46／未達：races・hits
- G012-TRIOBOX-n4：36R／PFS 42.31% 対 GEN:WPLUS:add=3 39.91%／最大払戻除く 21.57% 対 25.2%／的中 19 対 25／未達：races・pfs_ex_top1・hits・venues_better
- G013-P2PLUS-add2：36R／PFS 27.88% 対 GEN:WPLUS:add=3 39.91%／最大払戻除く 22.8% 対 25.2%／的中 21 対 25／未達：races・pfs・pfs_ex_top1・hits・venues_better・no_venue_much_worse

### 自動で作った改善案

- 新規登録：G014-WAXTRIO-n5（GEN:WAXTRIO:n=5）← 反省 P1:HIT_BUT_LOSS（22件・94,520円）、2026-12-02 から比較
- 新規登録：G015-KRSCAP-mode1-t175（GEN:KRSCAP:mode=1:t=175）← KRS 較正測定 2026-11-30.json（T=1.75、試験の対数損失 2.3152→2.0514）、2026-12-02 から比較
- 比較中の自動案：6／6（G010-TRIOBOX-n5・G011-MKTP2-blend75・G012-TRIOBOX-n4・G013-P2PLUS-add2・G014-WAXTRIO-n5・G015-KRSCAP-mode1-t175）
## 自動の改善採否（承認不要・Owner 2026-11-28）

- 点数を減らす系列：変更なし
  - B2_GAP_HALF：115R・PFS 43.42%（配信 45.16%）
  - B4_ANY_HALF：115R・PFS 44.12%（配信 45.16%）
  - B5_ALL20：115R・PFS 35.85%（配信 45.16%）
  - B6_ALL30：115R・PFS 37.43%（配信 45.16%）
- KRS の入力：変更なし
  - HOLD15：109R・対数損失 2.1693（正式 2.1588）
- 直前の再予想（Rev2）：変更なし
  - 同じ32R：Rev1 PFS 40.6%（最大払戻除く 24.02%）／Rev2 PFS 41.62%（25.08%）
### 競馬場ごとの改善（全レース個別の反省から・承認不要）

- 金沢：23R 計測中
- 水沢：24R 計測中
- OHI：24R 計測中
- 新しい場別の改善案：V008-KNZ-WAXTRIO-n4
- 新しい場別の改善案：V009-MIZ-CORE-n4
- 新しい場別の改善案：V010-OHI-WPLUS-add3
