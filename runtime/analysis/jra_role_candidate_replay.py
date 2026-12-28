"""Single-factor role candidate replay on settled JRA races (NON-PRODUCTION, known-result replay).

Each candidate changes ONE role decision on top of the frozen FINAL, then rebuilds
tickets with the Production MEC (build_mec_plan) and settles them with the
Production settle_final at official JRA payouts. Static ranking, indices, AKI
rules, MEC and capital code are untouched. Results are regression evidence only,
never forward OOS, and never alter a signed FINAL.

Candidates
- W_PLUS_STATIC2: when the formal W set has exactly one head, add the Static rank-2
  runner to W as PROTECTED (REVIEW). Tests the single-axis width limit.
- P2_KRS_HEAD_LOCAL: for every formal W head, add the most frequent KRS exacta
  second for that head (if not already a P2) as PROTECTED P2. Tests head-local P2.
- W_PLUS_MARKET1 / W_PLUS_MARKET_TOP3 (LOCAL C18/C19 port, 2026-11-20): add the official
  pre-cutoff market favourite (or favourites 1-3) missing from W. Market facts come only from
  the request's signed JRA official market observation captured before prediction_cutoff.
- W_PLUS_STATIC_SAME_COUNT_CONTROL (LOCAL C20): add as many runners as W_PLUS_MARKET_TOP3
  would, chosen by Static rank instead of the market, so width and signal are separable.
- P3_MARKET_TOP5 / P3_STATIC_SAME_COUNT_CONTROL (Owner 2026-11-21 18:58, 11/21 review P1): the
  third-placed runner sat at Static rank >= 8 in 10 of 15 settled races. Add the pre-cutoff market
  top-5 runners missing from P3 as PROTECTED thirds under every existing pair; the control adds the
  same number by Static rank.
- P2_MARKET_TOP3 / P2_STATIC_SAME_COUNT_CONTROL (11/21 review, ChatGPT cross-check: FKS P2 was the
  first failure in 4 of 6 races with the winner already in W): add the pre-cutoff market top-3 runners
  missing from P2 as PROTECTED seconds under every W head; the control adds the same number by Static rank.
- SKIP_HEAVY_GOING (11/21 review P2: 福島 0/6 on 稍重〜重): no bet when the signed pre-cutoff official
  going for the race is 重 or 不良. Selection only; tickets otherwise unchanged.
- DROP_TRIFECTA (11/22 review P1, ticket shape): keep the frozen Production EXACTA and TRIO tickets
  and drop every TRIFECTA ticket (no MEC rebuild). Forward 11/21-22: TRIFECTA 32,400 yen -> 0 while
  EXACTA returned 97%. Races whose tickets are all TRIFECTA become no-bet.
- CAP30 (11/22 review P0-04, ticket count): races with more than 30 Production tickets keep 30
  (CORE tier first, then Production order); fewer points at the same role sets, no MEC rebuild.
- W_PLUS_STATIC2_SAME_BUDGET (11/23 review P0-01, Owner approval 2026-11-23): W_PLUS_STATIC2, then the
  rebuilt MEC tickets are cut back to the Production ticket count (CORE tier first, then MEC order),
  so a wider W is compared at the same number of points. 11/23 diagnosis: the formal W set always equals
  the Static (ZAI_WIN) top-N and BASE mode keeps one head (normalized gap <= 0.35); the Static top-3
  winners left out of W were width losses, not a different ordering.
- EXACTA_ONLY (11/22 review P1, ticket shape): keep only the frozen Production EXACTA tickets (drop TRIFECTA
  and TRIO, no MEC rebuild). Separates "TRIFECTA is the drag" from "the whole trio/trifecta layer is".
- DRIVE01 (Drive 精読 2026-11-22, 中央フォルダ 07_攻略・情報源; recorded challengers, NON-PRODUCTION):
  P3_SHORTEN_SPRINT_FRONT (q552 短距離戦・高配当捕捉資料): today <= 1400m, last run >= 1600m, no
  recent run <= 1400m, and a last-run corner position within the first half of the field -> add to P3.
  P3_FIRST_DIRT_BIG_OUTER_FRONT (q554 複勝軸選定と穴馬激走パターン): dirt today, every recent run on
  turf, declared body weight >= 460kg, horse_no in the outer half, and some recent first-corner position
  within the first 40% of the field -> add to P3.
  W_WIND8_MARKET_TOP3 (q565 風の強い日の競馬): pre-cutoff JMA wind >= 8.0 m/s -> add the market top-3
  missing from W (no single-favourite axis on windy days).
  Each has a same-count control (P3 by market order / W by Static rank) in the same firing races.
  Race-card facts come only from the signed request snapshot frozen at or before prediction_cutoff.
- DRIVE04 (Drive 精読 J1 2026-11-30, 「危険な1番人気の見抜き方」): W_FAV_CHANGES3_ADD_MKT2 adds the market 2nd as
  W head when the favourite has >= 3 condition changes vs its last run (distance, surface, rider, rest,
  weight, venue); same-count Static control; SKIP_TOP3_ALL_CHANGES2 skips when each of the top-3 has >= 2.
- DRIVE05 (Drive 精読 J1 2026-11-30, 現級善戦止まり): NO_HEAD_CLASS_STUCK drops Production EXACTA/TRIFECTA
  tickets headed by a runner with >= 2 seconds/thirds and no win in today's class (recent runs on the card);
  TRIO kept, no MEC rebuild. Same-count control drops the same number of EXACTA/TRIFECTA tickets headed by others.
- DRIVE06 (Drive 精読 J1 2026-11-30, 中京条項 v2.2 同条件2走目・前走の代表性): W_SECOND_SAME_COND adds as W head
  the best-Static runner whose last run was a condition change (surface or >= 400m vs the run before), whose
  today matches that last run (same surface, <= 200m) and who showed aptitude there (top-3 or <= 0.5s);
  P2_CONDITION_RETURN adds to P2 runners whose last run was off-condition (other surface or >= 400m) and
  beaten (6th+ or >= 1.0s) but who have a top-3 under today's condition. Same-count Static controls.
- DRIVE13 (中央版 Drive 精読 2026-12-05, 12/05 全36R 個別反省): W_PLUS_KRS_SSRW_TOP adds the frozen KRS SSR-W top
  runner missing from W as a W head; W_PLUS_KRS_STATIC_SAME_COUNT_CONTROL adds the best-Static runner missing from W.
- DRIVE07 (Drive 精読 J1 2026-11-30, 札幌条項 v2.2 Core Pair Lock Guard, 全場共通): when every Production ticket
  contains the same two runners, CORE_PAIR_LOCK_RELIEF replaces the k = ceil(n/5) lowest-priority tickets
  (non-CORE first, last first) with 100-yen TRIO tickets of the best-Static runners outside the locked pair
  (the "core both fail" scenario); the same-count control replaces the same tickets with TRIO tickets that keep
  the better-Static pair member plus two outsiders. Same ticket count and investment, no MEC rebuild.
- DRIVE08 (Drive 精読 J1 2026-11-30, TRIO_INDEPENDENT_SET): the Production TRIO tickets (m of them) are re-pointed to the
  m best 3-runner sets of the frozen ZAI_PLACE top-k (k >= 5, combinations ordered by rank sum), independent of W/Pair;
  the same-count control re-points them to the same shape from the Static ranking. EXACTA/TRIFECTA and stakes kept,
  fires only when the ZAI_PLACE set differs from the Production TRIO set.
- DRIVE09 (Drive 精読 J1 2026-11-30, TRIO_PLACE_AXIS): when the best-ZAI_PLACE runner among the DCR-eligible
  (dcr_score >= field median) is not a live W, the Production TRIO tickets (m) are re-pointed to that runner as a
  1-axis TRIO with the m best partner pairs (Static order, pairs by rank sum); the same-count control uses the
  ZAI_WIN top runner as the axis with the same partner rule. EXACTA/TRIFECTA and stakes kept, no MEC rebuild.
- DRIVE10 (Drive 精読 J1 2026-11-30, TRIO_TWO_AXIS_VS_PILLAR): when every Production TRIO ticket (m >= 2) fixes the
  same two runners A/B and A/B share the pace load (same field tertile of PRI), the m TRIO tickets are re-pointed to the
  two-pillar split (ceil(m/2) tickets A-axis without B, the rest B-axis without A); the same-count control rebuilds the
  same two-axis-fixed shape (A+B + the m best partners in Static order). EXACTA/TRIFECTA and stakes kept.
- DRIVE11 (Drive 精読 J1 2026-11-30, XDI_TSL_ALLDROP_P3): XDI-JRA re-audit. Runners the frozen supplemental pack rates
  TSL ◎/○ (external_index_support VERY_STRONG/STRONG; legacy expert_support if the pack still has it) but which hold no
  live W/P2/P3 role are kept as P3 (PROTECTED thirds under every pair); the same-count control keeps as many role-less
  runners by official pre-cutoff market order. Pack sources must be available before prediction_cutoff.
- DRIVE14 (Drive 精読 J2 2026-12-07, 未検証の主張3件、全場): SHORTEN400_FRONT_P3 (>= 400m 短縮かつ前走の最初の通過順が
  頭数の半分以内), DIRT_GOING_ROTATION_P3 (ダート・発走前公式馬場 良→短縮/同距離、重/不良→延長かつ前走前目),
  RIDER_SWITCH_AFTER_BACK_P3 (前走の最終コーナーが後ろ 1/3 または 10着以下で今回乗り替わり)。該当の P3 外を Static 上位から
  最大2頭 P3 に残し、対照は該当しない P3 外を発走前市場順に同数。
- DRIVE15 (Drive 精読 J2 2026-12-07, 未検証の主張2件、全場): WIND6_HEAVY_Q1_P3 (発走前 JMA 風速 >= 6m/s でレース内の
  当日馬体重上位25%。直線の向きは runtime に無いので見ない), FIRST1000_SPRINT_FRONT_P3 (初の1000m で近走 1200〜1400m の
  最初の通過順2番手以内)。該当の P3 外を Static 上位から最大2頭 P3 に残し、対照は該当しない P3 外を発走前市場順に同数。
- DRIVE16 (Drive 精読 J2 2026-12-07, 未検証の主張2件、全場): KANSAI_RAID_P3 (栗東所属で今回が関東の場、前走が関西の場で
  2〜5着), YOUNG_WEIGHT_GROWTH_P3 (3歳以下で当日体重が近走の最大を上回り、前走比 0〜+12kg＝成長増を CAUTION にしない)。
  該当の P3 外を Static 上位から最大2頭 P3 に残し、対照は該当しない P3 外を発走前市場順に同数。
- DRIVE17 (Drive 精読 J2 2026-12-07, 未検証の主張2件、全場): LOAD_DIST_LIGHT_P3 (ハンデ・別定で斤量差を距離換算
  〔平均との差 kg × 距離/1600〕して 2.0 馬身以上軽い), SECOND_UP_P3 (休み明け2戦目：前走が70日以上の間隔明け・今回まで
  42日以内・前走4〜9着で0.6秒差以内)。該当の P3 外を Static 上位から最大2頭 P3 に残し、対照は該当しない P3 外を
  発走前市場順に同数。
- DRIVE18 (Drive 精読 J2 2026-12-07, 未検証の主張1件、全場): TIER_DROP_P3 (前走の場の格〔京都・阪神＞東京・中山・中京・小倉
  ＞福島・新潟、札幌・函館は格なし〕が今回より上で、前走の格〔クラス〕が今回以上、前走2〜5着かつ勝ち馬との差0.5秒以内＝
  強い相手に善戦)。該当の P3 外を Static 上位から最大2頭 P3 に残し、対照は該当しない P3 外を発走前市場順に同数。
- DRIVE19 (Drive 精読 J2 2026-12-07, 未検証の主張1件、全場、7〜9月のみ発火): SUMMER_LIGHT_FILLY_P3 (夏〔7〜9月〕の芝で
  牝馬かつ当日馬体重 450kg 以下、直近の3着以内の走の馬体重から −10kg を下回っていない)。該当の P3 外を Static 上位から
  最大2頭 P3 に残し、対照は該当しない P3 外を発走前市場順に同数。
- DRIVE20 (Drive 精読 J2 2026-12-07, 未検証の主張1件、全場): DEBUT_SPRINT_EXTEND_P3 (2戦目の馬で、初戦が 1400m 以下で
  6着以下、今回が初戦より 200m 以上の延長。父の距離の中央値は凍結出馬表に無いので見ない ADAPT)。該当の P3 外を Static
  上位から最大2頭 P3 に残し、対照は該当しない P3 外を発走前市場順に同数。
- DRIVE21 (Drive 精読 J2 2026-12-08, 未検証の主張1件、全場): FRONT_HELD_COLLAPSE_P3 (前走が『前崩れ』のレース〔発走前に凍結
  済みの他の出馬表の近走から同じ前走の馬を集め、3着以内の馬が2頭以上見え、その全員が最終コーナーで頭数の半分より後ろ〕で、
  当該馬は最終コーナー 頭数の 40% 以内にいて6着以内に踏ん張った)。該当の P3 外を Static 上位から最大2頭 P3 に残し、対照は
  該当しない P3 外を発走前市場順に同数。
- DRIVE22 (Drive 精読 J2 2026-12-08, 未検証の主張1件、全場): FIRST_DIRT_UPPER_TURF_P3 (今回がダートの 2勝クラス以上で、
  近走がすべて芝、前走のクラスが今回以上＝芝の上位クラスからの初ダート。初ダートの不確実性で減点しない ADAPT)。該当の P3 外を
  Static 上位から最大2頭 P3 に残し、対照は該当しない P3 外を発走前市場順に同数。
- DRIVE23 (Drive 精読 J2 2026-12-08, 未検証の主張1件、全場): BLINKER_FIRST_P3 (今回の公式出馬表でブリンカー着用の申告があり、
  前走〔recent_runs[0] と日付・場が一致する、発走前に凍結済みの出馬表〕では申告が無く、保存済みの出馬表でこの馬の着用申告を
  見たことが無い＝観測できる範囲の初ブリンカー)。該当の P3 外を Static 上位から最大2頭 P3 に残し、対照は該当しない P3 外を
  発走前市場順に同数。jra_feature_challenger の BLINKER（着用申告すべて）とは別案で、初回だけを見る。
- DRIVE24 (Drive 精読 J2 2026-12-08, 資料内の主張1件・未検証、全場): FIRST_LONG_LAYOFF_P3 (今回が 180日以上の休養明けで、
  見える近走の間隔はすべて 180日未満＝観測できる範囲で初の長期休養明け。未経験条件は UNKNOWN で中立とし CAUTION にしない、を
  役割版に読み替える ADAPT)。該当の P3 外を Static 上位から最大2頭 P3 に残し、対照は該当しない P3 外を発走前市場順に同数。
- DRIVE25 (Drive 精読 J2 2026-12-08, 資料内の主張1件・未検証、全場): FIRST_COURSE_P3 (今回の場×芝ダの組み合わせを、見える
  近走〔2走以上〕で一度も走っていない＝観測できる範囲で初コース。未経験条件は UNKNOWN で中立とし CAUTION にしない、を役割版に
  読み替える ADAPT)。該当の P3 外を Static 上位から最大2頭 P3 に残し、対照は該当しない P3 外を発走前市場順に同数。
- DRIVE26 (Drive 精読 J1 2026-12-14, 04_結果・検証・PFS の 10/24 東京1R 精読所見 n190・未検証、全場): SOLO_W_HIGH_ASI_STATIC2
  (正式 W が1頭かつ static_prediction.aki_jra_v21.axes.ASI >= 75 のとき Static 2位を W に PROTECTED で追加) と
  SOLO_W_HIGH_ASI_MARKET_CONTROL (同じレースで W 外・Static2位以外の発走前市場上位1頭を W に追加)。W_PLUS_STATIC2 の部分集合.
- DRIVE27 (Drive 精読 J1 2026-12-14, 04_結果・検証・PFS の 10/28 RESULT Acceptance 所見 n175・未検証、全場):
  ROLE_FORMATION_2X3X4 (券面だけを W 上位2頭×P2 上位3頭の馬単と W×P2×P3 上位4頭の三連単フォーメーションに置き換え、
  30点超は見送り) と PROD_PROPORTIONAL_SAME_COUNT_CONTROL (同じレースで本番券面を券種別の構成比を保って同じ点数に縮小)。
- DRIVE28 (Drive 精読 J1 2026-12-14, JRA_20261101_改修結果監査 所見 n173・未検証、全場): W2_STATIC_TOP3_FILL
  (正式 W がちょうど2頭のとき、Static 上位3頭のうち W 外の最上位1頭を W に PROTECTED で追加。単独W は既存 W_PLUS_STATIC2 が担う)
  と W2_STATIC_TOP3_MARKET_CONTROL (同じレースで W 外・追加馬以外の発走前市場最上位1頭を W に追加)。
- DRIVE29 (Drive 精読 J1 2026-12-14, 中京競馬攻略条項 v2.2 の所見 n139・未検証、全場): LOWPAY_STRUCT_HALF_WIDTH
  (少頭数〔発走前の公式出走頭数<=10〕か人気集中〔単勝1番人気<=2.0倍〕の低配当構造で、本番券面を券種比・CORE 優先・元の賭金のまま
  半分の点数に縮小) と NONLOWPAY_HALF_WIDTH_CONTROL (同じ縮小規則を低配当構造でないレースに当てる。差の差で『低配当構造だけ幅が過大か』を見る)。
- DRIVE30 (Drive 精読 J1 2026-12-14, MEC_Optimization_Phase1 の所見 n172・未検証、全場): CORE_ONLY_DROP_PROTECTION
  (本番券面から MEC の PROTECTION 層を外し CORE 層だけにする。中央本番に TAIL 層は無いので『Tail の限界効率』を最外層 PROTECTION の
  限界 PFS として測る ADAPT) と CORE_DROP_SAME_COUNT_CONTROL (同じレースで PROTECTION は残し、CORE 層の末尾から同じ点数を外す)。
- DRIVE31 (Drive 精読 J1 2026-12-14, MEC_Optimization_Phase1 の所見 n171・未検証、全場): STRUCT_BET_ALLOCATION
  (凍結 AKI の軸判定で券種配分を変える。単一軸〔axis_candidate_rule が SINGLE_AXIS_CANDIDATE / SINGLE_AXIS_WITH_FAILURE_REVIEW かつ
  正式 W が1頭〕は馬単 W→P2 上位3＋三連単 W→P2 上位2→P3 上位3、二本柱〔TWO_PILLARS_OR_ROLE_DIVERSITY〕は三連複 2頭軸
  〔W の Static 最上位と W∪P2 の次点〕−P3 上位4。券面だけ置き換え、各100円) と STRUCT_PROD_SAME_COUNT_CONTROL (同じレースで本番券面を
  券種比・CORE 優先のまま候補と同じ点数に縮小)。
- DRIVE32 (Drive 精読 J1 2026-12-14, Astra 独立監査 R2-12/§9.6 n204 と v2.7 監査 §5.2/G4 n206・監査項目): AUTHORITY_NONINTERFERENCE
  is not a betting arm. authority_noninterference(final) hashes the whole signed FINAL (sorted-key JSON SHA-256) with the
  candidates OFF, runs every candidate the way run()/freeze_forward() do (each on its own deepcopy), hashes the FINAL again
  (ON) and once more (OFF twice = determinism control), and runs every arm a second time to compare the arm outputs.
  Any FINAL hash change is AUTHORITY_LEAKAGE (named arms); differing arm outputs are NONDETERMINISTIC. freeze_forward
  records the result in each pre_result.json; audit_dates() summarises it over stored FINALs. Production is never written.
- DRIVE33 (Drive 精読 J1 2026-12-15, PFS Rev.7 §30 No-Bet Review n178 と 10/25 Execution Acceptance の PAPER 機会費用 n184):
  NOBET_COUNTERFACTUAL_REVIEW is not a betting arm. For every FINAL without tickets (PAPER / NO-BET) the frozen roles are
  run through build_mec_plan once more (no budget gate) and the virtual tickets are settled after the result, then the
  race is put in one of the §30 classes (ADAPT): EXECUTION_BLOCK (no live W / MEC refused), PREDICTION_CORRECT_BUDGET_
  INCOMPATIBLE or CAPITAL_ABSTENTION (capital gate, roles right / wrong), OPPORTUNITY_LOSS (virtual payout > virtual
  investment), PREDICTION_WEAK (winner outside W) and APPROPRIATE_LOSS_AVOIDANCE (the rest). NOBET_PURCHASED_SAME_COUNT_
  CONTROL settles the same rebuilt MEC tickets on the same number of purchased races of the same dates (sha256(race_id)
  order). freeze_forward stores the virtual tickets of no-bet FINALs before the post (pre_result.json nobet_virtual).
  Production, the no-bet gates and the budget are never changed.
- DRIVE34 (Drive 精読 J1 2026-12-15, PFS Rev.7 の Pair-conditioned Third 欠落 n176 と v2.7-CANDIDATE 第27条 n229・未検証、全場):
  P3_HOLD_TRIFECTA (三連単だけ: 1着 = 正式 W の Static 最上位、2着 = その頭の head-local P2 上位2頭〔pair_dispositions の
  PURCHASE/PROTECT を Static 順、足りなければ正式 P2 の Static 順〕、3着 = 正式 P3 の Static 上位4頭〔頭・2着を除く〕を
  third_dispositions の pair-local 除外をかけず全保持。最大 1x2x4 = 8点、各100円、券面だけ置き換え) と STATIC_ORDER_TRIFECTA_
  SAME_COUNT_CONTROL (役割を見ず Static 順位だけ: 1着 1位、2着 2・3位、3着 2〜6位〔頭・2着を除く〕を同じ順で候補と同じ点数に切る).
  drive34_pair_local_drop(f) は候補の三連単のうち本番の third_dispositions に PURCHASE/PROTECT で無い組がある (= pair-local で
  落ちた Global P3 を拾った) レースを PAIR_LOCAL_DROP の層として示す (評価時の層分け用、発火条件ではない).
- DRIVE35 (Drive 精読 J1 2026-12-15, 04_結果・検証・PFS の W=P2 単頭重複 n198・資料内の所見で未検証、全場):
  WP2_DUP_P3_SECONDS (正式 P2 に正式 W 以外の馬が居ない〔W=P2 重複〕レースで、頭 = 正式 W の Static 最上位、2着候補 = 正式 P3 の
  Static 上位2頭〔頭を除く〕a・b: 馬単 h>a・h>b と三連単 h>a>b・h>b>a の4点、各100円、券面だけ置き換え) と
  MARKET_TOP3_SAME_SHAPE_CONTROL (発走前の人気順 1番人気を頭、2・3番人気を a・b にした同じ形の4点)。本番券面のあるレースは
  CANDIDATES の2アーム、券面の無い FINAL (PAPER / NO-BET) は freeze_forward が pre_result.json の drive35_nobet に同じ2案を凍結し、
  drive35_review(dates) / evaluate_drive35_forward() が本番券面の有無で層を分けて精算する。本番・閾値は変えない.
- DRIVE36 (Drive 精読 J1 2026-12-15, Astra_Family 独立監査 R2 §11.3/R2-15 n201・資料内の所見で未検証、全場):
  P3_ROLE_CLOSURE (正式 P3〔CORE/PROTECTED/CONDITIONAL〕のうち、生きている組〔PURCHASE/PROTECT〕の下でどの3着処分にも
  入っていない＝Role→Pair/Third で終端されなかった馬を、全ての生きている組の下に PROTECTED 3着として補い MEC で組み直す) と
  P3_CLOSURE_STATIC_SAME_COUNT_CONTROL (同じレースで、正式 P3 にも終端済み3着にも居ない馬を Static 順に同じ頭数だけ同じ形で補う)。
  p3_termination(f) が期待（正式 P3）→終端（3着処分）の数を返し、drive36_review(dates) が終端率と2アームの参考精算を出す.
- DRIVE37 (Drive 精読 J1 2026-12-15, 10/25 Protection 系3対照 n189・資料内の所見で未検証、全場):
  PROTECTION_FIRST (本番と同じ点数 n・各100円で、正式の生きている組〔PURCHASE/PROTECT〕と組ごとの生きている3着から作る券の
  候補集合を、馬単 頭>2着 → 三連複 → 三連単 の順に並べて先頭 n 点を取る＝保護券を先に確保し残りを三連単へ) と
  TRIFECTA_FIRST_SAME_POOL_CONTROL (同じ候補集合・同じ n 点を 三連単 → 三連複 → 馬単 の順で取る)。候補集合が n 点より
  多いレースだけ発火。drive37_review(dates) が参考精算を出す。本番・閾値は変えない.
- DRIVE38 (Drive 精読 J1 2026-12-15, 中央アーカイブ §6.2 Head-local P2 の条件付き再順位 n202・資料内の指摘で未検証、全場):
  HEAD_LOCAL_P2_RERANK (正式 W〔CORE/PROTECTED〕の頭ごとに、本番の生きている組〔PURCHASE/PROTECT〕の数と2の小さい方 k を幅として、
  正式 P2 の生きている馬を KRS top_exacta_occurrence のその頭の条件付き順〔出現順、無い馬は Static 順で後ろ〕で上位 k 頭 →
  馬単 頭>2着 各100円) と GLOBAL_P2_COPY_SAME_COUNT_CONTROL (同じ頭・同じ k で、正式 P2 を Static の全体順のまま上位 k 頭)。
  どの頭でも2着集合が同じレースは発火しない。drive38_review(dates) が参考精算と、勝ち頭の下での2着捕捉を出す。本番・閾値は変えない.
- DRIVE39 (Drive 精読 J1 2026-12-15, Astra Rev2 PredictionUtility 監査 §9『KRS の価値は KRS を見る案と見ない案を同じ情報・予算で
  比べなければ測れない』n212・資料内の指摘で未検証、全場): 共通 Exact 継続 shadow（common_exact_continuity_shadow.py）と同じ候補
  〔本番の生きている組 PURCHASE/PROTECT/MATERIAL × 正式 P3、硬い除外と本番の三連単は除く〕から、KRS_TOP5_CONTINUITY
  (KRS top_trifecta_occurrence の順位 5 以内の候補、shadow の KRS_TOP5 と同じ定義) と STATIC_SAME_COUNT_CONTINUITY_CONTROL
  (同じ候補から KRS を見ずに同じ件数を Static 順〔頭・2着・3着の Static 位置の合計、同点は3着→頭→2着の順〕で選ぶ) を三連単 各100円。
  件数0・集合が同じレースは発火しない。drive39_review(dates) が参考精算を出す。本番・閾値は変えない.
- DRIVE40 (Drive 精読 J1 2026-12-16, 中央版 v2.5 完全統合改定追補 第471条 Core Horse Column Coverage『◎/Strong-W は1着固定を
  意味せず、Core 馬の Third=0 を固定規則にしない』n223・資料内の規定で未検証、全場): 本番の三連単に正式 W（CORE の Static 最上位）が
  3着の券が1枚も無いレースで、正式 P2 の生きている馬（W 以外）の Static 上位2頭 a・b について CORE_W_THIRD_COVERAGE
  (a>b>W と b>a>W の三連単 各100円) と STATIC_P3_THIRD_SAME_PAIR_CONTROL (同じ a・b の両向きで、3着を W 以外・a・b 以外の
  正式 P3 の Static 最上位にする、各100円)。drive40_review(dates) が参考精算と W の着順分布を出す。本番・閾値は変えない.
- DRIVE41 (Drive 精読 2026-12-19, 引継ぎ_JRA開催日の反省_20261219 H-WWIDTH-HEAD, n376, 全場): 採用済みの W 幅
  (w_width_adoption APPLIED) で加えた2頭目の頭の券面〔馬単・三連単の1着〕が切り詰めで0点になったレースだけ。
  W_WIDTH_HEAD_FLOOR1 は本番券面のうち切り詰め順で最後の1点を、加えた馬を頭にした馬単1点に替える。
  W_WIDTH_HEAD_FLOOR1_STATIC_NEXT_CONTROL は同じ1点を、W に居ない Static 最上位を頭にした馬単1点に替える。
  点数・金額は本番と同じ。drive41_review(dates) が参考精算を出す。本番・閾値は変えない.
- DRIVE42 (Drive 精読 2026-12-20, 中央競馬_20261220_全36R反省 P1/P2, n394, 全場): 同じ W 幅で、旧方式の券面にあった三連複が
  切り詰めで落ちたレースだけ。W_WIDTH_TRIO_HOLD は落ちた三連複 k 点を戻し、加えた馬の頭ではない馬単・三連単の末尾 k 点を外す。
  W_WIDTH_TRIO_HOLD_STATIC_NEXT_CONTROL は同じ k 点を外し、旧方式にも本番にも無い Static 上位の三連複 k 点を入れる。
  点数・金額は本番と同じ。drive42_review(dates) が参考精算を出す。本番・閾値は変えない.
- DRIVE44 (地方/ばんえい Drive 精読タスク J2, 2026-12-23, KMI_Astra63_WORLD016 DRC16 由来 n375・中央では未計測、全場):
  FORM_FRESH_P3 (凍結出馬表の近走〔着順のある直近5走、今回より前〕の (頭数−着順)/(頭数−1) を、地方 B3 FORMAGE と同じ
  重み 0.30/0.25/0.20/0.15/0.10 で平均した値と、その重みに 2^(−経過日数/180) を掛けた平均の差が +0.03 を超える＝
  良い走りが新しい馬 (UP) を、P3 外から Static 上位で最大2頭 P3 に残す) と FORM_FRESH_MARKET_CONTROL (UP でない P3 外の馬を
  発走前の公式市場順に同数)。地方の追試は減衰で下がる馬 (DN) の3着内 A/E 0.897 で、中央ではその鏡 (UP を残す) を測る (ADAPT)。
  form_age_shift_jra(ctx, runner, race_day) が差を返す。本番・閾値は変えない.
- DRIVE12 (Drive 精読 J3 中京 2026-12-03, CHK_DIRT_GATE_P3): 中京 (CHK) only. On dirt 1200/1800/1900 the inner quarter of
  the field (by horse_no), on dirt 1400 (turf start) the outer quarter: up to 2 role-less band runners (best Static) kept as
  P3; the market control keeps the same count of role-less runners outside the band by pre-cutoff market order.
"""
import argparse, copy, glob, itertools, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / 'runtime'), str(ROOT / 'runtime/jra_source_runtime'), str(ROOT / 'runtime/analysis')]
from minimum_efficient_coverage import build_mec_plan  # noqa: E402
from jra_production_postresult import settle_final  # noqa: E402

LIVE = ('CORE', 'PROTECTED')


def _live(f, col):
    return [str(x['runner_id']) for x in f['role_registry'] if x['column'] == col and x['status'] in LIVE]


def _promote(f, col, rid, tag):
    for x in f['role_registry']:
        if x['column'] == col and str(x['runner_id']) == str(rid):
            if x['status'] in LIVE:
                return False
            x.update(status='PROTECTED', review_mode='REVIEW', reason=f'SHADOW_CANDIDATE:{tag}')
            return True
    return False


def _mirror_pairs(f, new_head=None, new_second=None, tag=''):
    """Give an added head/second the same pair/third structure as the formal roles.

    Production AKI derives these from compiled pair facts that the FINAL does not
    store, so the replay marks them PROTECT with reason SHADOW_MIRRORED_STRUCTURE
    (no registered pair evidence evaluated)."""
    W, P2, P3 = _live(f, 'W'), _live(f, 'P2'), _live(f, 'P3')
    pairs, thirds = f.setdefault('pair_dispositions', []), f.setdefault('third_dispositions', [])
    have = {(str(x['head']), str(x['second'])) for x in pairs}
    added = []
    for h in W:
        for s in P2:
            if h == s or (h, s) in have or (new_head and h != new_head and s != new_second and new_second is None) :
                continue
            if new_head and h != new_head:
                continue
            if new_second and s != new_second:
                continue
            pairs.append({'head': h, 'second': s, 'status': 'PROTECT', 'reason': 'SHADOW_MIRRORED_STRUCTURE:' + tag,
                          'rule_matches': []})
            added.append((h, s))
    for h, s in added:
        for t in P3:
            if t not in {h, s}:
                thirds.append({'head': h, 'second': s, 'third': t, 'status': 'PROTECT',
                               'reason': 'SHADOW_MIRRORED_STRUCTURE:' + tag, 'rule_matches': []})
    if new_head and new_head not in [str(x) for x in f.get('purchased_heads') or []]:
        f['purchased_heads'] = list(f.get('purchased_heads') or []) + [new_head]


def w_plus_static2(f):
    W = _live(f, 'W')
    rank = [str(r) for r in f['static_prediction']['ranking']]
    if len(W) != 1 or len(rank) < 2:
        return False
    nxt = next((r for r in rank if r not in W), None)
    if not (nxt and _promote(f, 'W', nxt, 'W_PLUS_STATIC2')):
        return False
    _mirror_pairs(f, new_head=nxt, tag='W_PLUS_STATIC2')
    return True


def w_plus_static2_same_budget(f):
    n = len((f.get('final_ticket') or {}).get('tickets') or [])
    if not n or not w_plus_static2(f):
        return False
    f['_post_mec_cap'] = n
    return True


def _post_mec_cap(f, tickets):
    cap = f.get('_post_mec_cap')
    if not cap or len(tickets) <= cap:
        return tickets
    order = sorted(range(len(tickets)), key=lambda i: (tickets[i].get('mec_tier') != 'CORE', i))
    return [tickets[i] for i in sorted(order[:cap])]


def p2_krs_head_local(f):
    occ = (f.get('krs_prediction_utility') or {}).get('top_exacta_occurrence') or []
    changed = False
    P2 = set(_live(f, 'P2'))
    for head in _live(f, 'W'):
        seconds = [str(o['P2']) for o in occ if str(o['W']) == head and str(o['P2']) != head]
        pick = next((s for s in seconds if s not in P2), None)
        if pick and _promote(f, 'P2', pick, 'P2_KRS_HEAD_LOCAL'):
            P2.add(pick); changed = True
            _mirror_pairs(f, new_head=head, new_second=pick, tag='P2_KRS_HEAD_LOCAL')
    return changed


def p2_static_next_control(f):
    """Control for P2_KRS_HEAD_LOCAL: same number of added P2 per head, chosen by Static rank."""
    rank = [str(r) for r in f['static_prediction']['ranking']]
    P2 = set(_live(f, 'P2'))
    changed = False
    for head in _live(f, 'W'):
        pick = next((r for r in rank if r != head and r not in P2), None)
        if pick and _promote(f, 'P2', pick, 'P2_STATIC_NEXT_CONTROL'):
            P2.add(pick); changed = True
            _mirror_pairs(f, new_head=head, new_second=pick, tag='P2_STATIC_NEXT_CONTROL')
    return changed


def market_ranking(f, root=ROOT):
    """Official popularity order captured before the prediction cutoff, else None."""
    import datetime as dt
    rq = root / 'runtime/requests' / f"{f['race_id']}-LIVE-R1-FORMAL.json"
    if not rq.exists():
        return None
    m = _load_slim_snapshot(rq).get('jra_official_market_observation') or {}
    try:
        if m.get('status') != 'PASS' or dt.datetime.fromisoformat(m['captured_at']) > dt.datetime.fromisoformat(f['prediction_cutoff']):
            return None
    except (KeyError, TypeError, ValueError):
        return None
    rs = [r for r in m.get('runners') or [] if isinstance(r.get('popularity_rank'), int)]
    return [str(r['runner_id']) for r in sorted(rs, key=lambda r: r['popularity_rank'])] or None


def _add_heads(f, picks, tag):
    added = [r for r in picks if _promote(f, 'W', r, tag)]
    for r in added:
        _mirror_pairs(f, new_head=r, tag=tag)
    return bool(added)


def _market_missing(f, n):
    mk = market_ranking(f)
    return None if mk is None else [r for r in mk[:n] if r not in _live(f, 'W')]


def w_plus_market1(f):
    miss = _market_missing(f, 1)
    return bool(miss) and _add_heads(f, miss, 'W_PLUS_MARKET1')


def w_plus_market_top3(f):
    miss = _market_missing(f, 3)
    return bool(miss) and _add_heads(f, miss, 'W_PLUS_MARKET_TOP3')


def w_plus_static_same_count_control(f):
    miss = _market_missing(f, 3)
    if not miss:
        return False
    W = _live(f, 'W')
    picks = [r for r in (str(x) for x in f['static_prediction']['ranking']) if r not in W][:len(miss)]
    return _add_heads(f, picks, 'W_PLUS_STATIC_SAME_COUNT_CONTROL')


def _add_thirds(f, picks, tag):
    added = [r for r in picks if _promote(f, 'P3', r, tag)]
    if not added:
        return False
    thirds = f.setdefault('third_dispositions', [])
    have = {(str(x['head']), str(x['second']), str(x['third'])) for x in thirds}
    for pr in f.get('pair_dispositions') or []:
        h, s2 = str(pr['head']), str(pr['second'])
        for t in added:
            if t not in (h, s2) and (h, s2, t) not in have:
                thirds.append({'head': h, 'second': s2, 'third': t, 'status': 'PROTECT',
                               'reason': 'SHADOW_CANDIDATE:' + tag, 'rule_matches': []})
    return True


def _p3_market_missing(f, n):
    mk = market_ranking(f)
    if mk is None:
        return None
    taken = set(_live(f, 'P3'))
    return [r for r in mk[:n] if r not in taken]


def p3_market_top5(f):
    miss = _p3_market_missing(f, 5)
    return bool(miss) and _add_thirds(f, miss, 'P3_MARKET_TOP5')


def p3_static_same_count_control(f):
    miss = _p3_market_missing(f, 5)
    if not miss:
        return False
    taken = set(_live(f, 'P3'))
    picks = [r for r in (str(x) for x in f['static_prediction']['ranking']) if r not in taken][:len(miss)]
    return _add_thirds(f, picks, 'P3_STATIC_SAME_COUNT_CONTROL')


def _add_seconds(f, picks, tag):
    added = [r for r in picks if _promote(f, 'P2', r, tag)]
    for r in added:
        for h in _live(f, 'W'):
            if h != r:
                _mirror_pairs(f, new_head=h, new_second=r, tag=tag)
    return bool(added)


def _p2_market_missing(f, n):
    mk = market_ranking(f)
    if mk is None:
        return None
    taken = set(_live(f, 'P2'))
    return [r for r in mk[:n] if r not in taken]


def p2_market_top3(f):
    miss = _p2_market_missing(f, 3)
    return bool(miss) and _add_seconds(f, miss, 'P2_MARKET_TOP3')


def p2_static_same_count_control(f):
    miss = _p2_market_missing(f, 3)
    if not miss:
        return False
    taken = set(_live(f, 'P2'))
    picks = [r for r in (str(x) for x in f['static_prediction']['ranking']) if r not in taken][:len(miss)]
    return _add_seconds(f, picks, 'P2_STATIC_SAME_COUNT_CONTROL')


def official_going(f, root=ROOT):
    """Latest signed JRA official going observed before the prediction cutoff, else None."""
    import datetime as dt
    rq = root / 'runtime/requests' / f"{f['race_id']}-LIVE-R1-FORMAL.json"
    if not rq.exists():
        return None
    obs = (json.loads(rq.read_text()).get('source_snapshot') or {}).get('aki_external_observations') or []
    try:
        cut = dt.datetime.fromisoformat(f['prediction_cutoff'])
        ok = [o for o in obs if o.get('going') and o.get('source_authority') == 'JRA_OFFICIAL'
              and dt.datetime.fromisoformat(o['observed_at']) <= cut]
    except (KeyError, TypeError, ValueError):
        return None
    return max(ok, key=lambda o: o['observed_at'])['going'] if ok else None


def skip_heavy_going(f):
    if official_going(f) not in ('重', '不良'):
        return False
    f['_skip_bet'] = True
    return True


def drop_trifecta(f):
    tk = (f.get('final_ticket') or {}).get('tickets') or []
    if not any(t.get('bet_type') == 'TRIFECTA' for t in tk):
        return False
    f['_drop_bet_types'] = ['TRIFECTA']
    return True


def exacta_only(f):
    tk = (f.get('final_ticket') or {}).get('tickets') or []
    if not any(t.get('bet_type') in ('TRIFECTA', 'TRIO') for t in tk):
        return False
    f['_drop_bet_types'] = ['TRIFECTA', 'TRIO']
    return True


CAP_POINTS = 30


def cap30(f):
    """11/22 review P0-04 (ticket count): keep at most 30 Production tickets, CORE tier first, then the
    Production order; no MEC rebuild, no new tickets. Tests 'fewer points' at the same role sets."""
    tk = (f.get('final_ticket') or {}).get('tickets') or []
    if len(tk) <= CAP_POINTS:
        return False
    f['_cap_tickets'] = CAP_POINTS
    return True


# ---- VENUE_KYO (per-race review 2026-11-29, Owner 2026-11-29 18:50「全レース1つずつ」; recorded challenger,
# profiles/KM_JRA_FORWARD_OOS_PREREG_20270104_VENUE_KYO_W1_EXACTA_FIELD.json). 京都 only.
# runtime/jra_race_reviews/ledger.json: at 京都 the winner was inside W but the 2nd outside P2 in 34 races
# (11/29: 5 of 12). Ticket shape, not ranking: when W has exactly one head, replace every Production ticket
# with W-head 1着固定 EXACTA to every other runner (100 yen each). No MEC rebuild; no other venue fires.
VENUE_KYO_ID = 'KYO'


def kyo_w1_exacta_field(f):
    rid = str(f.get('race_id') or '')
    venue = str(f.get('venue_id') or (rid.split('-')[2] if rid.count('-') >= 3 else ''))
    if venue != VENUE_KYO_ID:
        return False
    W = _live(f, 'W')
    rank = [str(r) for r in (f.get('static_prediction') or {}).get('ranking') or []]
    if len(W) != 1 or len(rank) < 3 or not (f.get('final_ticket') or {}).get('tickets'):
        return False
    h = W[0]
    f['_replace_tickets'] = [{'bet_type': 'EXACTA', 'selection': [int(h), int(s)], 'stake': 100,
                              'orientation': f'{h}>{s}', 'mec_tier': 'CORE',
                              'coverage_ids': [f'ORDERED_PAIR:{h}>{s}'], 'mec_reason': 'VENUE_KYO_W1_EXACTA_FIELD'}
                             for s in rank if s != h]
    return True


def _filtered_tickets(f):
    """Production tickets minus the arm's dropped bet types / beyond the arm's cap (no MEC rebuild)."""
    if f.get('_replace_tickets') is not None:
        tk = f['_replace_tickets']
        return tk, sum(int(t.get('stake', 100)) for t in tk)
    drop = set(f.get('_drop_bet_types') or [])
    tk = [t for t in (f.get('final_ticket') or {}).get('tickets') or [] if t.get('bet_type') not in drop]
    cap = f.get('_cap_tickets')
    if cap:
        order = sorted(range(len(tk)), key=lambda i: (tk[i].get('mec_tier') != 'CORE', i))
        tk = [tk[i] for i in sorted(order[:cap])]
    return tk, sum(int(t.get('stake', 100)) for t in tk)


# ---- DRIVE01 recorded challengers (Drive 精読 2026-11-22) ----
def _dt(x):
    import datetime as dt
    return dt.datetime.fromisoformat(str(x).replace('Z', '+00:00'))


# Only these source_snapshot keys are read by the replay arms. The request files are ~7MB each (mostly `sources`),
# and every arm used to re-parse the whole file for every race (≈20 arms × 3.4GB), which made the replay exceed the
# 20-minute workflow timeout. Parse each file once and keep only the keys used (same values, same cutoff check).
_SNAPSHOT_KEYS = ('source_freeze_at', 'jra_official_race_card_detail', 'jma_weather_evidence',
                  'jra_official_equipment_declarations', 'jra_calendar_race_context', 'jra_official_market_observation')
_SNAPSHOT_CACHE = {}


def _load_slim_snapshot(rq):
    st = rq.stat()
    key = (str(rq), st.st_mtime_ns, st.st_size)
    hit = _SNAPSHOT_CACHE.get(key)
    if hit is None:
        full = json.loads(rq.read_text()).get('source_snapshot') or {}
        hit = {k: full[k] for k in _SNAPSHOT_KEYS if k in full}
        _SNAPSHOT_CACHE[key] = hit
    return hit


def _request_snapshot(f, root=ROOT):
    rq = root / 'runtime/requests' / f"{f['race_id']}-LIVE-R1-FORMAL.json"
    if not rq.exists():
        return None
    ss = _load_slim_snapshot(rq)
    try:
        if _dt(ss['source_freeze_at']) > _dt(f['prediction_cutoff']):
            return None
    except (KeyError, TypeError, ValueError):
        return None
    return ss


def race_card(f, root=ROOT):
    """(race_context, {runner_id: runner}) from the official card frozen before the cutoff, else None."""
    ss = _request_snapshot(f, root)
    card = (ss or {}).get('jra_official_race_card_detail') or {}
    if not card.get('runners'):
        return None
    return card.get('race_context') or {}, {str(r['horse_no']): r for r in card['runners'] if r.get('horse_no') is not None}


def jma_wind(f, root=ROOT):
    """JMA wind speed (m/s) observed at or before the prediction cutoff, else None."""
    ss = _request_snapshot(f, root)
    o = ((ss or {}).get('jma_weather_evidence') or {}).get('observation') or {}
    try:
        if o.get('wind_speed_ms') is None or _dt(o['observed_at_jst']) > _dt(f['prediction_cutoff']):
            return None
    except (KeyError, TypeError, ValueError):
        return None
    return float(o['wind_speed_ms'])


def _field(run):
    return run.get('field_size') or 0


def shorten_sprint_front(ctx, r):
    runs = r.get('recent_runs') or []
    if not runs or not ctx.get('distance_m') or ctx['distance_m'] > 1400:
        return False
    last = runs[0]
    if (last.get('distance_m') or 0) < 1600 or any((x.get('distance_m') or 9999) <= 1400 for x in runs):
        return False
    pp, n = last.get('passing_positions') or [], _field(last)
    return bool(pp and n and min(pp) <= 0.5 * n)


def first_dirt_big_outer_front(ctx, r, field_n):
    runs = r.get('recent_runs') or []
    if ctx.get('surface') != 'ダ' or not runs or any(x.get('surface') != '芝' for x in runs):
        return False
    if (r.get('current_body_weight') or 0) < 460 or not field_n or (r.get('horse_no') or 0) <= field_n / 2:
        return False
    return any((x.get('passing_positions') or [None])[0] is not None and _field(x)
               and x['passing_positions'][0] <= 0.4 * _field(x) for x in runs)


def _drive_p3_picks(f, rule):
    rc = race_card(f)
    if rc is None:
        return None
    ctx, runners = rc
    taken = set(_live(f, 'P3'))
    if rule == 'SHORTEN':
        hits = [k for k, r in runners.items() if shorten_sprint_front(ctx, r)]
    else:
        hits = [k for k, r in runners.items() if first_dirt_big_outer_front(ctx, r, len(runners))]
    return [k for k in sorted(hits, key=int) if k not in taken]


def _p3_same_count_market(f, n, tag):
    order = market_ranking(f) or [str(x) for x in f['static_prediction']['ranking']]
    taken = set(_live(f, 'P3'))
    return _add_thirds(f, [r for r in order if r not in taken][:n], tag)


def p3_shorten_sprint_front(f):
    picks = _drive_p3_picks(f, 'SHORTEN')
    return bool(picks) and _add_thirds(f, picks, 'P3_SHORTEN_SPRINT_FRONT')


def p3_shorten_same_count_control(f):
    picks = _drive_p3_picks(f, 'SHORTEN')
    return bool(picks) and _p3_same_count_market(f, len(picks), 'P3_SHORTEN_SAME_COUNT_CONTROL')


def p3_first_dirt_big_outer_front(f):
    picks = _drive_p3_picks(f, 'FIRST_DIRT')
    return bool(picks) and _add_thirds(f, picks, 'P3_FIRST_DIRT_BIG_OUTER_FRONT')


def p3_first_dirt_same_count_control(f):
    picks = _drive_p3_picks(f, 'FIRST_DIRT')
    return bool(picks) and _p3_same_count_market(f, len(picks), 'P3_FIRST_DIRT_SAME_COUNT_CONTROL')


WIND_MS = 8.0


def w_wind8_market_top3(f):
    w = jma_wind(f)
    if w is None or w < WIND_MS:
        return False
    miss = _market_missing(f, 3)
    return bool(miss) and _add_heads(f, miss, 'W_WIND8_MARKET_TOP3')


def w_wind8_static_same_count_control(f):
    w = jma_wind(f)
    if w is None or w < WIND_MS:
        return False
    miss = _market_missing(f, 3)
    if not miss:
        return False
    W = _live(f, 'W')
    picks = [r for r in (str(x) for x in f['static_prediction']['ranking']) if r not in W][:len(miss)]
    return _add_heads(f, picks, 'W_WIND8_STATIC_SAME_COUNT_CONTROL')


CANDIDATES = {'W_PLUS_STATIC2': w_plus_static2, 'P2_KRS_HEAD_LOCAL': p2_krs_head_local,
              'P2_STATIC_NEXT_CONTROL': p2_static_next_control, 'W_PLUS_MARKET1': w_plus_market1,
              'W_PLUS_MARKET_TOP3': w_plus_market_top3,
              'W_PLUS_STATIC_SAME_COUNT_CONTROL': w_plus_static_same_count_control,
              'P3_MARKET_TOP5': p3_market_top5, 'P3_STATIC_SAME_COUNT_CONTROL': p3_static_same_count_control,
              'SKIP_HEAVY_GOING': skip_heavy_going,
              'P2_MARKET_TOP3': p2_market_top3, 'P2_STATIC_SAME_COUNT_CONTROL': p2_static_same_count_control,
              'DROP_TRIFECTA': drop_trifecta, 'EXACTA_ONLY': exacta_only, 'CAP30': cap30,
              'W_PLUS_STATIC2_SAME_BUDGET': w_plus_static2_same_budget,
              # DRIVE01 (Drive 精読 2026-11-22, recorded challengers; profiles/KM_JRA_FORWARD_OOS_PREREG_20261128_DRIVE01.json)
              'P3_SHORTEN_SPRINT_FRONT': p3_shorten_sprint_front,
              'P3_SHORTEN_SAME_COUNT_CONTROL': p3_shorten_same_count_control,
              'P3_FIRST_DIRT_BIG_OUTER_FRONT': p3_first_dirt_big_outer_front,
              'P3_FIRST_DIRT_SAME_COUNT_CONTROL': p3_first_dirt_same_count_control,
              'W_WIND8_MARKET_TOP3': w_wind8_market_top3,
              'W_WIND8_STATIC_SAME_COUNT_CONTROL': w_wind8_static_same_count_control}


# DRIVE02 (Owner 追加 Drive 資料 2026-11-26「GⅠで外国人騎手を買い続けたら」#28.5; recorded challengers;
# profiles/KM_JRA_FORWARD_OOS_PREREG_20261128_DRIVE02.json). Fires only in graded stakes (GⅠ〜GⅢ).
import re as _re
FOREIGN_JOCKEY = _re.compile(r'^[A-ZＡ-Ｚ][.．]')      # JRA card style for foreign riders: "C.ルメール", "M.デムーロ", "R.ムーア"


def race_grade(f, root=ROOT):
    """'GⅠ' / 'GⅡ' / 'GⅢ' from the calendar race context frozen before the cutoff, else None."""
    ss = _request_snapshot(f, root)
    g = str(((ss or {}).get('jra_calendar_race_context') or {}).get('race_class') or '')
    g = g.replace('G1', 'GⅠ').replace('G2', 'GⅡ').replace('G3', 'GⅢ').replace('Ｇ', 'G')
    return g if g in ('GⅠ', 'GⅡ', 'GⅢ') else None


def is_foreign_jockey(name):
    return bool(name and FOREIGN_JOCKEY.match(str(name).strip()))


def foreign_rule(r, rule):
    """ALL: foreign rider today. PREV23: and last run finished 2nd or 3rd. SWITCH: and last run had another rider."""
    if not is_foreign_jockey(r.get('jockey')):
        return False
    last = (r.get('recent_runs') or [None])[0]
    if rule == 'PREV23':
        return bool(last and last.get('finish') in (2, 3))
    if rule == 'SWITCH':
        return bool(last and last.get('jockey') and str(last['jockey']).strip() != str(r['jockey']).strip())
    return True


def _foreign_w_picks(f, rule):
    """Market top-3 runners not in W whose rider matches the rule (graded stakes only), else None."""
    if race_grade(f) is None:
        return None
    rc, mk = race_card(f), market_ranking(f)
    if rc is None or mk is None:
        return None
    runners, W = rc[1], _live(f, 'W')
    return [k for k in mk[:3] if k not in W and k in runners and foreign_rule(runners[k], rule)]


def _foreign_candidate(rule, tag):
    def fn(f):
        picks = _foreign_w_picks(f, rule)
        return bool(picks) and _add_heads(f, picks, tag)
    return fn


def _foreign_control(rule, tag):
    def fn(f):  # same firing races, same count, by Static rank among non-W runners
        picks = _foreign_w_picks(f, rule)
        if not picks:
            return False
        W = _live(f, 'W')
        ctl = [r for r in (str(x) for x in f['static_prediction']['ranking']) if r not in W][:len(picks)]
        return _add_heads(f, ctl, tag)
    return fn


CANDIDATES.update({
    'W_FOREIGN_JOCKEY_MKT_TOP3': _foreign_candidate('ALL', 'W_FOREIGN_JOCKEY_MKT_TOP3'),
    'W_FOREIGN_JOCKEY_STATIC_SAME_COUNT_CONTROL': _foreign_control('ALL', 'W_FOREIGN_JOCKEY_STATIC_SAME_COUNT_CONTROL'),
    'W_FOREIGN_PREV23_MKT_TOP3': _foreign_candidate('PREV23', 'W_FOREIGN_PREV23_MKT_TOP3'),
    'W_FOREIGN_PREV23_STATIC_SAME_COUNT_CONTROL': _foreign_control('PREV23', 'W_FOREIGN_PREV23_STATIC_SAME_COUNT_CONTROL'),
    'W_FOREIGN_SWITCH_MKT_TOP3': _foreign_candidate('SWITCH', 'W_FOREIGN_SWITCH_MKT_TOP3'),
    'W_FOREIGN_SWITCH_STATIC_SAME_COUNT_CONTROL': _foreign_control('SWITCH', 'W_FOREIGN_SWITCH_STATIC_SAME_COUNT_CONTROL'),
})


CANDIDATES['VENUE_KYO_W1_EXACTA_FIELD'] = kyo_w1_exacta_field


# DRIVE04 (地方/ばんえい Drive 精読 J1, 2026-11-30; profiles/KM_JRA_FORWARD_OOS_PREREG_20261205_DRIVE04.json).
# Source: Project「中央競馬版・危険な1番人気の見抜き方」(gap n106/n113). Recorded challengers, NON-PRODUCTION.
# Pre-race condition changes of one runner vs its last run, from the race card frozen before the cutoff.
CHANGE_DIST_M, CHANGE_REST_DAYS, CHANGE_WEIGHT_KG = 400, 90, 2.0


def condition_changes(ctx, r):
    """List of change codes (DIST/SURF/JOCKEY/REST/WEIGHT/VENUE) vs the last run; None without a last run."""
    runs = r.get('recent_runs') or []
    if not runs:
        return None
    last, out = runs[0], []
    if ctx.get('distance_m') and last.get('distance_m') and abs(ctx['distance_m'] - last['distance_m']) >= CHANGE_DIST_M:
        out.append('DIST')
    if ctx.get('surface') and last.get('surface') and ctx['surface'] != last['surface']:
        out.append('SURF')
    if r.get('jockey') and last.get('jockey') and str(r['jockey']).replace(' ', '') != str(last['jockey']).replace(' ', ''):
        out.append('JOCKEY')
    try:
        import datetime as dt
        if (dt.date.fromisoformat(ctx['race_date']) - dt.date.fromisoformat(last['date'])).days >= CHANGE_REST_DAYS:
            out.append('REST')
    except (KeyError, TypeError, ValueError):
        pass
    if r.get('assigned_weight') is not None and last.get('assigned_weight') is not None \
            and r['assigned_weight'] - last['assigned_weight'] >= CHANGE_WEIGHT_KG:
        out.append('WEIGHT')
    if ctx.get('venue_name') and not any(x.get('venue') == ctx['venue_name'] for x in runs):
        out.append('VENUE')
    return out


def _market_changes(f, n):
    """[(runner_id, changes)] for the pre-cutoff market top-n, else None (no card / no market)."""
    rc_, mk = race_card(f), market_ranking(f)
    if rc_ is None or mk is None:
        return None
    ctx, runners = rc_
    return [(k, condition_changes(ctx, runners[k]) if k in runners else None) for k in mk[:n]]


def _fav_changes3_pick(f):
    top = _market_changes(f, 2)
    if not top or len(top) < 2 or top[0][1] is None or len(top[0][1]) < 3:
        return None
    return [top[1][0]] if top[1][0] not in _live(f, 'W') else None


def w_fav_changes3_add_mkt2(f):
    picks = _fav_changes3_pick(f)
    return bool(picks) and _add_heads(f, picks, 'W_FAV_CHANGES3_ADD_MKT2')


def w_fav_changes3_static_same_count_control(f):
    picks = _fav_changes3_pick(f)
    if not picks:
        return False
    W = _live(f, 'W')
    ctl = [r for r in (str(x) for x in f['static_prediction']['ranking']) if r not in W][:len(picks)]
    return _add_heads(f, ctl, 'W_FAV_CHANGES3_STATIC_SAME_COUNT_CONTROL')


def skip_top3_all_changes2(f):
    top = _market_changes(f, 3)
    if not top or len(top) < 3 or any(c is None or len(c) < 2 for _, c in top):
        return False
    f['_skip_bet'] = True
    return True


CANDIDATES.update({
    'W_FAV_CHANGES3_ADD_MKT2': w_fav_changes3_add_mkt2,
    'W_FAV_CHANGES3_STATIC_SAME_COUNT_CONTROL': w_fav_changes3_static_same_count_control,
    'SKIP_TOP3_ALL_CHANGES2': skip_top3_all_changes2,
})


# DRIVE05 (地方/ばんえい Drive 精読 J1, 2026-11-30; profiles/KM_JRA_FORWARD_OOS_PREREG_20261205_DRIVE05.json).
# Source: gap n107「現級で2・3着が多いのに勝ち切れない馬は三連複の軸にはしても三連単・馬単の1着には固定しない」.
# Recorded challenger, NON-PRODUCTION. Ticket filter only (no MEC rebuild, no new tickets).
def class_code(text):
    """Normalised JRA class of a race-class text; None when unknown (新馬・障害・unparsed)."""
    t = str(text or '').replace(' ', '')
    if not t or '障害' in t or '新馬' in t:
        return None
    if '未勝利' in t:
        return 'MAIDEN'
    for k in ('1', '2', '3'):
        if f'{k}勝ク' in t:
            return f'C{k}'
    if any(x in t for x in ('G', 'Ｇ', 'リステッド', 'オープン', 'OP')):
        return 'OPEN'
    return None


STUCK_MIN_PLACES = 2


def class_stuck(ctx, r):
    """True when the runner has >= 2 seconds/thirds and no win in today's class among its card runs."""
    cur = class_code(ctx.get('race_class'))
    if cur is None:
        return False
    runs = [x for x in (r.get('recent_runs') or []) if class_code(x.get('race_class_text')) == cur]
    if any(x.get('finish') == 1 for x in runs):
        return False
    return sum(1 for x in runs if x.get('finish') in (2, 3)) >= STUCK_MIN_PLACES


def _ordered_head(t):
    if t.get('bet_type') not in ('EXACTA', 'TRIFECTA'):
        return None
    sel = t.get('selection') or []
    return str(sel[0]) if sel else None


def _stuck_split(f):
    """(stuck runner ids, Production tickets) or None (no card / no stuck head among ordered tickets)."""
    rc_ = race_card(f)
    tk = (f.get('final_ticket') or {}).get('tickets') or []
    if rc_ is None or not tk:
        return None
    ctx, runners = rc_
    stuck = {k for k, r in runners.items() if class_stuck(ctx, r)}
    if not any(_ordered_head(t) in stuck for t in tk):
        return None
    return stuck, tk


def no_head_class_stuck(f):
    sp = _stuck_split(f)
    if not sp:
        return False
    stuck, tk = sp
    f['_replace_tickets'] = [t for t in tk if _ordered_head(t) not in stuck]
    return True


def no_head_class_stuck_same_count_control(f):
    sp = _stuck_split(f)
    if not sp:
        return False
    stuck, tk = sp
    n = sum(1 for t in tk if _ordered_head(t) in stuck)
    other = [i for i, t in enumerate(tk) if _ordered_head(t) is not None and _ordered_head(t) not in stuck]
    drop = set(sorted(other, key=lambda i: (tk[i].get('mec_tier') == 'CORE', -i))[:n])
    f['_replace_tickets'] = [t for i, t in enumerate(tk) if i not in drop]
    return True


CANDIDATES.update({
    'NO_HEAD_CLASS_STUCK': no_head_class_stuck,
    'NO_HEAD_CLASS_STUCK_SAME_COUNT_CONTROL': no_head_class_stuck_same_count_control,
})


# DRIVE06 (地方/ばんえい Drive 精読 J1, 2026-11-30; profiles/KM_JRA_FORWARD_OOS_PREREG_20261205_DRIVE06.json).
# Source: 中京競馬攻略条項 v2.2「同条件2走目の変化馬」(gap n134) and「前走の代表性 Condition-return」(gap n136),
# both 全場共通. Recorded challengers, NON-PRODUCTION. Race-card facts only (signed snapshot before the cutoff).
SAME_DIST_M, BIG_DIST_M = 200, 400


def _same_cond(ctx, run):
    return bool(ctx.get('surface') and run.get('surface') == ctx['surface'] and ctx.get('distance_m')
                and run.get('distance_m') and abs(ctx['distance_m'] - run['distance_m']) <= SAME_DIST_M)


def _apt(run):
    fin, mg = run.get('finish'), run.get('margin')
    return (fin is not None and fin <= 3) or (mg is not None and fin != 1 and mg <= 0.5)


def second_same_cond(ctx, r):
    """Last run was a changed condition vs the run before; today repeats it; aptitude shown there."""
    runs = r.get('recent_runs') or []
    if len(runs) < 2:
        return False
    last, prev = runs[0], runs[1]
    if not (last.get('surface') and prev.get('surface') and last.get('distance_m') and prev.get('distance_m')):
        return False
    changed = last['surface'] != prev['surface'] or abs(last['distance_m'] - prev['distance_m']) >= BIG_DIST_M
    return changed and _same_cond(ctx, last) and _apt(last)


def condition_return(ctx, r):
    """Last run off today's condition and beaten, but a top-3 under today's condition earlier."""
    runs = r.get('recent_runs') or []
    if len(runs) < 2 or not ctx.get('surface') or not ctx.get('distance_m'):
        return False
    last = runs[0]
    if not last.get('surface') or not last.get('distance_m'):
        return False
    off = last['surface'] != ctx['surface'] or abs(last['distance_m'] - ctx['distance_m']) >= BIG_DIST_M
    fin, mg = last.get('finish'), last.get('margin')
    beaten = (fin is not None and fin >= 6) or (mg is not None and mg >= 1.0)
    return off and beaten and any(_same_cond(ctx, x) and (x.get('finish') or 99) <= 3 for x in runs[1:])


def _static_order(f):
    return [str(x) for x in f['static_prediction']['ranking']]


def _rule_picks(f, rule, col, n):
    rc_ = race_card(f)
    if rc_ is None:
        return None
    ctx, runners = rc_
    taken = set(_live(f, col))
    order = _static_order(f)
    hits = [k for k, r in runners.items() if k not in taken and rule(ctx, r)]
    return sorted(hits, key=lambda k: order.index(k) if k in order else 99)[:n]


def w_second_same_cond(f):
    picks = _rule_picks(f, second_same_cond, 'W', 1)
    return bool(picks) and _add_heads(f, picks, 'W_SECOND_SAME_COND')


def w_second_same_cond_static_control(f):
    picks = _rule_picks(f, second_same_cond, 'W', 1)
    if not picks:
        return False
    W = _live(f, 'W')
    return _add_heads(f, [r for r in _static_order(f) if r not in W][:len(picks)], 'W_SECOND_SAME_COND_STATIC_CONTROL')


def p2_condition_return(f):
    picks = _rule_picks(f, condition_return, 'P2', 2)
    return bool(picks) and _add_seconds(f, picks, 'P2_CONDITION_RETURN')


def p2_condition_return_static_control(f):
    picks = _rule_picks(f, condition_return, 'P2', 2)
    if not picks:
        return False
    taken = set(_live(f, 'P2'))
    return _add_seconds(f, [r for r in _static_order(f) if r not in taken][:len(picks)],
                        'P2_CONDITION_RETURN_STATIC_CONTROL')


CANDIDATES.update({
    'W_SECOND_SAME_COND': w_second_same_cond,
    'W_SECOND_SAME_COND_STATIC_CONTROL': w_second_same_cond_static_control,
    'P2_CONDITION_RETURN': p2_condition_return,
    'P2_CONDITION_RETURN_STATIC_CONTROL': p2_condition_return_static_control,
})


# DRIVE07 (地方/ばんえい Drive 精読 J1, 2026-11-30; profiles/KM_JRA_FORWARD_OOS_PREREG_20261205_DRIVE07.json).
# Source: 札幌競馬攻略条項 v2.2「Core Pair Lock Guard」(gap n146, 全場共通): 全券が同じ2頭を必須にしていないか、
# Core 両崩れシナリオを作る. Recorded challenger, NON-PRODUCTION. Ticket shape only, same count and stake.
LOCK_SHARE = 5   # k = ceil(n / LOCK_SHARE) tickets are re-pointed


def core_pair_lock(f):
    """The two runners every Production ticket requires (best Static first), or None."""
    tk = (f.get('final_ticket') or {}).get('tickets') or []
    if len(tk) < 2:
        return None
    common = set(str(x) for x in tk[0].get('selection') or [])
    for t in tk[1:]:
        common &= set(str(x) for x in t.get('selection') or [])
    if len(common) < 2:
        return None
    order = _static_order(f)
    return sorted(common, key=lambda k: order.index(k) if k in order else 99)[:2]


def _lock_slots(tk):
    k = -(-len(tk) // LOCK_SHARE)
    return set(sorted(range(len(tk)), key=lambda i: (tk[i].get('mec_tier') == 'CORE', -i))[:k])


def _trio_tickets(combos, stake, tag):
    return [{'bet_type': 'TRIO', 'selection': sorted(int(x) for x in c), 'stake': stake, 'mec_tier': 'SHADOW',
             'mec_reason': 'SHADOW_CANDIDATE:' + tag} for c in combos]


def _lock_rebuild(f, make, tag):
    lock = core_pair_lock(f)
    if not lock:
        return False
    tk = f['final_ticket']['tickets']
    slots = _lock_slots(tk)
    outs = [r for r in _static_order(f) if r not in lock]
    combos = make(lock, outs)
    if len(combos) < len(slots):
        return False
    stakes = [int(tk[i].get('stake', 100)) for i in sorted(slots)]
    new = [t for c, s in zip(combos, stakes) for t in _trio_tickets([c], s, tag)]
    f['_replace_tickets'] = [t for i, t in enumerate(tk) if i not in slots] + new
    return True


def _outsider_trios(lock, outs):
    from itertools import combinations
    return list(combinations(outs[:5], 3))


def _half_trios(lock, outs):
    from itertools import combinations
    return [(lock[0], a, b) for a, b in combinations(outs[:5], 2)]


def core_pair_lock_relief(f):
    return _lock_rebuild(f, _outsider_trios, 'CORE_PAIR_LOCK_RELIEF')


def core_pair_lock_half_control(f):
    return _lock_rebuild(f, _half_trios, 'CORE_PAIR_LOCK_HALF_CONTROL')


CANDIDATES.update({
    'CORE_PAIR_LOCK_RELIEF': core_pair_lock_relief,
    'CORE_PAIR_LOCK_HALF_CONTROL': core_pair_lock_half_control,
})



# DRIVE08 (地方/ばんえい Drive 精読 J1, 2026-11-30; profiles/KM_JRA_FORWARD_OOS_PREREG_20261205_DRIVE08.json).
# Source: jra_original_principles_trio_primary_prompt.md「TRIO_INDEPENDENT_SET」(gap n152): W/Pair の成否と無関係に
# 馬券圏指標上位の異馬3頭集合を作り、現行 W 派生 TRIO と同点数で Top3 集合捕捉を比べる. Recorded challenger,
# NON-PRODUCTION. Only the Production TRIO tickets are re-pointed (same count, same stakes); EXACTA/TRIFECTA kept.
TRIO_POOL_MIN = 5


def zai_place_order(f):
    """Runners by the frozen FINAL's ZAI_PLACE (index_provenance_replay), best first; None if any runner lacks it."""
    rr = ((f.get('final_prediction_package') or {}).get('index_provenance_replay') or {}).get('runners') or {}
    order = _static_order(f)
    vals = {}
    for k in order:
        v = rr.get(k) or {}
        if not isinstance(v, dict) or v.get('zai_place') is None:
            return None
        vals[k] = float(v['zai_place'])
    return sorted(order, key=lambda k: (-vals[k], order.index(k)))


def _ranked_trios(order, m):
    from itertools import combinations
    from math import comb
    k = TRIO_POOL_MIN
    while comb(k, 3) < m:
        k += 1
    if k > len(order):
        return None
    pool = order[:k]
    combos = sorted(combinations(range(k), 3), key=lambda c: (sum(c), c))[:m]
    return [tuple(pool[i] for i in c) for c in combos]


def _trio_rebuild(f, order, tag):
    tk = (f.get('final_ticket') or {}).get('tickets') or []
    idx = [i for i, t in enumerate(tk) if t.get('bet_type') == 'TRIO']
    if not idx or order is None:
        return None
    combos = _ranked_trios(order, len(idx))
    if combos is None:
        return None
    new = dict(zip(idx, (t for c, i in zip(combos, idx)
                         for t in _trio_tickets([c], int(tk[i].get('stake', 100)), tag))))
    return [new.get(i, t) for i, t in enumerate(tk)]


def _trio_fires(f):
    """Fires when the ZAI_PLACE independent set differs from the Production TRIO set (same firing races for both arms)."""
    tk = (f.get('final_ticket') or {}).get('tickets') or []
    cur = {tuple(sorted(int(x) for x in t.get('selection') or [])) for t in tk if t.get('bet_type') == 'TRIO'}
    rt = _trio_rebuild(f, zai_place_order(f), 'TRIO_INDEPENDENT_SET')
    if rt is None:
        return None
    alt = {tuple(t['selection']) for t in rt if t.get('mec_reason') == 'SHADOW_CANDIDATE:TRIO_INDEPENDENT_SET'}
    return rt if alt != cur else None


def trio_independent_set(f):
    rt = _trio_fires(f)
    if rt is None:
        return False
    f['_replace_tickets'] = rt
    return True


def trio_independent_static_control(f):
    if _trio_fires(f) is None:
        return False
    rt = _trio_rebuild(f, _static_order(f), 'TRIO_INDEPENDENT_STATIC_CONTROL')
    if rt is None:
        return False
    f['_replace_tickets'] = rt
    return True


CANDIDATES.update({
    'TRIO_INDEPENDENT_SET': trio_independent_set,
    'TRIO_INDEPENDENT_STATIC_CONTROL': trio_independent_static_control,
})

# DRIVE09 (地方/ばんえい Drive 精読 J1, 2026-11-30; profiles/KM_JRA_FORWARD_OOS_PREREG_20261205_DRIVE09.json).
# Source: jra_original_principles_trio_primary_prompt.md §P0-04「勝ち切り軸と馬券圏軸を区別する」(gap n153):
# W 非採用でも ZAI_PLACE 上位で DCR 適格の馬を三連複1頭軸に残し、ZAI_WIN 首位軸の同数対照と比べる.
# Recorded challenger, NON-PRODUCTION. The source gives no DCR threshold; "DCR 適格" is pre-registered here as
# dcr_score >= the field median (fixed before the first forward card).
AXIS_PARTNER_MIN = 4


def _replay_values(f, key):
    rr = ((f.get('final_prediction_package') or {}).get('index_provenance_replay') or {}).get('runners') or {}
    order = _static_order(f)
    vals = {}
    for k in order:
        v = rr.get(k) or {}
        if not isinstance(v, dict) or v.get(key) is None:
            return None
        vals[k] = float(v[key])
    return vals


def place_axis(f):
    """Best ZAI_PLACE runner among the DCR-eligible (dcr_score >= field median); None if indices are missing."""
    zp, dcr = _replay_values(f, 'zai_place'), _replay_values(f, 'dcr_score')
    if not zp or not dcr:
        return None
    s = sorted(dcr.values())
    med = (s[(len(s) - 1) // 2] + s[len(s) // 2]) / 2
    order = _static_order(f)
    ok = [k for k in order if dcr[k] >= med]
    return sorted(ok, key=lambda k: (-zp[k], order.index(k)))[0] if ok else None


def win_axis(f):
    zw = _replay_values(f, 'zai_win')
    if not zw:
        return None
    order = _static_order(f)
    return sorted(order, key=lambda k: (-zw[k], order.index(k)))[0]


def _axis_trios(f, axis, m):
    from itertools import combinations
    from math import comb
    partners = [k for k in _static_order(f) if k != axis]
    k = AXIS_PARTNER_MIN
    while comb(k, 2) < m:
        k += 1
    if k > len(partners):
        return None
    pool = partners[:k]
    pairs = sorted(combinations(range(k), 2), key=lambda c: (sum(c), c))[:m]
    return [(axis, pool[i], pool[j]) for i, j in pairs]


def _axis_rebuild(f, axis, tag):
    tk = (f.get('final_ticket') or {}).get('tickets') or []
    idx = [i for i, t in enumerate(tk) if t.get('bet_type') == 'TRIO']
    if not idx or axis is None:
        return None
    combos = _axis_trios(f, axis, len(idx))
    if combos is None:
        return None
    new = dict(zip(idx, (t for c, i in zip(combos, idx)
                         for t in _trio_tickets([c], int(tk[i].get('stake', 100)), tag))))
    return [new.get(i, t) for i, t in enumerate(tk)]


def _place_axis_fires(f):
    """Same firing races for both arms: the place axis is outside live W and differs from the ZAI_WIN top."""
    if not any(t.get('bet_type') == 'TRIO' for t in (f.get('final_ticket') or {}).get('tickets') or []):
        return None
    pa, wa = place_axis(f), win_axis(f)
    if pa is None or wa is None or pa == wa or pa in _live(f, 'W'):
        return None
    if _axis_trios(f, pa, 1) is None or _axis_trios(f, wa, 1) is None:
        return None
    return pa, wa


def trio_place_axis(f):
    ax = _place_axis_fires(f)
    rt = ax and _axis_rebuild(f, ax[0], 'TRIO_PLACE_AXIS')
    if not rt:
        return False
    f['_replace_tickets'] = rt
    return True


def trio_win_axis_same_count_control(f):
    ax = _place_axis_fires(f)
    rt = ax and _axis_rebuild(f, ax[1], 'TRIO_WIN_AXIS_SAME_COUNT_CONTROL')
    if not rt:
        return False
    f['_replace_tickets'] = rt
    return True


CANDIDATES.update({
    'TRIO_PLACE_AXIS': trio_place_axis,
    'TRIO_WIN_AXIS_SAME_COUNT_CONTROL': trio_win_axis_same_count_control,
})


# DRIVE10 (地方/ばんえい Drive 精読 J1, 2026-11-30; profiles/KM_JRA_FORWARD_OOS_PREREG_20261205_DRIVE10.json).
# Source: jra_original_principles_trio_primary_prompt.md §P0-04「二頭軸固定は両馬の同時好走が必要。両馬が同じペース負荷・
# 競り合い・状態不安を共有する場合、見かけ上の点数削減で安全になったと考えない。二本柱分散を二頭軸固定へ誤実装しない」(gap n154).
# Recorded challenger, NON-PRODUCTION. The source gives no sharing threshold; "shared pace load" is pre-registered here as
# both axes in the same field tertile of PRI (base_final_values.PRI), fixed before the first forward card.


def _pri(f):
    rr = ((f.get('final_prediction_package') or {}).get('index_provenance_replay') or {}).get('runners') or {}
    vals = {}
    for k in _static_order(f):
        v = ((rr.get(k) or {}).get('base_final_values') or {}).get('PRI')
        if v is None:
            return None
        vals[k] = float(v)
    return vals


def pri_tertile(f, rid):
    pri = _pri(f)
    if not pri or rid not in pri:
        return None
    order = _static_order(f)
    ranked = sorted(pri, key=lambda k: (-pri[k], order.index(k)))
    return 3 * ranked.index(rid) // len(ranked)


def two_axis(f):
    """(A, B) when every TRIO ticket (m >= 2) contains the same two runners, best Static first; else None."""
    tr = [set(str(x) for x in t.get('selection') or []) for t in (f.get('final_ticket') or {}).get('tickets') or []
          if t.get('bet_type') == 'TRIO']
    if len(tr) < 2:
        return None
    common = set.intersection(*tr)
    if len(common) != 2:
        return None
    order = _static_order(f)
    return tuple(sorted(common, key=lambda k: order.index(k) if k in order else 99))


def _two_axis_fires(f):
    ax = two_axis(f)
    if not ax:
        return None
    ta, tb = pri_tertile(f, ax[0]), pri_tertile(f, ax[1])
    if ta is None or tb is None or ta != tb:
        return None
    return ax


def _pairs(pool, n):
    from itertools import combinations
    return [(pool[i], pool[j]) for i, j in sorted(combinations(range(len(pool)), 2), key=lambda c: (sum(c), c))[:n]]


def _two_axis_rebuild(f, combos_fn, tag):
    ax = _two_axis_fires(f)
    if not ax:
        return False
    tk = f['final_ticket']['tickets']
    idx = [i for i, t in enumerate(tk) if t.get('bet_type') == 'TRIO']
    combos = combos_fn(f, ax, len(idx))
    if combos is None or len(combos) < len(idx) or len(set(map(frozenset, combos))) < len(idx):
        return False
    new = {i: _trio_tickets([c], int(tk[i].get('stake', 100)), tag)[0] for c, i in zip(combos, idx)}
    f['_replace_tickets'] = [new.get(i, t) for i, t in enumerate(tk)]
    return True


def _pillar_combos(f, ax, m):
    a, b = ax
    outs = [k for k in _static_order(f) if k not in ax]
    na, nb = -(-m // 2), m // 2
    pa, pb = _pairs(outs, na), _pairs(outs, nb)
    if len(pa) < na or len(pb) < nb:
        return None
    return [(a, x, y) for x, y in pa] + [(b, x, y) for x, y in pb]


def _two_axis_combos(f, ax, m):
    outs = [k for k in _static_order(f) if k not in ax][:m]
    return [(ax[0], ax[1], x) for x in outs] if len(outs) == m else None


def trio_two_axis_vs_pillar(f):
    return _two_axis_rebuild(f, _pillar_combos, 'TRIO_TWO_AXIS_VS_PILLAR')


def trio_two_axis_same_count_control(f):
    return _two_axis_rebuild(f, _two_axis_combos, 'TRIO_TWO_AXIS_SAME_COUNT_CONTROL')


CANDIDATES.update({
    'TRIO_TWO_AXIS_VS_PILLAR': trio_two_axis_vs_pillar,
    'TRIO_TWO_AXIS_SAME_COUNT_CONTROL': trio_two_axis_same_count_control,
})


# DRIVE11 (地方/ばんえい Drive 精読 J1, 2026-11-30; profiles/KM_JRA_FORWARD_OOS_PREREG_20261205_DRIVE11.json).
# Source: Claude_JRA_Base13_SixEvidence_ExternalIndices_Production_Completion.md §8-4「XDI-JRA は外部高評価馬を内部で不当に
# 全消去していないかを再監査する補助機能。公開順位や有料指数を独立した能力確定票にしない」(gap n155). Recorded challenger,
# NON-PRODUCTION. BLOOD BIAS 血/注 marks are no longer published to the public pack (Owner 2026-11-21 10:46), so the
# forward arm runs on TSL ◎/○ only; legacy packs that still carry expert_support are read as they are.
XDI_BANDS = ('VERY_STRONG', 'STRONG')


def supplemental_pack(f, root=ROOT):
    """Frozen supplemental pack for the race, or None if absent or any source became available after the cutoff."""
    import datetime as dt
    p = root / 'runtime/jra_supplemental_packs' / f"{f['race_id']}.json"
    if not p.exists():
        return None
    pack = json.loads(p.read_text())
    try:
        cut = dt.datetime.fromisoformat(f['prediction_cutoff'])
        late = [s for s in pack.get('sources') or []
                if dt.datetime.fromisoformat(str(s['available_at']).replace('Z', '+00:00')) > cut]
    except (KeyError, TypeError, ValueError):
        return None
    return None if late else pack


def _roles(f):
    return set(_live(f, 'W')) | set(_live(f, 'P2')) | set(_live(f, 'P3'))


def xdi_alldrop(f, pack=None):
    """Role-less runners rated TSL ◎/○ (or legacy BLOOD BIAS 血/注) in the pre-cutoff pack, Static order; None if no pack."""
    pack = supplemental_pack(f) if pack is None else pack
    if not pack:
        return None
    feats = pack.get('runner_features') or {}
    roles = _roles(f)
    return [k for k in _static_order(f) if k not in roles and any(
        ((feats.get(k) or {}).get(c) or {}).get('category') in XDI_BANDS for c in ('external_index_support', 'expert_support'))]


def _xdi_picks(f, control):
    hit = xdi_alldrop(f)
    if not hit:
        return None
    mk = market_ranking(f)
    if mk is None:
        return None
    if not control:
        return hit
    roles = _roles(f)
    return [r for r in mk if r not in roles][:len(hit)]


def xdi_tsl_alldrop_p3(f):
    picks = _xdi_picks(f, False)
    return bool(picks) and _add_thirds(f, picks, 'XDI_TSL_ALLDROP_P3')


def xdi_market_same_count_control(f):
    picks = _xdi_picks(f, True)
    return bool(picks) and _add_thirds(f, picks, 'XDI_MARKET_SAME_COUNT_CONTROL')


CANDIDATES.update({
    'XDI_TSL_ALLDROP_P3': xdi_tsl_alldrop_p3,
    'XDI_MARKET_SAME_COUNT_CONTROL': xdi_market_same_count_control,
})


# DRIVE12 (地方/ばんえい Drive 精読 J3 中京, 2026-12-03; profiles/KM_JRA_FORWARD_OOS_PREREG_20261205_DRIVE12.json).
# Source: YouTube「【保存版】中京競馬場・全コース完全攻略」(gap n291): 中京ダートは内枠有利（タイトな3-4角・砂被り容認）、
# ただしダ1400は芝スタートで外枠の差し追込. UNVERIFIED claim (no tally in the source). 中京 (CHK) only; no other venue fires.
# Candidate: role-less runners (no live P3) in the claimed gate band, best Static first, up to 2, kept as P3.
# Control: the same count of role-less runners OUTSIDE the band by official pre-cutoff market order.
VENUE_CHK_ID = 'CHK'
CHK_DIRT_INNER_M = (1200, 1800, 1900)
CHK_DIRT_OUTER_M = (1400,)
CHK_GATE_MAX = 2


def _venue(f):
    rid = str(f.get('race_id') or '')
    return str(f.get('venue_id') or (rid.split('-')[2] if rid.count('-') >= 3 else ''))


def chk_gate_band(ctx, runners):
    """Runner ids in the claimed 中京ダート gate band (inner quarter / outer quarter for ダ1400), else None."""
    if ctx.get('surface') != 'ダ':
        return None
    try:
        dist = int(ctx.get('distance_m') or 0)
    except (TypeError, ValueError):
        return None
    nos = sorted(int(r['horse_no']) for r in runners.values() if r.get('horse_no') is not None)
    if len(nos) < 8:
        return None
    q = -(-len(nos) // 4)
    if dist in CHK_DIRT_INNER_M:
        band = nos[:q]
    elif dist in CHK_DIRT_OUTER_M:
        band = nos[-q:]
    else:
        return None
    return {str(x) for x in band}


def _chk_gate_picks(f, control):
    if _venue(f) != VENUE_CHK_ID:
        return None
    rc_ = race_card(f)
    if rc_ is None:
        return None
    band = chk_gate_band(*rc_)
    if not band:
        return None
    taken = set(_live(f, 'P3'))
    hit = [k for k in _static_order(f) if k in band and k not in taken][:CHK_GATE_MAX]
    if not hit:
        return None
    if not control:
        return hit
    mk = market_ranking(f)
    if mk is None:
        return None
    ctl = [r for r in mk if r not in band and r not in taken][:len(hit)]
    return ctl if len(ctl) == len(hit) else None


def chk_dirt_gate_p3(f):
    if market_ranking(f) is None:  # both arms need the pre-cutoff market so they fire on the same races
        return False
    picks = _chk_gate_picks(f, False)
    return bool(picks) and _chk_gate_picks(f, True) is not None and _add_thirds(f, picks, 'CHK_DIRT_GATE_P3')


def chk_dirt_gate_market_control(f):
    picks = _chk_gate_picks(f, True)
    return bool(picks) and _add_thirds(f, picks, 'CHK_DIRT_GATE_MARKET_CONTROL')


CANDIDATES.update({
    'CHK_DIRT_GATE_P3': chk_dirt_gate_p3,
    'CHK_DIRT_GATE_MARKET_CONTROL': chk_dirt_gate_market_control,
})


# DRIVE13 (中央版 Drive 精読, 2026-12-05 21時台 JST; profiles/KM_JRA_FORWARD_OOS_PREREG_20261206_DRIVE13.json).
# Source: KeibaMetrics_JRA_20261205_中山中京阪神全36R_個別反省 (司令部12, q-1110) P0/P1: 勝ち馬が KRS の W 評価
# 1〜2位なのに正式 W 外（中京10R・阪神4R は KRS 1位、阪神1R・9R・中山9R は 2位）。「KRS 最上位から正式 W への非接続」.
# KAG RED-3 KRS_SSRW_TOP_NOT_W は信号の当否だけを数える（12/05 2/5）。ここでは同じ信号を券面に通し、同数対照と比べる.
# Candidate: the frozen KRS SSR-W top runner missing from W is added as a W head (mirrored pairs, MEC rebuild).
# Control: in the same races, the best-Static runner missing from W other than that runner (same count, 1).


def krs_ssrw_top(f):
    """Runner id with the highest SSR-W in the frozen KRS summary (ties: lower horse_no), else None."""
    summ = (f.get('krs_prediction_utility') or {}).get('summary') or []
    best = None
    for x in summ:
        if not isinstance(x, dict) or x.get('SSR-W') is None or x.get('horse_no') is None:
            continue
        try:
            key = (float(x['SSR-W']), -int(x['horse_no']))
        except (TypeError, ValueError):
            continue
        if best is None or key > best[0]:
            best = (key, str(x['horse_no']))
    return best[1] if best else None


def _krs_w_picks(f, control):
    top = krs_ssrw_top(f)
    if top is None:
        return None
    W = set(_live(f, 'W'))
    if top in W:
        return None
    ctl = next((r for r in _static_order(f) if r not in W and r != top), None)
    if ctl is None:
        return None
    return [ctl] if control else [top]


def w_plus_krs_ssrw_top(f):
    picks = _krs_w_picks(f, False)
    return bool(picks) and _add_heads(f, picks, 'W_PLUS_KRS_SSRW_TOP')


def w_plus_krs_static_same_count_control(f):
    picks = _krs_w_picks(f, True)
    return bool(picks) and _add_heads(f, picks, 'W_PLUS_KRS_STATIC_SAME_COUNT_CONTROL')


CANDIDATES.update({
    'W_PLUS_KRS_SSRW_TOP': w_plus_krs_ssrw_top,
    'W_PLUS_KRS_STATIC_SAME_COUNT_CONTROL': w_plus_krs_static_same_count_control,
})

# DRIVE14 (地方/ばんえい Drive 精読タスク J2, 2026-12-07 03時台 JST; profiles/KM_JRA_FORWARD_OOS_PREREG_20261212_DRIVE14.json).
# Drive 精読の J2 不足（中央版 指数の挑戦者）のうち、凍結出馬表（recent_runs・jockey）と発走前の公式馬場だけで判定できる3件を
# 役割の挑戦者として記録のみで接続する（指数・重み・正式券面は不変）。どれも動画・資料内の主張で未検証.
#  n112 SHORTEN400_FRONT_P3: 今回が前走より 400m 以上の短縮、かつ前走の最初の通過順が頭数の半分以内（先行）か、
#       前走の最終コーナーが半分以内で着順がそこから3つ以上下がった（終いに止まった）.
#  n116 DIRT_GOING_ROTATION_P3: ダートで、発走前の公式馬場が 良 なら 前走から短縮か同距離、重・不良 なら 前走より延長
#       かつ前走の最初の通過順が頭数の半分以内（稍重・馬場不明は発火しない）.
#  n99  RIDER_SWITCH_AFTER_BACK_P3: 前走の最終コーナー通過順が頭数の 2/3 より後ろ、または前走 10着以下で、今回騎手が替わる.
# 各候補：該当する P3 外の馬を Static 上位から最大2頭 P3 に残す。対照：同じレースで、該当しない P3 外の馬を発走前の公式市場順に
# 同数残す（両方とも発走前市場がある場合だけ発火）.
DRIVE14_MAX = 2


def _first_pos(run):
    pp = run.get('passing_positions') or []
    return pp[0] if pp and isinstance(pp[0], int) else None


def _last_pos(run):
    pp = run.get('passing_positions') or []
    return pp[-1] if pp and isinstance(pp[-1], int) else None


def _dist(x):
    try:
        return int(x.get('distance_m') or 0)
    except (TypeError, ValueError, AttributeError):
        return 0


def shorten400_front(ctx, r):
    runs = r.get('recent_runs') or []
    if not runs:
        return False
    today, last = _dist(ctx), _dist(runs[0])
    if not (today and last and today <= last - 400):
        return False
    fp, lp, n = _first_pos(runs[0]), _last_pos(runs[0]), _field(runs[0])
    if not n:
        return False
    front = fp is not None and fp <= 0.5 * n
    try:
        fin = int(runs[0].get('finish') or 0)
    except (TypeError, ValueError):
        fin = 0
    stopped = lp is not None and lp <= 0.5 * n and fin >= lp + 3   # 終いに止まった: 最終コーナーから3つ以上順位を落とした
    return front or stopped


def dirt_going_rotation(ctx, r, going):
    runs = r.get('recent_runs') or []
    if ctx.get('surface') != 'ダ' or not runs or going not in ('良', '重', '不良'):
        return False
    today, last = _dist(ctx), _dist(runs[0])
    if not today or not last:
        return False
    if going == '良':
        return today <= last
    fp, n = _first_pos(runs[0]), _field(runs[0])
    return today > last and fp is not None and bool(n) and fp <= 0.5 * n


def _norm_name(s):
    return ''.join(str(s or '').split())


def rider_switch_after_back(ctx, r):
    runs = r.get('recent_runs') or []
    if not runs:
        return False
    last = runs[0]
    now_j, last_j = _norm_name(r.get('jockey')), _norm_name(last.get('jockey'))
    if not now_j or not last_j or now_j == last_j:
        return False
    lp, n = _last_pos(last), _field(last)
    back = lp is not None and bool(n) and lp > (2 * n) / 3
    try:
        beaten = int(last.get('finish') or 0) >= 10
    except (TypeError, ValueError):
        beaten = False
    return back or beaten


def _drive14_rule(f, name):
    if name == 'SHORTEN400':
        return shorten400_front
    if name == 'GOING_ROT':
        going = official_going(f)
        return lambda ctx, r: dirt_going_rotation(ctx, r, going)
    return rider_switch_after_back


def _drive14_picks(f, name, control):
    rc_ = race_card(f)
    mk = market_ranking(f)
    if rc_ is None or mk is None:
        return None
    ctx, runners = rc_
    rule = _drive14_rule(f, name)
    taken = set(_live(f, 'P3'))
    band = {k for k, r in runners.items() if rule(ctx, r)}
    hit = [k for k in _static_order(f) if k in band and k not in taken][:DRIVE14_MAX]
    if not hit:
        return None
    ctl = [k for k in mk if k not in band and k not in taken][:len(hit)]
    if len(ctl) != len(hit):
        return None
    return ctl if control else hit


def _drive14_arm(name, control, tag):
    def fn(f):
        picks = _drive14_picks(f, name, control)
        return bool(picks) and _add_thirds(f, picks, tag)
    fn.__name__ = tag.lower()
    return fn


CANDIDATES.update({
    'SHORTEN400_FRONT_P3': _drive14_arm('SHORTEN400', False, 'SHORTEN400_FRONT_P3'),
    'SHORTEN400_FRONT_MARKET_CONTROL': _drive14_arm('SHORTEN400', True, 'SHORTEN400_FRONT_MARKET_CONTROL'),
    'DIRT_GOING_ROTATION_P3': _drive14_arm('GOING_ROT', False, 'DIRT_GOING_ROTATION_P3'),
    'DIRT_GOING_ROTATION_MARKET_CONTROL': _drive14_arm('GOING_ROT', True, 'DIRT_GOING_ROTATION_MARKET_CONTROL'),
    'RIDER_SWITCH_AFTER_BACK_P3': _drive14_arm('RIDER', False, 'RIDER_SWITCH_AFTER_BACK_P3'),
    'RIDER_SWITCH_AFTER_BACK_MARKET_CONTROL': _drive14_arm('RIDER', True, 'RIDER_SWITCH_AFTER_BACK_MARKET_CONTROL'),
})

# DRIVE15 (地方/ばんえい Drive 精読タスク J2, 2026-12-07 06時台 JST; profiles/KM_JRA_FORWARD_OOS_PREREG_20261212_DRIVE15.json).
# 記録のみ（指数・重み・正式券面は不変）。どれも動画・資料内の主張で未検証.
#  n105 WIND6_HEAVY_Q1_P3: 発走前の JMA 観測で風速 6m/s 以上のとき、同じレース内で当日馬体重が上位 25%（相対値）の馬.
#       原典は「直線が向かい風のとき」だが、runtime に各場の直線の向きが無いため向きは見ない（ADAPT。風向コードは記録だけ）.
#  n145 FIRST1000_SPRINT_FRONT_P3: 今回 1000m で 1000m 未経験、近走に 1200〜1400m で最初の通過順 2番手以内がある馬.
# 各候補：該当する P3 外を Static 上位から最大2頭 P3 に残す。対照は該当しない P3 外を発走前の公式市場順に同数.
WIND_HEAVY_MS = 6.0


def heavy_q1(runners):
    """レース内で当日馬体重が上位 25%（切り上げ、最低1頭）の馬番の集合。体重の無い馬は数えない."""
    ws = sorted(((r.get('current_body_weight') or 0), k) for k, r in runners.items() if (r.get('current_body_weight') or 0) > 0)
    if len(ws) < 4:
        return set()
    n = -(-len(ws) // 4)
    cut = sorted((w for w, _ in ws), reverse=True)[n - 1]
    return {k for w, k in ws if w >= cut}


def first1000_sprint_front(ctx, r):
    runs = r.get('recent_runs') or []
    if _dist(ctx) != 1000 or not runs or any(_dist(x) == 1000 for x in runs):
        return False
    return any(1200 <= _dist(x) <= 1400 and _first_pos(x) is not None and _first_pos(x) <= 2 for x in runs)


def _drive15_band(f, name, ctx, runners):
    if name == 'WIND_HEAVY':
        w = jma_wind(f)
        if w is None or w < WIND_HEAVY_MS:
            return set()
        return heavy_q1(runners)
    return {k for k, r in runners.items() if first1000_sprint_front(ctx, r)}


def _drive15_picks(f, name, control):
    rc_ = race_card(f)
    mk = market_ranking(f)
    if rc_ is None or mk is None:
        return None
    ctx, runners = rc_
    taken = set(_live(f, 'P3'))
    band = _drive15_band(f, name, ctx, runners)
    hit = [k for k in _static_order(f) if k in band and k not in taken][:DRIVE14_MAX]
    if not hit:
        return None
    ctl = [k for k in mk if k not in band and k not in taken][:len(hit)]
    if len(ctl) != len(hit):
        return None
    return ctl if control else hit


def _drive15_arm(name, control, tag):
    def fn(f):
        picks = _drive15_picks(f, name, control)
        return bool(picks) and _add_thirds(f, picks, tag)
    fn.__name__ = tag.lower()
    return fn


CANDIDATES.update({
    'WIND6_HEAVY_Q1_P3': _drive15_arm('WIND_HEAVY', False, 'WIND6_HEAVY_Q1_P3'),
    'WIND6_HEAVY_Q1_MARKET_CONTROL': _drive15_arm('WIND_HEAVY', True, 'WIND6_HEAVY_Q1_MARKET_CONTROL'),
    'FIRST1000_SPRINT_FRONT_P3': _drive15_arm('FIRST1000', False, 'FIRST1000_SPRINT_FRONT_P3'),
    'FIRST1000_SPRINT_FRONT_MARKET_CONTROL': _drive15_arm('FIRST1000', True, 'FIRST1000_SPRINT_FRONT_MARKET_CONTROL'),
})


# DRIVE16 (地方/ばんえい Drive 精読タスク J2, 2026-12-07 09時台 JST; profiles/KM_JRA_FORWARD_OOS_PREREG_20261212_DRIVE16.json).
# 記録のみ（指数・重み・正式券面は不変）。どちらも動画内の主張で未検証.
#  n284 KANSAI_RAID_P3: 栗東所属（出馬表の trainer_base）で今回が関東の場（東京・中山・福島・新潟）、前走が関西の場
#       （京都・阪神・中京・小倉）で 2〜5着の馬（「関西で5着の馬が関東に遠征すると勝つ」の読み替え）.
#  n163 YOUNG_WEIGHT_GROWTH_P3: 3歳以下で、当日馬体重が近走の馬体重の最大を上回り、前走比 0〜+12kg の馬（若駒の体重増は
#       成長が標準。現行 bodyweight_range_fit の ±6kg 外 CAUTION を成長増として扱う仮説を、役割の候補として記録する ADAPT）.
KANTO_VENUES = {'TKY', 'NKY', 'FKS', 'NGT'}
KANSAI_VENUE_NAMES = {'京都', '阪神', '中京', '小倉'}
YOUNG_GROWTH_MAX_GAIN = 12


def kansai_raid(ctx, r):
    if r.get('trainer_base') != '栗東' or ctx.get('venue_id') not in KANTO_VENUES:
        return False
    runs = r.get('recent_runs') or []
    if not runs or runs[0].get('venue') not in KANSAI_VENUE_NAMES:
        return False
    try:
        fin = int(runs[0].get('finish') or 0)
    except (TypeError, ValueError):
        return False
    return 2 <= fin <= 5


def young_weight_growth(ctx, r):
    try:
        age = int(r.get('age') or 0)
        now = int(r.get('current_body_weight') or 0)
    except (TypeError, ValueError):
        return False
    runs = r.get('recent_runs') or []
    if not (1 <= age <= 3) or now <= 0 or not runs:
        return False
    past = []
    for x in runs:
        try:
            w = int(x.get('body_weight') or 0)
        except (TypeError, ValueError):
            w = 0
        if w > 0:
            past.append(w)
    try:
        last = int(runs[0].get('body_weight') or 0)
    except (TypeError, ValueError):
        last = 0
    if not past or last <= 0:
        return False
    return now > max(past) and 0 <= now - last <= YOUNG_GROWTH_MAX_GAIN


def _drive16_picks(f, name, control):
    rc_ = race_card(f)
    mk = market_ranking(f)
    if rc_ is None or mk is None:
        return None
    ctx, runners = rc_
    rule = kansai_raid if name == 'KANSAI' else young_weight_growth
    taken = set(_live(f, 'P3'))
    band = {k for k, r in runners.items() if rule(ctx, r)}
    hit = [k for k in _static_order(f) if k in band and k not in taken][:DRIVE14_MAX]
    if not hit:
        return None
    ctl = [k for k in mk if k not in band and k not in taken][:len(hit)]
    if len(ctl) != len(hit):
        return None
    return ctl if control else hit


def _drive16_arm(name, control, tag):
    def fn(f):
        picks = _drive16_picks(f, name, control)
        return bool(picks) and _add_thirds(f, picks, tag)
    fn.__name__ = tag.lower()
    return fn


CANDIDATES.update({
    'KANSAI_RAID_P3': _drive16_arm('KANSAI', False, 'KANSAI_RAID_P3'),
    'KANSAI_RAID_MARKET_CONTROL': _drive16_arm('KANSAI', True, 'KANSAI_RAID_MARKET_CONTROL'),
    'YOUNG_WEIGHT_GROWTH_P3': _drive16_arm('YOUNG', False, 'YOUNG_WEIGHT_GROWTH_P3'),
    'YOUNG_WEIGHT_GROWTH_MARKET_CONTROL': _drive16_arm('YOUNG', True, 'YOUNG_WEIGHT_GROWTH_MARKET_CONTROL'),
})

# DRIVE17 (地方/ばんえい Drive 精読タスク J2, 2026-12-07 12時台 JST; profiles/KM_JRA_FORWARD_OOS_PREREG_20261212_DRIVE17.json).
# 記録のみ（指数・重み・正式券面は不変）。どちらも動画内の主張で未検証.
#  n96 LOAD_DIST_LIGHT_P3: 斤量差を距離で馬身に換算する（1600m で 1kg≒1馬身、距離に比例して効く読み替え）。
#       ハンデ戦・別定戦で (出走馬の負担重量の平均 − 自分の負担重量) × 距離/1600 が 2.0 馬身以上の馬。定量・馬齢戦は
#       性別・年齢の減量が能力差の補正なので見ない（ADAPT）.
#  n299 SECOND_UP_P3: 休み明け2戦目の上積み。前走が 70日以上の間隔明けで、前走から今回まで 42日以内、前走 4〜9着かつ
#       勝ち馬との差 0.6秒以内（「直線で詰まって追えなかった」は取得元が無いので僅差負けで読み替える ADAPT）.
LOAD_DIST_BASE_M = 1600
LOAD_DIST_MIN_LENGTHS = 2.0
LOAD_DIST_RULES = {'ハンデ', '別定'}
SECOND_UP_LAYOFF_DAYS = 70
SECOND_UP_MAX_GAP_DAYS = 42
SECOND_UP_MAX_MARGIN = 0.6


def _num(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def load_dist_lengths(ctx, runners):
    """{馬番: 斤量差の馬身換算}（ハンデ・別定のみ、出馬表の負担重量がそろう馬だけ）。"""
    dist = _num(ctx.get('distance_m'))
    if not dist or (ctx.get('weight_rule') or '') not in LOAD_DIST_RULES:
        return {}
    w = {k: _num(r.get('assigned_weight')) for k, r in runners.items()}
    w = {k: v for k, v in w.items() if v}
    if len(w) < 4:
        return {}
    mean = sum(w.values()) / len(w)
    return {k: round((mean - v) * dist / LOAD_DIST_BASE_M, 3) for k, v in w.items()}


def _date(x):
    from datetime import date
    try:
        y, m, d = (int(t) for t in str(x)[:10].split('-'))
        return date(y, m, d)
    except (TypeError, ValueError):
        return None


def second_up(ctx, r):
    runs = r.get('recent_runs') or []
    if len(runs) < 2:
        return False
    today, d0, d1 = _date(ctx.get('race_date')), _date(runs[0].get('date')), _date(runs[1].get('date'))
    if not (today and d0 and d1):
        return False
    if (d0 - d1).days < SECOND_UP_LAYOFF_DAYS or not (0 < (today - d0).days <= SECOND_UP_MAX_GAP_DAYS):
        return False
    fin, mg = _num(runs[0].get('finish')), _num(runs[0].get('margin'))
    return fin is not None and mg is not None and 4 <= fin <= 9 and 0 <= mg <= SECOND_UP_MAX_MARGIN


def _drive17_band(name, ctx, runners):
    if name == 'LOAD':
        return {k for k, v in load_dist_lengths(ctx, runners).items() if v >= LOAD_DIST_MIN_LENGTHS}
    return {k for k, r in runners.items() if second_up(ctx, r)}


def _drive17_picks(f, name, control):
    rc_ = race_card(f)
    mk = market_ranking(f)
    if rc_ is None or mk is None:
        return None
    ctx, runners = rc_
    taken = set(_live(f, 'P3'))
    band = _drive17_band(name, ctx, runners)
    hit = [k for k in _static_order(f) if k in band and k not in taken][:DRIVE14_MAX]
    if not hit:
        return None
    ctl = [k for k in mk if k not in band and k not in taken][:len(hit)]
    if len(ctl) != len(hit):
        return None
    return ctl if control else hit


def _drive17_arm(name, control, tag):
    def fn(f):
        picks = _drive17_picks(f, name, control)
        return bool(picks) and _add_thirds(f, picks, tag)
    fn.__name__ = tag.lower()
    return fn


CANDIDATES.update({
    'LOAD_DIST_LIGHT_P3': _drive17_arm('LOAD', False, 'LOAD_DIST_LIGHT_P3'),
    'LOAD_DIST_LIGHT_MARKET_CONTROL': _drive17_arm('LOAD', True, 'LOAD_DIST_LIGHT_MARKET_CONTROL'),
    'SECOND_UP_P3': _drive17_arm('SECOND', False, 'SECOND_UP_P3'),
    'SECOND_UP_MARKET_CONTROL': _drive17_arm('SECOND', True, 'SECOND_UP_MARKET_CONTROL'),
})

# DRIVE18 (地方/ばんえい Drive 精読タスク J2, 2026-12-07 15時台 JST; profiles/KM_JRA_FORWARD_OOS_PREREG_20261212_DRIVE18.json).
# 記録のみ（指数・重み・正式券面は不変）。動画内の主張で未検証.
#  n306 TIER_DROP_P3: 場の格（関西主場＞関東主場＝関西ローカル＞関東ローカル、動画独自の整理で JRA 公式ではない）を
#       『前走の相手の水準』の代わりに使う ADAPT。前走の場の格が今回より上、前走のクラスが今回以上（どちらも判定できる馬
#       だけ）、前走 2〜5着かつ勝ち馬との差 0.5秒以内。相手の指数の平均は凍結出馬表に無いので見ない（補助の格だけ）.
VENUE_TIER = {'京都': 3, '阪神': 3, '東京': 2, '中山': 2, '中京': 2, '小倉': 2, '福島': 1, '新潟': 1}
VENUE_ID_NAME = {'KYO': '京都', 'HSN': '阪神', 'TKY': '東京', 'NKY': '中山', 'CHK': '中京', 'KKR': '小倉', 'KOK': '小倉',
                 'FKS': '福島', 'NGT': '新潟', 'SAP': '札幌', 'HKD': '函館'}
CLASS_RANK = {'MAIDEN': 0, 'C1': 1, 'C2': 2, 'C3': 3, 'OPEN': 4}
TIER_DROP_MAX_MARGIN = 0.5


def tier_drop(ctx, r):
    cur = VENUE_TIER.get(ctx.get('venue_name') or VENUE_ID_NAME.get(ctx.get('venue_id')))
    runs = r.get('recent_runs') or []
    if cur is None or not runs:
        return False
    last = runs[0]
    prev = VENUE_TIER.get(last.get('venue'))
    if prev is None or prev <= cur:
        return False
    c_now, c_prev = CLASS_RANK.get(class_code(ctx.get('race_class'))), CLASS_RANK.get(class_code(last.get('race_class_text')))
    if c_now is None or c_prev is None or c_prev < c_now:
        return False
    fin, mg = _num(last.get('finish')), _num(last.get('margin'))
    return fin is not None and mg is not None and 2 <= fin <= 5 and 0 <= mg <= TIER_DROP_MAX_MARGIN


def _drive18_picks(f, control):
    rc_ = race_card(f)
    mk = market_ranking(f)
    if rc_ is None or mk is None:
        return None
    ctx, runners = rc_
    taken = set(_live(f, 'P3'))
    band = {k for k, r in runners.items() if tier_drop(ctx, r)}
    hit = [k for k in _static_order(f) if k in band and k not in taken][:DRIVE14_MAX]
    if not hit:
        return None
    ctl = [k for k in mk if k not in band and k not in taken][:len(hit)]
    if len(ctl) != len(hit):
        return None
    return ctl if control else hit


def _drive18_arm(control, tag):
    def fn(f):
        picks = _drive18_picks(f, control)
        return bool(picks) and _add_thirds(f, picks, tag)
    fn.__name__ = tag.lower()
    return fn


CANDIDATES.update({
    'TIER_DROP_P3': _drive18_arm(False, 'TIER_DROP_P3'),
    'TIER_DROP_MARKET_CONTROL': _drive18_arm(True, 'TIER_DROP_MARKET_CONTROL'),
})

# DRIVE19 (地方/ばんえい Drive 精読タスク J2, 2026-12-07 18時台 JST; profiles/KM_JRA_FORWARD_OOS_PREREG_20261212_DRIVE19.json).
# 記録のみ（指数・重み・正式券面は不変）。資料内の主張で未検証（夏は牝馬の成績が上がる・小型が有利という経験則）.
#  n109 SUMMER_LIGHT_FILLY_P3: 7〜9月の芝で、牝馬かつ当日馬体重 450kg 以下。直近の3着以内の走の馬体重があれば、そこから
#       −10kg を下回らない（好走時の体を保っている）。3着以内の走が無い・体重が無い馬はこの条件を見ない（ADAPT）.
#       12月の登録で、最初に発火するのは 2027-07 の開催から.
SUMMER_MONTHS = {7, 8, 9}
SUMMER_LIGHT_MAX_KG = 450
SUMMER_LIGHT_MIN_DIFF_KG = -10


def summer_light_filly(ctx, r):
    d = _date(ctx.get('race_date'))
    if d is None or d.month not in SUMMER_MONTHS or ctx.get('surface') != '芝' or r.get('sex') != '牝':
        return False
    now = _num(r.get('current_body_weight'))
    if now is None or now > SUMMER_LIGHT_MAX_KG:
        return False
    good = [x for x in (r.get('recent_runs') or []) if (_num(x.get('finish')) or 99) <= 3 and _num(x.get('body_weight'))]
    return not good or now - _num(good[0]['body_weight']) >= SUMMER_LIGHT_MIN_DIFF_KG


def _drive19_picks(f, control):
    rc_ = race_card(f)
    mk = market_ranking(f)
    if rc_ is None or mk is None:
        return None
    ctx, runners = rc_
    taken = set(_live(f, 'P3'))
    band = {k for k, r in runners.items() if summer_light_filly(ctx, r)}
    hit = [k for k in _static_order(f) if k in band and k not in taken][:DRIVE14_MAX]
    if not hit:
        return None
    ctl = [k for k in mk if k not in band and k not in taken][:len(hit)]
    if len(ctl) != len(hit):
        return None
    return ctl if control else hit


def _drive19_arm(control, tag):
    def fn(f):
        picks = _drive19_picks(f, control)
        return bool(picks) and _add_thirds(f, picks, tag)
    fn.__name__ = tag.lower()
    return fn


CANDIDATES.update({
    'SUMMER_LIGHT_FILLY_P3': _drive19_arm(False, 'SUMMER_LIGHT_FILLY_P3'),
    'SUMMER_LIGHT_FILLY_MARKET_CONTROL': _drive19_arm(True, 'SUMMER_LIGHT_FILLY_MARKET_CONTROL'),
})

# DRIVE20 (地方/ばんえい Drive 精読タスク J2, 2026-12-07 21時台 JST; profiles/KM_JRA_FORWARD_OOS_PREREG_20261212_DRIVE20.json).
# 記録のみ（指数・重み・正式券面は不変）。動画内の主張で未検証（長距離型の血統の馬は短距離の新馬で負けても延長で変わる）.
#  n166 DEBUT_SPRINT_EXTEND_P3: 今回が2戦目（career_record.starts == 1、前走が1走だけ）で、初戦が 1400m 以下・6着以下、
#       今回の距離が初戦 +200m 以上。父の産駒の好走距離の中央値（≥1800m）は凍結出馬表に無いので見ない（ADAPT）.
DEBUT_SPRINT_MAX_M = 1400
DEBUT_BEATEN_MIN_FINISH = 6
DEBUT_EXTEND_MIN_M = 200


def debut_sprint_extend(ctx, r):
    runs = r.get('recent_runs') or []
    starts = _num((r.get('career_record') or {}).get('starts'))
    if starts != 1 or len(runs) != 1:
        return False
    first, today = runs[0], _dist(ctx)
    d0, fin = _dist(first), _num(first.get('finish'))
    if not d0 or not today or fin is None:
        return False
    return d0 <= DEBUT_SPRINT_MAX_M and fin >= DEBUT_BEATEN_MIN_FINISH and today >= d0 + DEBUT_EXTEND_MIN_M


def _drive20_picks(f, control):
    rc_ = race_card(f)
    mk = market_ranking(f)
    if rc_ is None or mk is None:
        return None
    ctx, runners = rc_
    taken = set(_live(f, 'P3'))
    band = {k for k, r in runners.items() if debut_sprint_extend(ctx, r)}
    hit = [k for k in _static_order(f) if k in band and k not in taken][:DRIVE14_MAX]
    if not hit:
        return None
    ctl = [k for k in mk if k not in band and k not in taken][:len(hit)]
    if len(ctl) != len(hit):
        return None
    return ctl if control else hit


def _drive20_arm(control, tag):
    def fn(f):
        picks = _drive20_picks(f, control)
        return bool(picks) and _add_thirds(f, picks, tag)
    fn.__name__ = tag.lower()
    return fn


CANDIDATES.update({
    'DEBUT_SPRINT_EXTEND_P3': _drive20_arm(False, 'DEBUT_SPRINT_EXTEND_P3'),
    'DEBUT_SPRINT_EXTEND_MARKET_CONTROL': _drive20_arm(True, 'DEBUT_SPRINT_EXTEND_MARKET_CONTROL'),
})

# DRIVE21 (地方/ばんえい Drive 精読タスク J2, 2026-12-08 03時台 JST; profiles/KM_JRA_FORWARD_OOS_PREREG_20261212_DRIVE21.json).
# 記録のみ（指数・重み・正式券面は不変）。動画内の主張で未検証（前崩れの展開で先行して踏ん張った馬は次走で評価を上げる）.
#  n298 FRONT_HELD_COLLAPSE_P3: 凍結出馬表には前走の他馬の位置が無いので、prediction_cutoff 以前に凍結された他レースの
#       出馬表の近走から同じ前走（日付・場・芝ダ・距離・クラス表記・頭数）の馬を集めて前走のレース単位の形を判定する（ADAPT）.
COLLAPSE_MIN_TOP3_SEEN = 2
COLLAPSE_BACK_FRAC = 0.5
HELD_FRONT_FRAC = 0.4
HELD_MAX_FINISH = 6


def _run_key(x):
    return (x.get('date'), x.get('venue'), x.get('surface'), x.get('distance_m'), x.get('race_class_text'), x.get('field_size'))


def _last_corner(x):
    pp = [v for v in (x.get('passing_positions') or []) if v is not None]
    return pp[-1] if pp else None


_PEER_CACHE = {}


def peer_runs_index(root=ROOT):
    """[(freeze_at, run_key, horse_id, finish, last_corner)] from every stored formal request snapshot (cached per root)."""
    key = str(root)
    if key not in _PEER_CACHE:
        rows = []
        for p in sorted(glob.glob(str(root / 'runtime/requests/KM-JRA-*-LIVE-R1-FORMAL.json'))):
            try:
                ss = _load_slim_snapshot(Path(p))
                fz = _dt(ss['source_freeze_at'])
            except (KeyError, TypeError, ValueError, OSError):
                continue
            for r in ((ss.get('jra_official_race_card_detail') or {}).get('runners') or []):
                hid = r.get('horse_profile_token') or r.get('horse_name')
                for x in r.get('recent_runs') or []:
                    rows.append((fz, _run_key(x), hid, _num(x.get('finish')), _last_corner(x)))
        _PEER_CACHE[key] = rows
    return _PEER_CACHE[key]


def prior_race_collapsed(run_key, cutoff, peers):
    """True when >=2 top-3 finishers of the prior race are visible (snapshots frozen at or before cutoff) and all of them
    were behind half the field at the last corner."""
    n = run_key[5]
    if not n:
        return False
    seen = {}
    for fz, k, hid, fin, lc in peers:
        if k == run_key and fz <= cutoff and fin is not None and lc is not None:
            seen[hid] = (fin, lc)
    top = [lc for fin, lc in seen.values() if fin <= 3]
    return len(top) >= COLLAPSE_MIN_TOP3_SEEN and all(lc > COLLAPSE_BACK_FRAC * n for lc in top)


def front_held_collapse(r, cutoff, peers):
    runs = r.get('recent_runs') or []
    if not runs:
        return False
    last = runs[0]
    n, lc, fin = _field(last), _last_corner(last), _num(last.get('finish'))
    if not n or lc is None or fin is None or lc > HELD_FRONT_FRAC * n or fin > HELD_MAX_FINISH:
        return False
    return prior_race_collapsed(_run_key(last), cutoff, peers)


def _drive21_picks(f, control):
    rc_ = race_card(f)
    mk = market_ranking(f)
    if rc_ is None or mk is None:
        return None
    try:
        cutoff = _dt(f['prediction_cutoff'])
    except (KeyError, TypeError, ValueError):
        return None
    peers = peer_runs_index()
    _, runners = rc_
    taken = set(_live(f, 'P3'))
    band = {k for k, r in runners.items() if front_held_collapse(r, cutoff, peers)}
    hit = [k for k in _static_order(f) if k in band and k not in taken][:DRIVE14_MAX]
    if not hit:
        return None
    ctl = [k for k in mk if k not in band and k not in taken][:len(hit)]
    if len(ctl) != len(hit):
        return None
    return ctl if control else hit


def _drive21_arm(control, tag):
    def fn(f):
        picks = _drive21_picks(f, control)
        return bool(picks) and _add_thirds(f, picks, tag)
    fn.__name__ = tag.lower()
    return fn


CANDIDATES.update({
    'FRONT_HELD_COLLAPSE_P3': _drive21_arm(False, 'FRONT_HELD_COLLAPSE_P3'),
    'FRONT_HELD_COLLAPSE_MARKET_CONTROL': _drive21_arm(True, 'FRONT_HELD_COLLAPSE_MARKET_CONTROL'),
})

# DRIVE22 (地方/ばんえい Drive 精読タスク J2, 2026-12-08 06時台 JST; profiles/KM_JRA_FORWARD_OOS_PREREG_20261212_DRIVE22.json).
# 記録のみ（指数・重み・正式券面は不変）。資料内の主張で未検証（初距離・初ダートは不確実性として ZAI-WIN を自動減点しない、
# 芝上位クラスの初ダートは1着候補を再監査する）.
#  n145 後半 FIRST_DIRT_UPPER_TURF_P3: 今回ダートで今回のクラスが 2勝クラス以上（C2/C3/OPEN）、近走がすべて芝、前走のクラスが
#       今回以上。『1着候補の再監査』は役割版として P3 外の該当馬を3列目に残す形に読み替える（ADAPT）。DRIVE01 の
#       P3_FIRST_DIRT_BIG_OUTER_FRONT（馬体重・外枠・先行の条件つき）とは別案で、クラスだけで判定する.
FIRST_DIRT_MIN_CLASS = 2


def first_dirt_upper_turf(ctx, r):
    runs = r.get('recent_runs') or []
    if ctx.get('surface') != 'ダ' or not runs or any(x.get('surface') != '芝' for x in runs):
        return False
    c_now = CLASS_RANK.get(class_code(ctx.get('race_class')))
    c_prev = CLASS_RANK.get(class_code(runs[0].get('race_class_text')))
    return c_now is not None and c_prev is not None and c_now >= FIRST_DIRT_MIN_CLASS and c_prev >= c_now


def _drive22_picks(f, control):
    rc_ = race_card(f)
    mk = market_ranking(f)
    if rc_ is None or mk is None:
        return None
    ctx, runners = rc_
    taken = set(_live(f, 'P3'))
    band = {k for k, r in runners.items() if first_dirt_upper_turf(ctx, r)}
    hit = [k for k in _static_order(f) if k in band and k not in taken][:DRIVE14_MAX]
    if not hit:
        return None
    ctl = [k for k in mk if k not in band and k not in taken][:len(hit)]
    if len(ctl) != len(hit):
        return None
    return ctl if control else hit


def _drive22_arm(control, tag):
    def fn(f):
        picks = _drive22_picks(f, control)
        return bool(picks) and _add_thirds(f, picks, tag)
    fn.__name__ = tag.lower()
    return fn


CANDIDATES.update({
    'FIRST_DIRT_UPPER_TURF_P3': _drive22_arm(False, 'FIRST_DIRT_UPPER_TURF_P3'),
    'FIRST_DIRT_UPPER_TURF_MARKET_CONTROL': _drive22_arm(True, 'FIRST_DIRT_UPPER_TURF_MARKET_CONTROL'),
})


# DRIVE23 (地方/ばんえい Drive 精読タスク J2, 2026-12-08 09時台 JST; profiles/KM_JRA_FORWARD_OOS_PREREG_20261212_DRIVE23.json).
# 記録のみ（指数・重み・正式券面は不変）。資料内の主張で未検証（初ブリンカーは一変の材料）.
#  n115 BLINKER_FIRST_P3: 出馬表の装着申告は取得済みだが過去の装着履歴のアダプターが無い。prediction_cutoff 以前に凍結された
#       保存済みの公式出馬表（LIVE-R1-FORMAL）の装着申告を馬ごとに集め、前走の出馬表で申告なし・それ以前にも申告を見ていない
#       馬だけを『初ブリンカー』とする（保存範囲外の過去の装着は見えないので、前走の出馬表が保存されている馬に限る ADAPT）.
_BLINKER_CACHE = {}


def blinker_history_index(root=ROOT):
    """{horse_token: [(freeze_at, race_date, venue_name, blinker_declared)]} from every stored formal request snapshot."""
    key = str(root)
    if key not in _BLINKER_CACHE:
        idx = {}
        for p in sorted(glob.glob(str(root / 'runtime/requests/KM-JRA-*-LIVE-R1-FORMAL.json'))):
            try:
                ss = _load_slim_snapshot(Path(p))
                fz = _dt(ss['source_freeze_at'])
            except (KeyError, TypeError, ValueError, OSError):
                continue
            card = ss.get('jra_official_race_card_detail') or {}
            eq = ss.get('jra_official_equipment_declarations') or {}
            if not eq.get('complete'):
                continue
            ctx = card.get('race_context') or {}
            decl = eq.get('runners') or {}
            for r in card.get('runners') or []:
                hid = r.get('horse_profile_token') or r.get('horse_name')
                d = decl.get(str(r.get('horse_no')))
                if hid and d and isinstance(d.get('blinker_declared'), bool):
                    idx.setdefault(hid, []).append((fz, ctx.get('race_date'), ctx.get('venue_name'), d['blinker_declared']))
        _BLINKER_CACHE[key] = idx
    return _BLINKER_CACHE[key]


def equipment_declarations(f, root=ROOT):
    """{horse_no: blinker_declared} from the official equipment declarations frozen before the cutoff, else None."""
    eq = (_request_snapshot(f, root) or {}).get('jra_official_equipment_declarations') or {}
    if not eq.get('complete'):
        return None
    return {str(k): v.get('blinker_declared') for k, v in (eq.get('runners') or {}).items()}


def blinker_first(r, declared_now, cutoff, hist, race_date=None):
    """Blinker declared now; the previous run's stored card (same date and venue, frozen by cutoff) had no declaration,
    and no stored card of an earlier race (frozen by cutoff) ever showed a declaration for this horse. Cards of the
    current race day (the current card itself) are not history."""
    runs = r.get('recent_runs') or []
    if declared_now is not True or not runs:
        return False
    rows = [h for h in hist.get(r.get('horse_profile_token') or r.get('horse_name')) or []
            if h[0] <= cutoff and (race_date is None or (h[1] or '') < race_date)]
    if any(h[3] for h in rows):
        return False
    last = runs[0]
    return any(h[1] == last.get('date') and h[2] == last.get('venue') and h[3] is False for h in rows)


def _drive23_picks(f, control):
    rc_ = race_card(f)
    mk = market_ranking(f)
    eq = equipment_declarations(f)
    if rc_ is None or mk is None or eq is None:
        return None
    try:
        cutoff = _dt(f['prediction_cutoff'])
    except (KeyError, TypeError, ValueError):
        return None
    hist = blinker_history_index()
    ctx, runners = rc_
    taken = set(_live(f, 'P3'))
    band = {k for k, r in runners.items() if blinker_first(r, eq.get(k), cutoff, hist, ctx.get('race_date'))}
    hit = [k for k in _static_order(f) if k in band and k not in taken][:DRIVE14_MAX]
    if not hit:
        return None
    ctl = [k for k in mk if k not in band and k not in taken][:len(hit)]
    if len(ctl) != len(hit):
        return None
    return ctl if control else hit


def _drive23_arm(control, tag):
    def fn(f):
        picks = _drive23_picks(f, control)
        return bool(picks) and _add_thirds(f, picks, tag)
    fn.__name__ = tag.lower()
    return fn


CANDIDATES.update({
    'BLINKER_FIRST_P3': _drive23_arm(False, 'BLINKER_FIRST_P3'),
    'BLINKER_FIRST_MARKET_CONTROL': _drive23_arm(True, 'BLINKER_FIRST_MARKET_CONTROL'),
})


# DRIVE24 (地方/ばんえい Drive 精読タスク J2, 2026-12-08 15時台 JST; profiles/KM_JRA_FORWARD_OOS_PREREG_20261212_DRIVE24.json).
# 記録のみ（指数・重み・正式券面は不変）。資料内の主張で未検証（未経験条件〔初コース・初距離・初の長期休養明け〕は UNKNOWN で
# 中立とし CAUTION にしない）.
#  n135 FIRST_LONG_LAYOFF_P3: 三つのうち『初の長期休養明け』を扱う（初距離・初ダートは DRIVE22・DRIVE01 で別案）。今回の
#       race_date と前走の日付の差が 180日以上、見える近走（recent_runs、最大5走程度）の間の間隔がすべて 180日未満。休養明けを
#       減点しない＝P3 外の該当馬を3列目に残す形に読み替える（ADAPT）。近走が1走だけの馬は過去の間隔が見えないので対象外.
LONG_LAYOFF_DAYS = 180


def _days(a, b):
    from datetime import date
    try:
        return (date.fromisoformat(str(a)[:10]) - date.fromisoformat(str(b)[:10])).days
    except (TypeError, ValueError):
        return None


def first_long_layoff(ctx, r):
    runs = r.get('recent_runs') or []
    if len(runs) < 2:
        return False
    gap = _days(ctx.get('race_date'), runs[0].get('date'))
    if gap is None or gap < LONG_LAYOFF_DAYS:
        return False
    prev = [_days(runs[i].get('date'), runs[i + 1].get('date')) for i in range(len(runs) - 1)]
    return all(g is not None and 0 <= g < LONG_LAYOFF_DAYS for g in prev)


def _drive24_picks(f, control):
    rc_ = race_card(f)
    mk = market_ranking(f)
    if rc_ is None or mk is None:
        return None
    ctx, runners = rc_
    taken = set(_live(f, 'P3'))
    band = {k for k, r in runners.items() if first_long_layoff(ctx, r)}
    hit = [k for k in _static_order(f) if k in band and k not in taken][:DRIVE14_MAX]
    if not hit:
        return None
    ctl = [k for k in mk if k not in band and k not in taken][:len(hit)]
    if len(ctl) != len(hit):
        return None
    return ctl if control else hit


def _drive24_arm(control, tag):
    def fn(f):
        picks = _drive24_picks(f, control)
        return bool(picks) and _add_thirds(f, picks, tag)
    fn.__name__ = tag.lower()
    return fn


CANDIDATES.update({
    'FIRST_LONG_LAYOFF_P3': _drive24_arm(False, 'FIRST_LONG_LAYOFF_P3'),
    'FIRST_LONG_LAYOFF_MARKET_CONTROL': _drive24_arm(True, 'FIRST_LONG_LAYOFF_MARKET_CONTROL'),
})



# DRIVE25 (地方/ばんえい Drive 精読タスク J2, 2026-12-08 18時台 JST; profiles/KM_JRA_FORWARD_OOS_PREREG_20261212_DRIVE25.json).
# 記録のみ（指数・重み・正式券面は不変）。資料内の主張で未検証.
#  n135 FIRST_COURSE_P3: 未経験条件三つのうち『初コース』を扱う（初の長期休養明けは DRIVE24、初ダート・初距離は DRIVE22・DRIVE01）。
#       コース＝場（venue_name）×芝ダ。見える近走（recent_runs、2走以上）のどれも今回と同じ場・同じ芝ダでない。場・芝ダの
#       どちらかが欠けている近走があれば判定しない（観測できない初は数えない）。初コースを減点しない＝P3 外の該当馬を3列目に
#       残す形に読み替える（ADAPT）.
def first_course(ctx, r):
    runs = r.get('recent_runs') or []
    venue, surface = ctx.get('venue_name'), ctx.get('surface')
    if len(runs) < 2 or not venue or not surface:
        return False
    if any(not x.get('venue') or not x.get('surface') for x in runs):
        return False
    return not any(x['venue'] == venue and x['surface'] == surface for x in runs)


def _drive25_picks(f, control):
    rc_ = race_card(f)
    mk = market_ranking(f)
    if rc_ is None or mk is None:
        return None
    ctx, runners = rc_
    taken = set(_live(f, 'P3'))
    band = {k for k, r in runners.items() if first_course(ctx, r)}
    hit = [k for k in _static_order(f) if k in band and k not in taken][:DRIVE14_MAX]
    if not hit:
        return None
    ctl = [k for k in mk if k not in band and k not in taken][:len(hit)]
    if len(ctl) != len(hit):
        return None
    return ctl if control else hit


def _drive25_arm(control, tag):
    def fn(f):
        picks = _drive25_picks(f, control)
        return bool(picks) and _add_thirds(f, picks, tag)
    fn.__name__ = tag.lower()
    return fn


CANDIDATES.update({
    'FIRST_COURSE_P3': _drive25_arm(False, 'FIRST_COURSE_P3'),
    'FIRST_COURSE_MARKET_CONTROL': _drive25_arm(True, 'FIRST_COURSE_MARKET_CONTROL'),
})

# DRIVE26 (地方/ばんえい Drive 精読タスク J1, 2026-12-14 03時台 JST; profiles/KM_JRA_FORWARD_OOS_PREREG_20261219_DRIVE26.json).
# 記録のみ（指数・重み・正式券面は不変）。資料内の所見で未検証.
#  n190 SOLO_W_HIGH_ASI_STATIC2: 単独W×高ASI（>=75）は外れが集中する型という所見。W_PLUS_STATIC2（単独Wなら常に Static2位を足す）の
#       高ASI の層だけを事前登録の別アームにする。ZAI_WIN 2位＝Static 2位（static ranking は ZAI_WIN 順）。対照は同じレースで
#       W 外かつ Static2位でない発走前市場の最上位1頭（同数1頭）を足す.
DRIVE26_ASI_MIN = 75.0


def solo_w_asi(f):
    """DRIVE26 only: a finite, in-range ASI from the frozen single-head case."""
    from math import isfinite
    if len(_live(f, 'W')) != 1:
        return None
    try:
        raw = f['static_prediction']['aki_jra_v21']['axes']['ASI']
        if isinstance(raw, bool):
            return None
        asi = float(raw)
    except (KeyError, TypeError, ValueError, OverflowError):
        return None
    return asi if isfinite(asi) and 0 <= asi <= 100 else None


def _drive26_bound_snapshot(f, root):
    """Offline DRIVE26 only. Match the snapshot to this FINAL before consuming a rank."""
    from formal_request_validator import validate_source_snapshot
    from math import isfinite

    def finite(value):
        result = float(value)
        if not isfinite(result):
            raise ValueError("non-finite request")
        return result

    rid = f['race_id']
    if not isinstance(rid, str) or not _re.fullmatch(r'[A-Za-z0-9_-]+', rid):
        return None
    # A later request can replace the file under the same name. Read a single
    # version and retain the observation only from the object actually validated.
    path = root / 'runtime/requests' / (rid + '-LIVE-R1-FORMAL.json')
    req = json.loads(path.read_text(encoding='utf-8'), parse_constant=finite, parse_float=finite)
    ss = req['source_snapshot']
    if req['race_id'] != rid or ss['race_id'] != rid:
        return None
    cutoff = _dt(f['prediction_cutoff'])
    if (cutoff.utcoffset() is None or _dt(req['prediction_cutoff']) != cutoff
            or _dt(ss['prediction_cutoff']) != cutoff):
        return None
    ref = f['source_snapshot_sha256']
    if (not isinstance(ref, str) or not ref or req['source_snapshot_sha256'] != ref
            or validate_source_snapshot(req)['source_snapshot_sha256'] != ref):
        return None
    m = ss['jra_official_market_observation']
    if m.get('official') is not True or m.get('race_id', rid) != rid:
        return None
    if m.get('source_detail_sha256') != ss.get('jra_official_race_card_detail_sha256'):
        return None
    for k in ('runner_count', 'observed_runner_count'):
        if k in m and (type(m[k]) is not int or m[k] != len(m['runners'])):
            return None
    for row in m['runners']:
        if 'horse_no' in row and (type(row['horse_no']) not in (str, int)
                                  or str(row['horse_no']) != str(row['runner_id'])):
            return None
    return ss


def _drive26_market(f, root=ROOT):
    """Only DRIVE26. The observation and its containing snapshot must both qualify."""
    try:
        ss = _drive26_bound_snapshot(f, root)
        if not isinstance(ss, dict):
            return None
        m = ss['jra_official_market_observation']
        if m.get('status') != 'PASS':
            return None
        capture = _dt(m['captured_at'])
        frozen = _dt(ss['source_freeze_at'])
        cutoff = _dt(f['prediction_cutoff'])
        if any(d.utcoffset() is None for d in (capture, frozen, cutoff)) or not capture <= frozen <= cutoff:
            return None
        active = [str(h) for h in f['static_prediction']['ranking']]
        records = m['runners']
        if not isinstance(records, list) or len(records) != len(active):
            return None
        positions = {}
        for row in records:
            idx = row['popularity_rank']
            rid = row['runner_id']
            if (type(idx) is not int or type(rid) not in (int, str) or not 1 <= idx <= len(active)
                    or idx in positions):
                return None
            positions[idx] = str(rid)
        if len(set(active)) != len(active) or set(positions.values()) != set(active):
            return None
        return [positions[i] for i in range(1, len(active) + 1)]
    except (KeyError, TypeError, ValueError, OverflowError, OSError, AttributeError, RecursionError):
        return None


def _drive26_picks(f, control):
    asi = solo_w_asi(f)
    if asi is None or asi < DRIVE26_ASI_MIN:
        return None
    W = _live(f, 'W')
    order = f['static_prediction'].get('ranking')
    if not isinstance(order, list) or any(type(x) not in (int, str) or not str(x).strip() for x in order):
        return None
    rank = [str(r) for r in order]
    roster = [str(x['runner_id']) for x in f['role_registry'] if x['column'] == 'W']
    # At >=75 the top W must be the aligned ZAI_WIN leader on this R56 path.
    # Quarantine contradictions instead of silently testing a different pair.
    if (len(rank) < 3 or len(set(rank)) != len(rank) or rank[0] != W[0]
            or sorted(roster) != sorted(rank)):
        return None
    hit = rank[1]
    mk = _drive26_market(f)
    if not mk or len(set(mk)) != len(mk) or not set(mk).issubset(rank):
        return None
    ctl = next((r for r in mk if r not in W and r != hit), None)
    if ctl is None:
        return None
    return [ctl] if control else [hit]


def _drive26_arm(control, tag):
    def fn(f):
        picks = _drive26_picks(f, control)
        return bool(picks) and _add_heads(f, picks, tag)
    fn.__name__ = tag.lower()
    return fn


CANDIDATES.update({
    'SOLO_W_HIGH_ASI_STATIC2': _drive26_arm(False, 'SOLO_W_HIGH_ASI_STATIC2'),
    'SOLO_W_HIGH_ASI_MARKET_CONTROL': _drive26_arm(True, 'SOLO_W_HIGH_ASI_MARKET_CONTROL'),
})

# DRIVE27 (地方/ばんえい Drive 精読タスク J1, 2026-12-14 06時台 JST; profiles/KM_JRA_FORWARD_OOS_PREREG_20261219_DRIVE27.json).
# 記録のみ（指数・重み・役割・正式券面は不変）。資料内の所見で未検証.
#  n175 ROLE_FORMATION_2X3X4: 1レースに点数を集中させて全損した所見から、役割は正式のまま券面だけを
#       W 上位2頭（Static 順）×P2 上位3頭の馬単＋W×P2×P3 上位4頭の三連単フォーメーション（重複除外、各100円）に置き換える。
#       30点を超えたら見送り（2×3＋2×3×4＝30 が上限なので通常は超えない）。対照は同じレースで本番券面を
#       券種別の点数比を保ったまま候補と同じ点数に縮小（各券種内は CORE 層→本番の順で残す）.
DRIVE27_W, DRIVE27_P2, DRIVE27_P3, DRIVE27_CAP = 2, 3, 4, 30


def _static_sorted(f, ids):
    rank = [str(r) for r in (f.get('static_prediction') or {}).get('ranking') or []]
    pos = {r: i for i, r in enumerate(rank)}
    return sorted(ids, key=lambda r: (pos.get(r, len(rank)), ids.index(r)))


def drive27_formation(f):
    """Formation tickets from the formal roles, or None when no ticket forms / over the cap."""
    W = _static_sorted(f, _live(f, 'W'))[:DRIVE27_W]
    P2 = _static_sorted(f, _live(f, 'P2'))[:DRIVE27_P2]
    P3 = _static_sorted(f, _live(f, 'P3'))[:DRIVE27_P3]
    tk = []
    for h in W:
        for s2 in P2:
            if s2 == h:
                continue
            tk.append({'bet_type': 'EXACTA', 'selection': [int(h), int(s2)], 'stake': 100, 'orientation': f'{h}>{s2}',
                       'mec_tier': 'CORE', 'coverage_ids': [f'ORDERED_PAIR:{h}>{s2}'], 'mec_reason': 'DRIVE27_FORMATION'})
    for h in W:
        for s2 in P2:
            for t in P3:
                if len({h, s2, t}) < 3:
                    continue
                tk.append({'bet_type': 'TRIFECTA', 'selection': [int(h), int(s2), int(t)], 'stake': 100,
                           'orientation': f'{h}>{s2}>{t}', 'mec_tier': 'CORE',
                           'coverage_ids': [f'EXACT_THIRD:{h}>{s2}>{t}'], 'mec_reason': 'DRIVE27_FORMATION'})
    if not tk or len(tk) > DRIVE27_CAP:
        return None
    return tk


def drive27_proportional(tickets, n):
    """Shrink Production tickets to n points keeping the bet-type mix (largest remainder); CORE first within a type."""
    if n <= 0 or len(tickets) < n:
        return None
    by = {}
    for i, t in enumerate(tickets):
        by.setdefault(t.get('bet_type'), []).append(i)
    tot = len(tickets)
    quota = {b: n * len(ix) / tot for b, ix in by.items()}
    take = {b: int(q) for b, q in quota.items()}
    rest = n - sum(take.values())
    for b in sorted(by, key=lambda b: (-(quota[b] - take[b]), list(by).index(b)))[:rest]:
        take[b] += 1
    keep = []
    for b, ix in by.items():
        order = sorted(ix, key=lambda i: (tickets[i].get('mec_tier') != 'CORE', i))
        keep += order[:take[b]]
    return [dict(tickets[i], stake=100) for i in sorted(keep)]


def _drive27_arm(control, tag):
    def fn(f):
        prod = (f.get('final_ticket') or {}).get('tickets') or []
        form = drive27_formation(f)
        if not prod or form is None:
            return False
        ctl = drive27_proportional(prod, len(form))
        if ctl is None:
            return False
        f['_replace_tickets'] = ctl if control else form
        return True
    fn.__name__ = tag.lower()
    return fn


CANDIDATES.update({
    'ROLE_FORMATION_2X3X4': _drive27_arm(False, 'ROLE_FORMATION_2X3X4'),
    'PROD_PROPORTIONAL_SAME_COUNT_CONTROL': _drive27_arm(True, 'PROD_PROPORTIONAL_SAME_COUNT_CONTROL'),
})


# DRIVE28 (地方/ばんえい Drive 精読タスク J1, 2026-12-14 09時台 JST; profiles/KM_JRA_FORWARD_OOS_PREREG_20261219_DRIVE28.json).
# 記録のみ（指数・重み・正式券面は不変）。資料内の所見で未検証.
#  n173 W2_STATIC_TOP3_FILL: 第一失敗は W の取りこぼしが支配的（署名済み有償33R で W24）。所見の挑戦者『Static Top3 のうち W 未選出の
#       最上位1頭を W2 として加え、馬単は W→P2・W2→P2』を、単独W（既存 W_PLUS_STATIC2／DRIVE26 が担う）と重ならない
#       『正式 W がちょうど2頭』の層に限って事前登録する。対照は同じレースで W 外・追加馬以外の発走前市場最上位1頭.
def _drive28_picks(f, control):
    W = _live(f, 'W')
    if len(W) != 2:
        return None
    top3 = [str(r) for r in ((f.get('static_prediction') or {}).get('ranking') or [])][:3]
    hit = next((r for r in top3 if r not in W), None)
    mk = market_ranking(f)
    if hit is None or mk is None:
        return None
    ctl = next((r for r in mk if r not in W and r != hit), None)
    if ctl is None:
        return None
    return [ctl] if control else [hit]


def _drive28_arm(control, tag):
    def fn(f):
        picks = _drive28_picks(f, control)
        return bool(picks) and _add_heads(f, picks, tag)
    fn.__name__ = tag.lower()
    return fn


CANDIDATES.update({
    'W2_STATIC_TOP3_FILL': _drive28_arm(False, 'W2_STATIC_TOP3_FILL'),
    'W2_STATIC_TOP3_MARKET_CONTROL': _drive28_arm(True, 'W2_STATIC_TOP3_MARKET_CONTROL'),
})

# DRIVE29 (地方/ばんえい Drive 精読タスク J1, 2026-12-14 12時台 JST; profiles/KM_JRA_FORWARD_OOS_PREREG_20261219_DRIVE29.json).
# 記録のみ（指数・重み・役割・正式券面は不変）。資料内の所見で未検証.
#  n139 LOWPAY_STRUCT_HALF_WIDTH: 『少頭数・人気集中・モデル収束時に点数幅が配当構造に対して過大でないか（EV 計算せず・人気で消さない）』。
#       低配当構造のレースで本番券面を半分の点数に縮小する（券種比を保ち、各券種内は CORE 層→本番の順。人気・オッズでは選ばない）。
#       対照は同じ縮小規則を低配当構造でないレースに当てる（同じ候補数 1）。評価は『縮小による純損益の変化』を両層で比べる差の差.
DRIVE29_FIELD_MAX, DRIVE29_FAV_ODDS_MAX, DRIVE29_MIN_TICKETS = 10, 2.0, 8


def market_structure(f, root=ROOT):
    """(official runner count, lowest win odds) captured before the prediction cutoff, else None."""
    import datetime as dt
    rq = root / 'runtime/requests' / f"{f['race_id']}-LIVE-R1-FORMAL.json"
    if not rq.exists():
        return None
    m = _load_slim_snapshot(rq).get('jra_official_market_observation') or {}
    try:
        if m.get('status') != 'PASS' or dt.datetime.fromisoformat(m['captured_at']) > dt.datetime.fromisoformat(f['prediction_cutoff']):
            return None
    except (KeyError, TypeError, ValueError):
        return None
    odds = [r.get('win_odds') for r in m.get('runners') or []]
    odds = [float(o) for o in odds if isinstance(o, (int, float)) and o > 0]
    n = m.get('runner_count') or len(m.get('runners') or [])
    if not odds or not n:
        return None
    return int(n), min(odds)


def drive29_low_payout(struct):
    n, fav = struct
    return n <= DRIVE29_FIELD_MAX or fav <= DRIVE29_FAV_ODDS_MAX


def drive29_half(tickets):
    """Production tickets halved (ceil) keeping the bet-type mix, CORE first within a type, original stakes."""
    if len(tickets) < DRIVE29_MIN_TICKETS:
        return None
    k = (len(tickets) + 1) // 2
    kept = drive27_proportional(tickets, k)
    if kept is None:
        return None
    pool = {}
    for t in tickets:
        pool.setdefault((t.get('bet_type'), tuple(t.get('selection') or [])), []).append(t)
    out = []
    for t in kept:
        out.append(dict(pool[(t.get('bet_type'), tuple(t.get('selection') or []))].pop(0)))
    return out


def _drive29_arm(control, tag):
    def fn(f):
        prod = (f.get('final_ticket') or {}).get('tickets') or []
        st = market_structure(f)
        if not prod or st is None or drive29_low_payout(st) == control:
            return False
        half = drive29_half(prod)
        if half is None:
            return False
        f['_replace_tickets'] = half
        return True
    fn.__name__ = tag.lower()
    return fn


CANDIDATES.update({
    'LOWPAY_STRUCT_HALF_WIDTH': _drive29_arm(False, 'LOWPAY_STRUCT_HALF_WIDTH'),
    'NONLOWPAY_HALF_WIDTH_CONTROL': _drive29_arm(True, 'NONLOWPAY_HALF_WIDTH_CONTROL'),
})

# DRIVE30 (地方/ばんえい Drive 精読タスク J1, 2026-12-14 15時台 JST; profiles/KM_JRA_FORWARD_OOS_PREREG_20261219_DRIVE30.json).
# 記録のみ（指数・重み・役割・正式券面は不変）。資料内の所見で未検証.
#  n172 『Tail（汎用の押さえ）の限界効率が低い。層ごとの限界 PFS を毎レース記録する』。中央本番の MEC 層は CORE / PROTECTION のみ
#       （TAIL 層は無い。将来 TAIL が付けば同じく外側に数える）なので、外側の層を外した券面を候補、同じ点数を CORE 層の末尾から外した券面を対照とする。
#       層の限界 PFS＝(本番払戻−アーム払戻)/(本番投資−アーム投資)。賭金は元のまま、点数・投資は減るだけ.
DRIVE30_OUTER = ('PROTECTION', 'TAIL')  # 外側の層。層名の無い票は CORE 側に数える


def drive30_split(tickets):
    prot = [i for i, t in enumerate(tickets) if t.get('mec_tier') in DRIVE30_OUTER]
    core = [i for i, t in enumerate(tickets) if t.get('mec_tier') not in DRIVE30_OUTER]
    return core, prot


def drive30_core_only(tickets):
    core, prot = drive30_split(tickets)
    if not prot or not core:
        return None
    return [dict(tickets[i]) for i in core]


def drive30_core_drop_control(tickets):
    core, prot = drive30_split(tickets)
    if not prot or len(core) <= len(prot):
        return None
    drop = set(core[-len(prot):])
    return [dict(t) for i, t in enumerate(tickets) if i not in drop]


def _drive30_arm(control, tag):
    def fn(f):
        prod = (f.get('final_ticket') or {}).get('tickets') or []
        out = (drive30_core_drop_control if control else drive30_core_only)(prod)
        if out is None:
            return False
        f['_replace_tickets'] = out
        return True
    fn.__name__ = tag.lower()
    return fn


CANDIDATES.update({
    'CORE_ONLY_DROP_PROTECTION': _drive30_arm(False, 'CORE_ONLY_DROP_PROTECTION'),
    'CORE_DROP_SAME_COUNT_CONTROL': _drive30_arm(True, 'CORE_DROP_SAME_COUNT_CONTROL'),
})

# DRIVE31 (地方/ばんえい Drive 精読タスク J1, 2026-12-14 18時台 JST; profiles/KM_JRA_FORWARD_OOS_PREREG_20261219_DRIVE31.json).
# 記録のみ（指数・重み・役割・正式券面は不変）。資料内の所見で未検証.
#  n171 『券種間の資本競合。三連複＞三連単の固定は不可。凍結構造に応じて券種配分を変える挑戦者が無い』。
#       Static の1位と2位の差は FINAL に保存されないため、凍結 AKI v2.1 の axis_candidate_rule を『単一軸／二本柱』の判定に読み替える（ADAPT）。
#       単一軸：馬単 W→P2 上位3＋三連単 W→P2 上位2→P3 上位3。二本柱：三連複 2頭軸（W の Static 最上位＋W∪P2 の次点）−P3 上位4。
#       SINGLE_AXIS_FORBIDDEN・判定なしは発火しない。対照は DRIVE27 と同じく本番券面を券種比・CORE 優先で同じ点数に縮小.
DRIVE31_SINGLE = ('SINGLE_AXIS_CANDIDATE', 'SINGLE_AXIS_WITH_FAILURE_REVIEW')
DRIVE31_TWO = ('TWO_PILLARS_OR_ROLE_DIVERSITY',)


def drive31_structure(f):
    rule = (((f.get('static_prediction') or {}).get('aki_jra_v21') or {}).get('axis_candidate_rule'))
    if rule in DRIVE31_SINGLE and len(_live(f, 'W')) == 1:
        return 'SINGLE'
    if rule in DRIVE31_TWO and _live(f, 'W'):
        return 'TWO'
    return None


def _d31_ticket(bt, sel, tag):
    sym = '>' if bt != 'TRIO' else '-'
    return {'bet_type': bt, 'selection': [int(x) for x in sel], 'stake': 100, 'orientation': sym.join(sel),
            'mec_tier': 'CORE', 'coverage_ids': [f'{bt}:' + sym.join(sel)], 'mec_reason': tag}


def drive31_tickets(f):
    """Structure-conditioned tickets from the formal roles, or None."""
    st = drive31_structure(f)
    W = _static_sorted(f, _live(f, 'W'))
    tk = []
    if st == 'SINGLE':
        h = W[0]
        P2 = [x for x in _static_sorted(f, _live(f, 'P2')) if x != h]
        for s2 in P2[:3]:
            tk.append(_d31_ticket('EXACTA', [h, s2], 'DRIVE31_SINGLE_AXIS'))
        for s2 in P2[:2]:
            for t in [x for x in _static_sorted(f, _live(f, 'P3')) if x not in (h, s2)][:3]:
                tk.append(_d31_ticket('TRIFECTA', [h, s2, t], 'DRIVE31_SINGLE_AXIS'))
    elif st == 'TWO':
        a = W[0]
        rest = [x for x in _static_sorted(f, list(dict.fromkeys(W + _live(f, 'P2')))) if x != a]
        if not rest:
            return None
        b = rest[0]
        for t in [x for x in _static_sorted(f, _live(f, 'P3')) if x not in (a, b)][:4]:
            tk.append(_d31_ticket('TRIO', sorted([a, b, t], key=int), 'DRIVE31_TWO_PILLARS'))
    return tk or None


def _drive31_arm(control, tag):
    def fn(f):
        prod = (f.get('final_ticket') or {}).get('tickets') or []
        cand = drive31_tickets(f)
        if not prod or cand is None:
            return False
        ctl = drive27_proportional(prod, len(cand))
        if ctl is None:
            return False
        f['_replace_tickets'] = ctl if control else cand
        return True
    fn.__name__ = tag.lower()
    return fn


CANDIDATES.update({
    'STRUCT_BET_ALLOCATION': _drive31_arm(False, 'STRUCT_BET_ALLOCATION'),
    'STRUCT_PROD_SAME_COUNT_CONTROL': _drive31_arm(True, 'STRUCT_PROD_SAME_COUNT_CONTROL'),
})

# DRIVE34 (地方/ばんえい Drive 精読タスク J1, 2026-12-15 06時台 JST; profiles/KM_JRA_FORWARD_OOS_PREREG_20261219_DRIVE34.json).
# 記録のみ（指数・重み・役割・正式券面は不変）。資料内の所見で未検証.
#  n176 / n229 P3_HOLD_TRIFECTA: Global P3 にいた3着馬が正解ペア下の pair-local 除外で消える所見（9/22 R12 #13）から、
#       『P3保持型』三連単 1着=W の Static 最上位 × 2着=head-local P2 上位2 × 3着=Global P3 上位4（pair-local 除外なし）を記録する。
#       対照は所見どおり Static 順位だけの三連単（1着1位→2着2・3位→3着2〜6位）を候補と同じ点数に切る.
DRIVE34_P2, DRIVE34_P3 = 2, 4
DRIVE34_PAIR_LIVE = ('PURCHASE', 'PROTECT')


def _d34_ticket(sel, tag):
    return {'bet_type': 'TRIFECTA', 'selection': [int(x) for x in sel], 'stake': 100, 'orientation': '>'.join(sel),
            'mec_tier': 'CORE', 'coverage_ids': ['EXACT_THIRD:' + '>'.join(sel)], 'mec_reason': tag}


def drive34_head_local_p2(f, h):
    local = [str(x['second']) for x in f.get('pair_dispositions') or []
             if str(x.get('head')) == h and x.get('status') in DRIVE34_PAIR_LIVE and str(x.get('second')) != h]
    out = _static_sorted(f, list(dict.fromkeys(local)))
    for s2 in _static_sorted(f, _live(f, 'P2')):
        if s2 != h and s2 not in out:
            out.append(s2)
    return out[:DRIVE34_P2]


def drive34_tickets(f):
    """P3-hold trifecta from the formal roles, or None."""
    W = _static_sorted(f, _live(f, 'W'))
    if not W:
        return None
    h = W[0]
    P3 = _static_sorted(f, _live(f, 'P3'))
    tk = []
    for s2 in drive34_head_local_p2(f, h):
        for t in [x for x in P3 if x not in (h, s2)][:DRIVE34_P3]:
            tk.append(_d34_ticket([h, s2, t], 'DRIVE34_P3_HOLD'))
    return tk or None


def drive34_static_control(f, n):
    rank = [str(r) for r in ((f.get('static_prediction') or {}).get('ranking') or [])]
    if len(rank) < 3 or n <= 0:
        return None
    h, tk = rank[0], []
    for s2 in rank[1:3]:
        for t in [x for x in rank[1:6] if x not in (h, s2)][:DRIVE34_P3]:
            tk.append(_d34_ticket([h, s2, t], 'DRIVE34_STATIC_ORDER_CONTROL'))
    return tk[:n] if len(tk) >= n else None


def drive34_pair_local_drop(f, tickets=None):
    """Candidate trifectas whose (head, second, third) is not PURCHASE/PROTECT in the production third_dispositions."""
    tickets = drive34_tickets(f) if tickets is None else tickets
    have = {(str(x.get('head')), str(x.get('second')), str(x.get('third'))) for x in f.get('third_dispositions') or []
            if x.get('status') in DRIVE34_PAIR_LIVE}
    return [t['orientation'] for t in tickets or [] if tuple(t['orientation'].split('>')) not in have]


def _drive34_arm(control, tag):
    def fn(f):
        prod = (f.get('final_ticket') or {}).get('tickets') or []
        cand = drive34_tickets(f)
        if not prod or cand is None:
            return False
        ctl = drive34_static_control(f, len(cand))
        if ctl is None:
            return False
        f['_replace_tickets'] = ctl if control else cand
        return True
    fn.__name__ = tag.lower()
    return fn


CANDIDATES.update({
    'P3_HOLD_TRIFECTA': _drive34_arm(False, 'P3_HOLD_TRIFECTA'),
    'STATIC_ORDER_TRIFECTA_SAME_COUNT_CONTROL': _drive34_arm(True, 'STATIC_ORDER_TRIFECTA_SAME_COUNT_CONTROL'),
})


# DRIVE35 (地方/ばんえい Drive 精読タスク J1, 2026-12-15 09時台 JST; profiles/KM_JRA_FORWARD_OOS_PREREG_20261219_DRIVE35.json).
# 記録のみ（指数・重み・閾値・役割・正式券面は不変）。資料内の所見で未検証.
#  n198 WP2_DUP_P3_SECONDS: W と P2 が同じ馬だけになると券面が出ない／細る所見から、W=P2 重複のレースで 2着候補を P3 から取る
#       馬単2点＋三連単2点を記録する。対照は所見どおり市場1番人気を頭、2・3番人気を2着・3着に流す同じ形の4点.
def drive35_dup(f):
    """True when no live P2 runner is outside the live W set (the W=P2 duplication of n198)."""
    W = _live(f, 'W')
    return bool(W) and not [x for x in _live(f, 'P2') if x not in W]


def _d35_shape(h, a, b, tag):
    ex = [{'bet_type': 'EXACTA', 'selection': [int(h), int(s)], 'stake': 100, 'orientation': f'{h}>{s}',
           'mec_tier': 'CORE', 'coverage_ids': [f'ORDERED_PAIR:{h}>{s}'], 'mec_reason': tag} for s in (a, b)]
    tri = [{'bet_type': 'TRIFECTA', 'selection': [int(h), int(s), int(t)], 'stake': 100, 'orientation': f'{h}>{s}>{t}',
            'mec_tier': 'CORE', 'coverage_ids': [f'EXACT_THIRD:{h}>{s}>{t}'], 'mec_reason': tag} for s, t in ((a, b), (b, a))]
    return ex + tri


def drive35_tickets(f):
    """W=P2 duplication: head = Static-best live W, seconds/thirds = Static top 2 of live P3 (head excluded), else None."""
    if not drive35_dup(f):
        return None
    h = _static_sorted(f, _live(f, 'W'))[0]
    p3 = [x for x in _static_sorted(f, _live(f, 'P3')) if x != h]
    return _d35_shape(h, p3[0], p3[1], 'DRIVE35_WP2_DUP_P3_SECONDS') if len(p3) >= 2 else None


def drive35_market_control(f, mk=None):
    """Same 4-ticket shape on the pre-cutoff market order (1 > 2,3), or None without the market."""
    mk = market_ranking(f) if mk is None else mk
    if not mk or len(mk) < 3:
        return None
    return _d35_shape(mk[0], mk[1], mk[2], 'DRIVE35_MARKET_TOP3_CONTROL')


def drive35_pair(f):
    """(candidate, control) tickets when both form on this FINAL, else None (tickets or not)."""
    cand = drive35_tickets(f)
    ctl = drive35_market_control(f) if cand else None
    return (cand, ctl) if cand and ctl else None


def _drive35_arm(control, tag):
    def fn(f):
        if not (f.get('final_ticket') or {}).get('tickets'):
            return False
        pair = drive35_pair(f)
        if not pair:
            return False
        f['_replace_tickets'] = pair[1] if control else pair[0]
        return True
    fn.__name__ = tag.lower()
    return fn


CANDIDATES.update({
    'WP2_DUP_P3_SECONDS': _drive35_arm(False, 'WP2_DUP_P3_SECONDS'),
    'MARKET_TOP3_SAME_SHAPE_CONTROL': _drive35_arm(True, 'MARKET_TOP3_SAME_SHAPE_CONTROL'),
})


# DRIVE36 (地方/ばんえい Drive 精読タスク J1, 2026-12-15 12時台 JST; profiles/KM_JRA_FORWARD_OOS_PREREG_20261219_DRIVE36.json).
# 記録のみ（指数・重み・閾値・役割・正式券面は不変）。資料内の所見で未検証.
#  n201 P3_ROLE_CLOSURE: Role 台帳で P3 の馬が全 Pair から欠落する（R9 は9番が全30 Pair、R12 は9番が全22 Pair）所見から、
#       正式 P3 のうち生きている組の3着処分で終端されなかった馬を全組の下に PROTECTED 3着として補う。対照は同じ頭数を Static 順で.
DRIVE36_P3_STATUSES = ('CORE', 'PROTECTED', 'CONDITIONAL')
DRIVE36_LIVE = ('PURCHASE', 'PROTECT')


def _d36_live_pairs(f):
    return [(str(x['head']), str(x['second'])) for x in f.get('pair_dispositions') or [] if x.get('status') in DRIVE36_LIVE]


def _d36_terminated(f):
    pairs = set(_d36_live_pairs(f))
    return {str(x['third']) for x in f.get('third_dispositions') or []
            if x.get('status') in DRIVE36_LIVE and (str(x.get('head')), str(x.get('second'))) in pairs}


def p3_termination(f):
    """Role -> Pair/Third closure of the formal P3 roles: expected, terminated, open (open = closable under some live pair)."""
    p3 = _static_sorted(f, [str(x['runner_id']) for x in f.get('role_registry') or []
                            if x['column'] == 'P3' and x['status'] in DRIVE36_P3_STATUSES])
    term, pairs = _d36_terminated(f), _d36_live_pairs(f)
    open_ = [r for r in p3 if r not in term and any(r not in hs for hs in pairs)]
    na = [r for r in p3 if r not in term and r not in open_]  # head/second of every live pair (or no live pair)
    return {'expected': len(p3), 'terminated': sum(r in term for r in p3), 'not_applicable': len(na),
            'open': open_, 'live_pairs': len(pairs)}


def _d36_close(f, picks, tag):
    """Promote picks to PROTECTED P3 (CONDITIONAL / EXCLUDED rows) and add PROTECT thirds under every live pair."""
    if not picks:
        return False
    for r in picks:
        for x in f['role_registry']:
            if x['column'] == 'P3' and str(x['runner_id']) == r and x['status'] not in LIVE:
                x.update(status='PROTECTED', review_mode='REVIEW', reason=f'SHADOW_CANDIDATE:{tag}')
    thirds = f.setdefault('third_dispositions', [])
    have = {(str(x['head']), str(x['second']), str(x['third'])): x for x in thirds}
    added = 0
    for h, s2 in _d36_live_pairs(f):
        for t in picks:
            if t in (h, s2):
                continue
            old = have.get((h, s2, t))
            if old is not None and old.get('status') in DRIVE36_LIVE:
                continue
            if old is not None:
                old.update(status='PROTECT', reason='SHADOW_CANDIDATE:' + tag)
            else:
                thirds.append({'head': h, 'second': s2, 'third': t, 'status': 'PROTECT',
                               'reason': 'SHADOW_CANDIDATE:' + tag, 'rule_matches': []})
            added += 1
    return added > 0


def drive36_picks(f):
    """(candidate, control) runner lists when both form on this FINAL, else None."""
    cand = p3_termination(f)['open']
    if not cand:
        return None
    p3 = {str(x['runner_id']) for x in f.get('role_registry') or [] if x['column'] == 'P3' and x['status'] in DRIVE36_P3_STATUSES}
    term, pairs = _d36_terminated(f), _d36_live_pairs(f)
    rank = [str(r) for r in ((f.get('static_prediction') or {}).get('ranking') or [])]
    pool = [r for r in rank if r not in p3 and r not in term and any(r not in hs for hs in pairs)
            and any(str(x['runner_id']) == r and x['column'] == 'P3' for x in f.get('role_registry') or [])]
    ctl = pool[:len(cand)]
    return (cand, ctl) if len(ctl) == len(cand) else None


def _drive36_arm(control, tag):
    def fn(f):
        if not (f.get('final_ticket') or {}).get('tickets'):
            return False
        pk = drive36_picks(f)
        return bool(pk) and _d36_close(f, pk[1] if control else pk[0], tag)
    fn.__name__ = tag.lower()
    return fn


CANDIDATES.update({
    'P3_ROLE_CLOSURE': _drive36_arm(False, 'P3_ROLE_CLOSURE'),
    'P3_CLOSURE_STATIC_SAME_COUNT_CONTROL': _drive36_arm(True, 'P3_CLOSURE_STATIC_SAME_COUNT_CONTROL'),
})
DRIVE36_ARMS = ('P3_ROLE_CLOSURE', 'P3_CLOSURE_STATIC_SAME_COUNT_CONTROL')


def _d36_settle_arm(final, official, name):
    f = copy.deepcopy(final)
    if not CANDIDATES[name](f):
        return None
    try:
        mec = build_mec_plan(f)
    except Exception as exc:  # MEC refusal is itself a result
        return {'mec_refused': str(exc)[:160]}
    f['final_ticket'] = {**f['final_ticket'], 'tickets': mec['tickets'], 'total_investment': mec['minimum_required_capital']}
    inv, pay = _settle(f, official)
    third = str(official['finish_order'][2]) if len(official['finish_order']) > 2 else None
    return {'investment': inv, 'payout': pay, 'tickets': len(mec['tickets']),
            'third_terminated': third in _d36_terminated(f)}


def drive36_review(dates, root=ROOT):
    """Known-result reference (NOT forward OOS): P3 termination rate on every FINAL, and the two DRIVE36 arms
    settled on the paid FINALs where both fire."""
    rows, exp, term, na, races_open, open_races = [], 0, 0, 0, 0, []
    for d in dates:
        for p in sorted(glob.glob(str(root / f'runtime/final_artifacts/KM-JRA-*-{d}-R*.json'))):
            final = json.loads(Path(p).read_text())
            pt = p3_termination(final)
            exp += pt['expected']; term += pt['terminated']; na += pt['not_applicable']; races_open += bool(pt['open'])
            if pt['open']:
                open_races.append({'race_id': Path(p).stem, 'open': pt['open']})
            rp = root / 'runtime/results' / f'{Path(p).stem}.json'
            if not rp.exists() or not (final.get('final_ticket') or {}).get('tickets') or not drive36_picks(final):
                continue
            official = json.loads(rp.read_text())['official_result']
            try:
                base = _settle(final, official)
            except Exception:
                continue  # e.g. OFFICIAL_PAYOUT_INVALID
            row = {'race_id': Path(p).stem, 'open': pt['open'], 'baseline': {'investment': base[0], 'payout': base[1]},
                   'third': str(official['finish_order'][2]) if len(official['finish_order']) > 2 else None}
            for name in DRIVE36_ARMS:
                try:
                    row[name] = _d36_settle_arm(final, official, name)
                except Exception as exc:
                    row[name] = {'error': str(exc)[:120]}
            rows.append(row)
    agg = {}
    for name in ('baseline', *DRIVE36_ARMS):
        ok = [r for r in rows if all('investment' in (r.get(a) or {}) for a in DRIVE36_ARMS)]
        inv = sum(r[name]['investment'] for r in ok); pay = sum(r[name]['payout'] for r in ok)
        mx = max((r[name]['payout'] for r in ok), default=0)
        agg[name] = {'races': len(ok), 'investment': inv, 'payout': pay, 'pfs': round(pay / inv * 100, 1) if inv else None,
                     'pfs_ex_max': round((pay - mx) / inv * 100, 1) if inv else None,
                     'hit_races': sum(r[name]['payout'] > 0 for r in ok)}
        if name != 'baseline':
            agg[name]['third_terminated'] = sum(bool(r[name].get('third_terminated')) for r in ok)
    return {'classification': 'KNOWN_RESULT_REPLAY / NOT_FORWARD_OOS / NON_PRODUCTION',
            'termination': {'expected': exp, 'terminated': term, 'not_applicable': na,
                            'rate': round(term / (exp - na), 4) if exp - na else None,
                            'races_with_open_p3': races_open, 'open_races': open_races},
            'summary': agg, 'rows': rows}


# ---- DRIVE37: PROTECTION_FIRST vs TRIFECTA_FIRST on the same pool (n189), record only ----
# (地方/ばんえい Drive 精読タスク J1, 2026-12-15 15時台 JST; profiles/KM_JRA_FORWARD_OOS_PREREG_20261219_DRIVE37.json)
# 出典：Drive 中央フォルダ 04_結果・検証・PFS（10/24・10/25 の Protection 系3対照 PROTECTION_FIRST・PROTECTED_HEAD_PAIR_DIVERSITY・
# BET_TYPE_ROUND_ROBIN が2日続けて基準を上回ったが Forward の shadow arm に無い）。資料内の数値・未検証.
DRIVE37_LIVE = ('PURCHASE', 'PROTECT')
DRIVE37_ORDER = ('EXACTA', 'TRIO', 'TRIFECTA')


def drive37_pool(f):
    """Tickets from the formal live pairs and their pair-local live thirds, grouped by bet type (deduplicated)."""
    rank = [str(r) for r in (f.get('static_prediction') or {}).get('ranking') or []]
    pos = {r: i for i, r in enumerate(rank)}
    pairs = [x for x in f.get('pair_dispositions') or [] if x.get('status') in DRIVE37_LIVE
             and str(x.get('head')) != str(x.get('second'))]
    pairs = sorted(pairs, key=lambda x: x.get('status') != 'PURCHASE')  # PURCHASE first, stable
    thirds = {}
    for x in f.get('third_dispositions') or []:
        if x.get('status') in DRIVE37_LIVE:
            thirds.setdefault((str(x.get('head')), str(x.get('second'))), []).append(str(x.get('third')))
    pool = {b: [] for b in DRIVE37_ORDER}
    seen = set()
    for p in pairs:
        h, s2 = str(p['head']), str(p['second'])
        key = ('EXACTA', (h, s2))
        if key not in seen:
            seen.add(key); pool['EXACTA'].append(_d31_ticket('EXACTA', [h, s2], 'DRIVE37_POOL'))
        ts = [t for t in dict.fromkeys(thirds.get((h, s2), [])) if t not in (h, s2)]
        ts = sorted(ts, key=lambda r: (pos.get(r, len(rank)), ts.index(r)))
        for t in ts:
            trio = tuple(sorted((h, s2, t), key=int))
            if ('TRIO', trio) not in seen:
                seen.add(('TRIO', trio)); pool['TRIO'].append(_d31_ticket('TRIO', list(trio), 'DRIVE37_POOL'))
            if ('TRIFECTA', (h, s2, t)) not in seen:
                seen.add(('TRIFECTA', (h, s2, t))); pool['TRIFECTA'].append(_d31_ticket('TRIFECTA', [h, s2, t], 'DRIVE37_POOL'))
    return pool


def drive37_tickets(f, control=False):
    """Same count as Production (each 100 yen) taken from the pool in priority order, or None when it would not differ."""
    n = len((f.get('final_ticket') or {}).get('tickets') or [])
    pool = drive37_pool(f)
    if n <= 0 or sum(len(v) for v in pool.values()) <= n:
        return None
    order = DRIVE37_ORDER[::-1] if control else DRIVE37_ORDER
    tag = 'DRIVE37_TRIFECTA_FIRST_CONTROL' if control else 'DRIVE37_PROTECTION_FIRST'
    out = []
    for b in order:
        out += [dict(t, mec_reason=tag) for t in pool[b]]
    return out[:n]


def _drive37_arm(control, tag):
    def fn(f):
        tk = drive37_tickets(f, control)
        if tk is None:
            return False
        f['_replace_tickets'] = tk
        return True
    fn.__name__ = tag.lower()
    return fn


DRIVE37_ARMS = ('PROTECTION_FIRST', 'TRIFECTA_FIRST_SAME_POOL_CONTROL')
CANDIDATES.update({
    'PROTECTION_FIRST': _drive37_arm(False, 'PROTECTION_FIRST'),
    'TRIFECTA_FIRST_SAME_POOL_CONTROL': _drive37_arm(True, 'TRIFECTA_FIRST_SAME_POOL_CONTROL'),
})


def drive37_review(dates, root=ROOT):
    """Known-result reference (NOT forward OOS): the two DRIVE37 arms vs Production on paid FINALs where both fire."""
    rows = []
    for d in dates:
        for p in sorted(glob.glob(str(root / f'runtime/final_artifacts/KM-JRA-*-{d}-R*.json'))):
            rp = root / 'runtime/results' / f'{Path(p).stem}.json'
            if not rp.exists():
                continue
            final = json.loads(Path(p).read_text())
            if not (final.get('final_ticket') or {}).get('tickets') or drive37_tickets(final) is None:
                continue
            official = json.loads(rp.read_text())['official_result']
            try:
                row = {'race_id': Path(p).stem, 'baseline': dict(zip(('investment', 'payout'), _settle(final, official)))}
                for name in DRIVE37_ARMS:
                    f = copy.deepcopy(final)
                    CANDIDATES[name](f)
                    tk = f['_replace_tickets']
                    g = {**final, 'final_ticket': {**final['final_ticket'], 'tickets': tk,
                                                   'total_investment': sum(int(t['stake']) for t in tk)}}
                    inv, pay = _settle(g, official)
                    row[name] = {'investment': inv, 'payout': pay, 'tickets': len(tk),
                                 'mix': {b: sum(t['bet_type'] == b for t in tk) for b in DRIVE37_ORDER}}
            except Exception:
                continue  # e.g. OFFICIAL_PAYOUT_INVALID
            rows.append(row)
    agg = {}
    for name in ('baseline', *DRIVE37_ARMS):
        inv = sum(r[name]['investment'] for r in rows); pay = sum(r[name]['payout'] for r in rows)
        mx = max((r[name]['payout'] for r in rows), default=0)
        agg[name] = {'races': len(rows), 'investment': inv, 'payout': pay, 'pfs': round(pay / inv * 100, 1) if inv else None,
                     'pfs_ex_max': round((pay - mx) / inv * 100, 1) if inv else None,
                     'hit_races': sum(r[name]['payout'] > 0 for r in rows)}
    return {'profile': 'KM-JRA-DRIVE37-PROTECTION-FIRST-REVIEW-v1',
            'classification': 'KNOWN_RESULT_REPLAY / NOT_FORWARD_OOS / NON_PRODUCTION', 'summary': agg, 'rows': rows}


# ---- DRIVE38: Head-local P2 conditional re-rank vs Global P2 copy, same heads / width / count (n202), record only ----
# (地方/ばんえい Drive 精読タスク J1, 2026-12-15 18時台 JST; profiles/KM_JRA_FORWARD_OOS_PREREG_20261219_DRIVE38.json)
# 出典：Drive 中央フォルダ アーカイブ §6.2『Head-local P2 の条件付き再順位と Global 順位のコピーを、同じ Head 集合・評価幅・券数で
# 比べた試験がない。順位を変えられることは順位予測の改善ではない』。資料内の指摘・未検証.
DRIVE38_LIVE = ('PURCHASE', 'PROTECT')
DRIVE38_K = 2  # evaluation width per head: min(DRIVE38_K, production live-pair count for that head)
DRIVE38_ARMS = ('HEAD_LOCAL_P2_RERANK', 'GLOBAL_P2_COPY_SAME_COUNT_CONTROL')


def drive38_widths(f):
    """{head: k} = min(DRIVE38_K, production live-pair count) per formal live W head (Static order), k>=1 only."""
    out = {}
    for h in _static_sorted(f, _live(f, 'W')):
        k = len({str(x['second']) for x in f.get('pair_dispositions') or []
                 if str(x.get('head')) == h and x.get('status') in DRIVE38_LIVE and str(x.get('second')) != h})
        if k:
            out[h] = min(k, DRIVE38_K)
    return out


def drive38_seconds(f, h, k, local=True):
    P2 = [r for r in _static_sorted(f, _live(f, 'P2')) if r != h]
    if local:
        occ = (f.get('krs_prediction_utility') or {}).get('top_exacta_occurrence') or []
        cond = [str(o['P2']) for o in occ if str(o.get('W')) == h]
        cond = [r for r in dict.fromkeys(cond) if r in P2]
        P2 = cond + [r for r in P2 if r not in cond]
    return P2[:k]


def drive38_tickets(f, control=False):
    """Exacta head>second (each 100 yen) for both arms with identical heads and widths, or None when they would not differ."""
    if not (f.get('final_ticket') or {}).get('tickets'):
        return None
    widths = drive38_widths(f)
    loc = {h: drive38_seconds(f, h, k) for h, k in widths.items()}
    glo = {h: drive38_seconds(f, h, k, local=False) for h, k in widths.items()}
    if not widths or all(set(loc[h]) == set(glo[h]) for h in widths) \
            or any(len(loc[h]) != len(glo[h]) for h in widths):
        return None
    pick, tag = (glo, 'DRIVE38_GLOBAL_COPY_CONTROL') if control else (loc, 'DRIVE38_HEAD_LOCAL_RERANK')
    return [_d31_ticket('EXACTA', [h, s2], tag) for h in widths for s2 in pick[h]]


def _drive38_arm(control, tag):
    def fn(f):
        tk = drive38_tickets(f, control)
        if tk is None:
            return False
        f['_replace_tickets'] = tk
        return True
    fn.__name__ = tag.lower()
    return fn


CANDIDATES.update({
    'HEAD_LOCAL_P2_RERANK': _drive38_arm(False, 'HEAD_LOCAL_P2_RERANK'),
    'GLOBAL_P2_COPY_SAME_COUNT_CONTROL': _drive38_arm(True, 'GLOBAL_P2_COPY_SAME_COUNT_CONTROL'),
})


def drive38_review(dates, root=ROOT):
    """Known-result reference (NOT forward OOS): both DRIVE38 arms vs Production, plus second capture under a winning head."""
    rows = []
    for d in dates:
        for p in sorted(glob.glob(str(root / f'runtime/final_artifacts/KM-JRA-*-{d}-R*.json'))):
            rp = root / 'runtime/results' / f'{Path(p).stem}.json'
            if not rp.exists():
                continue
            final = json.loads(Path(p).read_text())
            if drive38_tickets(final) is None:
                continue
            official = json.loads(rp.read_text())['official_result']
            try:
                row = {'race_id': Path(p).stem, 'baseline': dict(zip(('investment', 'payout'), _settle(final, official)))}
                order = [str(x) for x in (official.get('finish_order') or official.get('order') or [])][:2]
                for name in DRIVE38_ARMS:
                    tk = drive38_tickets(final, control=name != DRIVE38_ARMS[0])
                    g = {**final, 'final_ticket': {**final['final_ticket'], 'tickets': tk,
                                                   'total_investment': sum(int(t['stake']) for t in tk)}}
                    inv, pay = _settle(g, official)
                    heads = {t['orientation'].split('>')[0] for t in tk}
                    row[name] = {'investment': inv, 'payout': pay, 'tickets': len(tk),
                                 'winner_head': bool(order) and order[0] in heads,
                                 'second_caught': len(order) == 2 and f'{order[0]}>{order[1]}' in {t['orientation'] for t in tk}}
            except Exception:
                continue  # e.g. OFFICIAL_PAYOUT_INVALID
            rows.append(row)
    agg = {}
    for name in ('baseline', *DRIVE38_ARMS):
        inv = sum(r[name]['investment'] for r in rows); pay = sum(r[name]['payout'] for r in rows)
        mx = max((r[name]['payout'] for r in rows), default=0)
        agg[name] = {'races': len(rows), 'investment': inv, 'payout': pay, 'pfs': round(pay / inv * 100, 1) if inv else None,
                     'pfs_ex_max': round((pay - mx) / inv * 100, 1) if inv else None,
                     'hit_races': sum(r[name]['payout'] > 0 for r in rows)}
        if name != 'baseline':
            agg[name]['winner_head_races'] = sum(r[name]['winner_head'] for r in rows)
            agg[name]['second_caught_races'] = sum(r[name]['second_caught'] for r in rows)
    return {'profile': 'KM-JRA-DRIVE38-HEAD-LOCAL-P2-REVIEW-v1',
            'classification': 'KNOWN_RESULT_REPLAY / NOT_FORWARD_OOS / NON_PRODUCTION', 'summary': agg, 'rows': rows}


# ---- DRIVE39: KRS-ranked common Exact continuation vs Static same-count control (n212), record only ----
# (地方/ばんえい Drive 精読タスク J1, 2026-12-15 21時台 JST; profiles/KM_JRA_FORWARD_OOS_PREREG_20261219_DRIVE39.json)
# 出典：Drive 中央フォルダ アーカイブ『Astra Rev2 PredictionUtility 監査』§9。資料内の指摘・未検証.
DRIVE39_PAIR = ('PURCHASE', 'PROTECT', 'MATERIAL')
DRIVE39_TOP = 5
DRIVE39_HARD = ('STRUCTURAL', 'NOT_APPLICABLE', 'IMPOSSIBLE', 'SCRATCH', 'WITHDRAWN',
                'ROLE_INELIGIBLE', 'UNIVERSE_MISMATCH', 'FORMAL_OUT_OF_SCOPE')
DRIVE39_ARMS = ('KRS_TOP5_CONTINUITY', 'STATIC_SAME_COUNT_CONTINUITY_CONTROL')


def drive39_pool(f):
    """Common Exact continuation candidates [(h,s,t), ...] (same rule as common_exact_continuity_shadow.build_shadow)."""
    p3 = set(_live(f, 'P3'))
    hard = {(str(x.get('head')), str(x.get('second')), str(x.get('third')))
            for x in f.get('third_dispositions') or []
            if str(x.get('status') or '').upper() == 'EXCLUDE'
            and any(m in str(x.get('reason') or '').upper() for m in DRIVE39_HARD)}
    prod = {tuple(str(v) for v in t.get('selection') or []) for t in (f.get('final_ticket') or {}).get('tickets') or []
            if str(t.get('bet_type') or '').upper() == 'TRIFECTA'}
    out = []
    for x in f.get('pair_dispositions') or []:
        if str(x.get('status') or '').upper() not in DRIVE39_PAIR:
            continue
        h, s2 = str(x['head']), str(x['second'])
        for t in sorted(p3, key=int):
            k = (h, s2, t)
            if t in (h, s2) or k in hard or k in prod or k in out:
                continue
            out.append(k)
    return sorted(out, key=lambda k: tuple(int(v) for v in k))


def drive39_selections(f):
    """(krs, static) lists of (h,s,t) with identical length, or None when no fire."""
    if not (f.get('final_ticket') or {}).get('tickets'):
        return None
    pool = drive39_pool(f)
    occ = (f.get('krs_prediction_utility') or {}).get('top_trifecta_occurrence') or []
    rank = {}
    for i, o in enumerate(occ, start=1):
        try:
            rank.setdefault((str(o['W']), str(o['P2']), str(o['P3'])), i)
        except KeyError:
            continue
    krs = sorted([k for k in pool if rank.get(k, 10 ** 9) <= DRIVE39_TOP], key=lambda k: rank[k])
    if not krs:
        return None
    order = [str(r) for r in (f.get('static_prediction') or {}).get('ranking') or []]
    pos = {r: i for i, r in enumerate(order)}
    big = len(order)
    st = sorted(pool, key=lambda k: (sum(pos.get(v, big) for v in k), pos.get(k[2], big), pos.get(k[0], big), pos.get(k[1], big)))
    st = st[:len(krs)]
    if set(st) == set(krs):
        return None
    return krs, st


def drive39_tickets(f, control=False):
    sel = drive39_selections(f)
    if sel is None:
        return None
    pick, tag = (sel[1], 'DRIVE39_STATIC_SAME_COUNT') if control else (sel[0], 'DRIVE39_KRS_TOP5')
    return [_d31_ticket('TRIFECTA', list(k), tag) for k in pick]


def _drive39_arm(control, tag):
    def fn(f):
        tk = drive39_tickets(f, control)
        if tk is None:
            return False
        f['_replace_tickets'] = tk
        return True
    fn.__name__ = tag.lower()
    return fn


CANDIDATES.update({
    'KRS_TOP5_CONTINUITY': _drive39_arm(False, 'KRS_TOP5_CONTINUITY'),
    'STATIC_SAME_COUNT_CONTINUITY_CONTROL': _drive39_arm(True, 'STATIC_SAME_COUNT_CONTINUITY_CONTROL'),
})


def drive39_review(dates, root=ROOT):
    """Known-result reference (NOT forward OOS): both DRIVE39 arms vs Production on the same races."""
    rows = []
    for d in dates:
        for p in sorted(glob.glob(str(root / f'runtime/final_artifacts/KM-JRA-*-{d}-R*.json'))):
            rp = root / 'runtime/results' / f'{Path(p).stem}.json'
            if not rp.exists():
                continue
            final = json.loads(Path(p).read_text())
            if drive39_selections(final) is None:
                continue
            official = json.loads(rp.read_text())['official_result']
            try:
                row = {'race_id': Path(p).stem, 'baseline': dict(zip(('investment', 'payout'), _settle(final, official)))}
                for name in DRIVE39_ARMS:
                    tk = drive39_tickets(final, control=name != DRIVE39_ARMS[0])
                    g = {**final, 'final_ticket': {**final['final_ticket'], 'tickets': tk,
                                                   'total_investment': sum(int(t['stake']) for t in tk)}}
                    inv, pay = _settle(g, official)
                    row[name] = {'investment': inv, 'payout': pay, 'tickets': len(tk)}
            except Exception:
                continue  # e.g. OFFICIAL_PAYOUT_INVALID
            rows.append(row)
    agg = {}
    for name in ('baseline', *DRIVE39_ARMS):
        inv = sum(r[name]['investment'] for r in rows); pay = sum(r[name]['payout'] for r in rows)
        mx = max((r[name]['payout'] for r in rows), default=0)
        agg[name] = {'races': len(rows), 'investment': inv, 'payout': pay, 'pfs': round(pay / inv * 100, 1) if inv else None,
                     'pfs_ex_max': round((pay - mx) / inv * 100, 1) if inv else None,
                     'hit_races': sum(r[name]['payout'] > 0 for r in rows)}
    return {'profile': 'KM-JRA-DRIVE39-KRS-STATIC-CONTINUITY-REVIEW-v1',
            'classification': 'KNOWN_RESULT_REPLAY / NOT_FORWARD_OOS / NON_PRODUCTION', 'summary': agg, 'rows': rows}


# ---- DRIVE40: Core W third-column coverage vs same-pair Static P3 third control (n223), record only ----
# (地方/ばんえい Drive 精読タスク J1, 2026-12-16 03時台 JST; profiles/KM_JRA_FORWARD_OOS_PREREG_20261219_DRIVE40.json)
# 出典：Drive 中央フォルダ『01_ケイバメトリクス中央版_v2.5_完全統合改定追補』第471条。資料内の規定・未検証.
DRIVE40_ARMS = ('CORE_W_THIRD_COVERAGE', 'STATIC_P3_THIRD_SAME_PAIR_CONTROL')


def _d40_static_pos(f):
    order = [str(r) for r in (f.get('static_prediction') or {}).get('ranking') or []]
    pos = {r: i for i, r in enumerate(order)}
    return lambda r: (pos.get(str(r), len(order)), int(r))


def drive40_plan(f):
    """(w, a, b, x) or None. w: formal W (CORE, best Static); a, b: top-2 Static live P2 other than w;
    x: best Static live P3 outside {w, a, b}. Fires only when production trifectas never have w in third."""
    tri = [t for t in (f.get('final_ticket') or {}).get('tickets') or [] if str(t.get('bet_type') or '').upper() == 'TRIFECTA']
    if not tri:
        return None
    key = _d40_static_pos(f)
    ws = sorted({str(x['runner_id']) for x in f.get('role_registry') or [] if x['column'] == 'W' and x['status'] == 'CORE'}, key=key)
    if not ws:
        return None
    w = ws[0]
    if any(len(t.get('selection') or []) == 3 and str(t['selection'][2]) == w for t in tri):
        return None
    p2 = sorted([r for r in set(_live(f, 'P2')) if r != w], key=key)
    if len(p2) < 2:
        return None
    a, b = p2[0], p2[1]
    p3 = sorted([r for r in set(_live(f, 'P3')) if r not in (w, a, b)], key=key)
    if not p3:
        return None
    return w, a, b, p3[0]


def drive40_tickets(f, control=False):
    plan = drive40_plan(f)
    if plan is None:
        return None
    w, a, b, x = plan
    third, tag = (x, 'DRIVE40_STATIC_P3_THIRD') if control else (w, 'DRIVE40_CORE_W_THIRD')
    return [_d31_ticket('TRIFECTA', [a, b, third], tag), _d31_ticket('TRIFECTA', [b, a, third], tag)]


def _drive40_arm(control, tag):
    def fn(f):
        tk = drive40_tickets(f, control)
        if tk is None:
            return False
        f['_replace_tickets'] = tk
        return True
    fn.__name__ = tag.lower()
    return fn


CANDIDATES.update({
    'CORE_W_THIRD_COVERAGE': _drive40_arm(False, 'CORE_W_THIRD_COVERAGE'),
    'STATIC_P3_THIRD_SAME_PAIR_CONTROL': _drive40_arm(True, 'STATIC_P3_THIRD_SAME_PAIR_CONTROL'),
})


def drive40_review(dates, root=ROOT):
    """Known-result reference (NOT forward OOS): both DRIVE40 arms vs Production, plus W finishing-position distribution."""
    rows = []
    for d in dates:
        for p in sorted(glob.glob(str(root / f'runtime/final_artifacts/KM-JRA-*-{d}-R*.json'))):
            rp = root / 'runtime/results' / f'{Path(p).stem}.json'
            if not rp.exists():
                continue
            final = json.loads(Path(p).read_text())
            plan = drive40_plan(final)
            if plan is None:
                continue
            official = json.loads(rp.read_text())['official_result']
            try:
                row = {'race_id': Path(p).stem, 'baseline': dict(zip(('investment', 'payout'), _settle(final, official)))}
                for name in DRIVE40_ARMS:
                    tk = drive40_tickets(final, control=name != DRIVE40_ARMS[0])
                    g = {**final, 'final_ticket': {**final['final_ticket'], 'tickets': tk,
                                                   'total_investment': sum(int(t['stake']) for t in tk)}}
                    inv, pay = _settle(g, official)
                    row[name] = {'investment': inv, 'payout': pay, 'tickets': len(tk)}
            except Exception:
                continue  # e.g. OFFICIAL_PAYOUT_INVALID
            fin = [str(v) for v in (official.get('finish_order') or official.get('top3') or [])][:3]
            row['w_finish'] = fin.index(plan[0]) + 1 if plan[0] in fin else 0
            rows.append(row)
    agg = {}
    for name in ('baseline', *DRIVE40_ARMS):
        inv = sum(r[name]['investment'] for r in rows); pay = sum(r[name]['payout'] for r in rows)
        mx = max((r[name]['payout'] for r in rows), default=0)
        agg[name] = {'races': len(rows), 'investment': inv, 'payout': pay, 'pfs': round(pay / inv * 100, 1) if inv else None,
                     'pfs_ex_max': round((pay - mx) / inv * 100, 1) if inv else None,
                     'hit_races': sum(r[name]['payout'] > 0 for r in rows)}
    agg['w_finish_distribution'] = {str(k): sum(r['w_finish'] == k for r in rows) for k in (1, 2, 3, 0)}
    return {'profile': 'KM-JRA-DRIVE40-CORE-W-THIRD-COVERAGE-REVIEW-v1',
            'classification': 'KNOWN_RESULT_REPLAY / NOT_FORWARD_OOS / NON_PRODUCTION', 'summary': agg, 'rows': rows}


# ---- DRIVE41: adopted W width, keep one head ticket for the added head (n376), record only ----
# (中央版 Drive 精読タスク, 2026-12-19; profiles/KM_JRA_FORWARD_OOS_PREREG_20261226_DRIVE41.json)
DRIVE41_ARMS = ('W_WIDTH_HEAD_FLOOR1', 'W_WIDTH_HEAD_FLOOR1_STATIC_NEXT_CONTROL')


def _d41_key(x):
    """Comparison key of a runner: the canonical horse number ('02' and 2 -> '2') when x is one, else str(x).
    Keeps DRIVE41/42 head and trio matching independent of number spelling (CP028 J28_DUAL / SPELL.patch, n444)."""
    h = _d43_horse(x)
    return h if h is not None else str(x)


def _d41_is_head(t, rid):
    return (str(t.get('bet_type') or '').upper() in ('EXACTA', 'TRIFECTA')
            and bool(t.get('selection')) and _d41_key(t['selection'][0]) == _d41_key(rid))


def drive41_plan(f):
    """{index, added, second, control_head, control_second} or None.

    index: the production ticket that the adopted cut-back would drop next (CORE first, then MEC order).
    second: best Static second among the widened MEC's exactas headed by the added head, so every pair
    exclusion MEC already applied is kept. control_head: best Static runner outside the live W."""
    rec = (f.get('final_prediction_package') or {}).get('w_width_adoption') or f.get('w_width_adoption') or {}
    if rec.get('status') != 'APPLIED' or not rec.get('added_head'):
        return None
    added = str(rec['added_head'])
    tk = (f.get('final_ticket') or {}).get('tickets') or []
    if len(tk) < 2 or any(_d41_is_head(t, added) for t in tk):
        return None
    key = _d40_static_pos(f)
    seconds = sorted({str(t['selection'][1]) for t in (f.get('minimum_efficient_coverage') or {}).get('tickets') or []
                      if str(t.get('bet_type') or '').upper() == 'EXACTA' and _d41_is_head(t, added)}, key=key)
    if not seconds:
        return None
    second, W = seconds[0], set(_live(f, 'W')) | {added}
    chead = next((str(r) for r in (f.get('static_prediction') or {}).get('ranking') or [] if str(r) not in W), None)
    if chead is None:
        return None
    csecond = second if second != chead else next((r for r in sorted(set(_live(f, 'P2')), key=key) if r != chead), None)
    if csecond is None:
        return None
    if any(str(t.get('bet_type') or '').upper() == 'EXACTA' and [str(x) for x in t['selection']] == [chead, csecond]
           for t in tk):
        return None  # the control would duplicate a production ticket
    index = max(range(len(tk)), key=lambda i: (tk[i].get('mec_tier') != 'CORE', i))
    return {'index': index, 'added': added, 'second': second, 'control_head': chead, 'control_second': csecond}


def drive41_tickets(f, control=False):
    plan = drive41_plan(f)
    if plan is None:
        return None
    tk = copy.deepcopy(f['final_ticket']['tickets'])
    sel = [plan['control_head'], plan['control_second']] if control else [plan['added'], plan['second']]
    new = _d31_ticket('EXACTA', sel, 'DRIVE41_STATIC_NEXT_HEAD' if control else 'DRIVE41_ADDED_HEAD')
    new['stake'] = int(tk[plan['index']].get('stake', 100))
    tk[plan['index']] = new
    return tk


def _drive41_arm(control, tag):
    def fn(f):
        tk = drive41_tickets(f, control)
        if tk is None:
            return False
        f['_replace_tickets'] = tk
        return True
    fn.__name__ = tag.lower()
    return fn


CANDIDATES.update({
    'W_WIDTH_HEAD_FLOOR1': _drive41_arm(False, 'W_WIDTH_HEAD_FLOOR1'),
    'W_WIDTH_HEAD_FLOOR1_STATIC_NEXT_CONTROL': _drive41_arm(True, 'W_WIDTH_HEAD_FLOOR1_STATIC_NEXT_CONTROL'),
})


def _d41_emulate_adoption(final):
    """A pre-adoption FINAL rewritten as the adopted rule would have issued it (reference replay only)."""
    f = copy.deepcopy(final)
    if not w_plus_static2_same_budget(f):
        return None
    added = next(r for r in _live(f, 'W') if r not in _live(final, 'W'))
    try:
        mec = build_mec_plan(f)
    except Exception:
        return None
    tk = _post_mec_cap(f, mec['tickets'])
    f['minimum_efficient_coverage'] = mec
    f['final_ticket'] = {**f['final_ticket'], 'tickets': tk, 'total_investment': sum(int(t.get('stake', 100)) for t in tk)}
    f['w_width_adoption'] = {'status': 'APPLIED', 'added_head': added,
                             'baseline_tickets': copy.deepcopy(final['final_ticket']['tickets'])}
    return f


DRIVE41_FIRST_ELIGIBLE = '20261226'
import datetime as _d41dt  # noqa: E402
_D41_JST = _d41dt.timezone(_d41dt.timedelta(hours=9))
DRIVE41_RACE_GATE = '100 (closed at 200)'


def _d41_compare(final, official, tickets, arms=DRIVE41_ARMS):
    """Three-way settlement of one race (Production and both arms); None when any of the three cannot be settled."""
    try:
        row = {'baseline': dict(zip(('investment', 'payout'), _settle(final, official)))}
        for name in arms:
            tk = tickets[name]
            g = {**final, 'final_ticket': {**final['final_ticket'], 'tickets': tk,
                                           'total_investment': sum(int(t.get('stake', 100)) for t in tk)}}
            row[name] = dict(zip(('investment', 'payout'), _settle(g, official)))
    except Exception:  # e.g. OFFICIAL_PAYOUT_INVALID
        return None
    return row


def _d41_agg(rows, arms=DRIVE41_ARMS):
    """Investment is the refund-adjusted effective investment. Only races where all three were settled are passed in.

    pfs_ex_max: the largest single-race payout removed, every investment kept.
    pfs_ex_max_race: that race removed whole (payout and investment). On a tie exactly one race is removed:
    the one with the smallest investment, then the smallest race_id."""
    out = {}
    for name in ('baseline', *arms):
        inv = sum(r[name]['investment'] for r in rows); pay = sum(r[name]['payout'] for r in rows)
        top = min(rows, key=lambda r: (-r[name]['payout'], r[name]['investment'], r['race_id']))[name] if rows else None
        rest = inv - top['investment'] if top else 0
        out[name] = {'investment': inv, 'payout': pay, 'pfs': round(pay / inv * 100, 1) if inv else None,
                     'pfs_ex_max': round((pay - top['payout']) / inv * 100, 1) if inv else None,
                     'pfs_ex_max_race': round((pay - top['payout']) / rest * 100, 1) if rest else None,
                     'hit_races': sum(r[name]['payout'] > 0 for r in rows)}
    for k in ('added_head_won', 'control_head_won'):
        if arms is DRIVE41_ARMS:
            out[k] = sum(r[k] for r in rows)
    return out



def _d41_finish_disagrees(official, final):
    """Check a declared finish against the known field and any supplied possible orders.
    For a dead heat the recorded finish may be any one legal order. Do not change its orientation.
    """
    fo = official.get('finish_order')
    if not isinstance(fo, list) or not fo:
        return True
    observed = _d43_canon(fo[:3])
    if not observed or len(set(observed)) != len(observed):
        return True
    rank = _d43_ranking(final)
    if rank and not set(observed) <= set(rank):
        return True
    legal = official.get('top3_orders')
    if legal is None and official.get('top3') is not None:
        legal = [official['top3']]
    if legal is None:
        return False
    if not isinstance(legal, list) or not legal:
        return True
    valid = []
    for row in legal:
        if not isinstance(row, list) or len(row) != 3:
            return True
        order = _d43_canon(row)
        if not order or len(set(order)) != 3 or (rank and not set(order) <= set(rank)) or order in valid:
            return True
        valid.append(order)
    return observed not in valid

def _d41_heads(row, plan, official):
    win = _d41_key((official.get('finish_order') or [None])[0])
    return {**row, 'added_head_won': win == _d41_key(plan['added']), 'control_head_won': win == _d41_key(plan['control_head'])}


def drive41_review(dates, root=ROOT):
    """Known-result reference (NOT forward OOS). Pre-adoption FINALs are emulated; baseline = the adopted rule.

    Counts are fixed before any result is read: width applied -> both arms planned -> result / settlement."""
    rows, n = [], dict.fromkeys(('width_applied_races', 'both_arms_fired_races', 'result_missing_races',
                                 'unsettleable_races', 'comparable_races'), 0)
    for d in dates:
        for p in sorted(glob.glob(str(root / f'runtime/final_artifacts/KM-JRA-*-{d}-R*.json'))):
            final = json.loads(Path(p).read_text())
            if not (final.get('final_ticket') or {}).get('tickets'):
                continue
            rec = (final.get('final_prediction_package') or {}).get('w_width_adoption')
            if rec is None:
                final = _d41_emulate_adoption(final)
            if final is None or (rec is not None and rec.get('status') != 'APPLIED'):
                continue
            n['width_applied_races'] += 1
            plan = drive41_plan(final)
            if plan is None:
                continue
            n['both_arms_fired_races'] += 1
            rp = root / 'runtime/results' / f'{Path(p).stem}.json'
            if not rp.exists():
                n['result_missing_races'] += 1
                continue
            official = json.loads(rp.read_text())['official_result']
            row = _d41_compare(final, official, {a: drive41_tickets(final, control=a != DRIVE41_ARMS[0]) for a in DRIVE41_ARMS})
            if row is None:
                n['unsettleable_races'] += 1
                continue
            n['comparable_races'] += 1
            rows.append(_d41_heads({'race_id': Path(p).stem, **row}, plan, official))
    return {'profile': 'KM-JRA-DRIVE41-W-WIDTH-HEAD-FLOOR-REVIEW-v1',
            'classification': 'KNOWN_RESULT_REPLAY / NOT_FORWARD_OOS / NON_PRODUCTION',
            'summary': {**n, **_d41_agg(rows)}, 'rows': rows}


def _d41_time(x):
    """Timezone-aware datetime or None: text order is not time order across offsets."""
    try:
        t = _dt(x)
    except (TypeError, ValueError):
        return None
    return t if t.tzinfo else None


def _d41_git_saved_at(path):
    """Commit time of the stored content: the LAST commit touching the file.

    None unless HEAD holds the file with exactly the bytes on disk (edited, deleted or untracked copies)."""
    import subprocess
    try:
        rel = Path(path).relative_to(ROOT).as_posix()
        git = lambda *a: subprocess.check_output(['git', *a], cwd=ROOT, text=True, stderr=subprocess.DEVNULL).strip()
        if git('rev-parse', '--verify', f'HEAD:{rel}') != git('hash-object', '--', rel):
            return None
        return _d41_time(git('log', '-1', '--format=%cI', '--', rel))
    except (subprocess.SubprocessError, OSError, ValueError):
        return None


def drive41_forward_exclusion(pre, final, official, saved_at, arms=DRIVE41_ARMS, build=drive41_tickets,
                              first=DRIVE41_FIRST_ELIGIBLE):
    """Why a fired race cannot be verified as forward evidence, or None.

    Required order: frozen_at <= saved_at < scheduled post <= result captured_at."""
    if str(pre.get('race_id') or '')[-12:-4] < first:
        return 'BEFORE_FIRST_ELIGIBLE_CARD'
    if final is None or not pre.get('final_sha256') or pre['final_sha256'] != final.get('sha256'):
        return 'FINAL_NOT_IDENTICAL'
    frozen, post = _d41_time(pre.get('frozen_at')), _d41_time(final.get('scheduled_post_at'))
    if frozen is None or post is None:
        return 'TIME_UNKNOWN'
    frozen_post = _d41_time(pre.get('scheduled_post_at'))
    if frozen_post is None:
        return 'FROZEN_POST_TIME_UNKNOWN'
    if frozen_post != post:  # held until the change of the post time is traced
        return 'POST_TIME_MISMATCH'
    if post.astimezone(_D41_JST).strftime('%Y%m%d') != str(pre.get('race_id') or '')[-12:-4]:
        return 'RACE_DATE_MISMATCH'  # post time on another JST day than the race id: held until the change is traced
    if frozen >= post:
        return 'FROZEN_NOT_BEFORE_POST'
    # frozen_at is the start of the whole batch; the last commit of this race's file bounds when it was saved
    if saved_at is None:
        return 'SAVED_AT_UNKNOWN'
    if saved_at >= post:
        return 'SAVED_NOT_BEFORE_POST'
    if saved_at < frozen.replace(microsecond=0):  # git stores whole seconds
        return 'SAVED_BEFORE_FROZEN'
    if official is not None:
        captured = _d41_time(official.get('captured_at'))
        if captured is None:
            return 'RESULT_TIME_UNKNOWN'
        if captured < post:
            return 'RESULT_BEFORE_POST'
    if any(pre['arms'][a]['tickets'] != build(final, control=a != arms[0]) for a in arms):
        return 'TICKETS_NOT_REPRODUCED'  # selection, stake, position and arm must all match the signed FINAL
    return None


def drive41_result_bound(result, final):
    """Same binding as jra_production_postresult._saved_request: the stored result belongs to this race and FINAL."""
    refs = result.get('frozen_prediction_ref') or {}
    return (result.get('race_id') == final.get('race_id') and result.get('result_lane') == 'PRODUCTION'
            and bool(final.get('sha256')) and refs.get('immutable_final_sha256') == final['sha256']
            and bool(final.get('final_receipt_sha256'))
            and refs.get('final_receipt_sha256') == final['final_receipt_sha256']
            and (result.get('official_result') or {}).get('status') == 'OFFICIAL'
            and (result.get('settlement') or {}).get('status') == 'SETTLED')


def evaluate_drive41_forward(root=ROOT, saved_at=_d41_git_saved_at, names=DRIVE41_ARMS, build=drive41_tickets, mark=None,
                             first=DRIVE41_FIRST_ELIGIBLE, gate=DRIVE41_RACE_GATE):
    """Forward count for DRIVE41 (or, with names/build, DRIVE42): races where BOTH arms were frozen and every time / identity check holds."""
    codes = {}
    mark = mark or (lambda row, final, official: _d41_heads(row, drive41_plan(final), official))
    rows, excluded, n = [], [], dict.fromkeys(('both_arms_fired_races', 'verified_races', 'result_missing_races', 'result_unbound_races',
                                               'unsettleable_races', 'comparable_races'), 0)
    for p in sorted(glob.glob(str(root / FWD / '*' / 'pre_result.json'))):
        rid = Path(p).parent.name
        pre = _d43_load(p)
        if not isinstance(pre, dict):
            excluded.append({'race_id': rid, 'reason': 'PRE_PARSE_INVALID' if pre is _D43_BAD else 'PRE_STRUCTURE_INVALID'})
            continue
        entries = pre.get('arms')
        if entries is None:
            entries = {}
        if not isinstance(entries, dict) or any(
                entries.get(a) is not None and (not isinstance(entries[a], dict) or
                                                 entries[a].get('tickets') is not None and not isinstance(entries[a]['tickets'], list))
                for a in names):
            # a list / string arm or ticket container: unresolved, not a crash of the whole roster (CP029 D41_42.patch, n448).
            # An arm that did not fire (missing / None / no tickets) is a normal record and is skipped as before.
            excluded.append({'race_id': rid, 'reason': 'PRE_ARMS_INVALID'})
            continue
        arms = {a: (entries.get(a) or {}).get('tickets') for a in names}
        if not all(arms.values()):
            continue
        if pre.get('race_id') != rid:
            excluded.append({'race_id': rid, 'reason': 'RACE_ID_MISMATCH'})
            continue
        n['both_arms_fired_races'] += 1
        fp, rp = root / 'runtime/final_artifacts' / f'{rid}.json', root / 'runtime/results' / f'{rid}.json'
        has_final, has_result = fp.exists(), rp.exists()
        final = _d43_load(fp) if has_final else None
        result = _d43_load(rp) if has_result else None
        if has_final and not isinstance(final, dict):
            excluded.append({'race_id': rid, 'reason': 'FINAL_PARSE_INVALID' if final is _D43_BAD else 'FINAL_STRUCTURE_INVALID'})
            continue
        if has_result and (not isinstance(result, dict) or any(
                result.get(k) is not None and not isinstance(result[k], dict)
                for k in ('frozen_prediction_ref', 'official_result', 'settlement'))):
            excluded.append({'race_id': rid, 'reason': 'RESULT_PARSE_INVALID' if result is _D43_BAD else 'RESULT_STRUCTURE_INVALID'})
            continue
        bound = result is not None and final is not None and drive41_result_bound(result, final)
        official = result['official_result'] if bound else None
        if final is not None and final.get('race_id') != rid:
            reason = 'RACE_ID_MISMATCH'
        else:
            saved = saved_at(Path(p))
            try:
                reason = drive41_forward_exclusion(pre, final, official, saved, names, build, first)
                if not reason and official is not None and _d41_finish_disagrees(official, final):
                    reason = 'FINISH_ORDER_INVALID'
            except (ValueError, TypeError, AttributeError, KeyError, IndexError, OverflowError):
                reason = 'NESTED_RECORD_INVALID'
        if reason:
            excluded.append({'race_id': rid, 'reason': reason})
            continue
        n['verified_races'] += 1
        codes[str(pre.get('code_sha256'))] = codes.get(str(pre.get('code_sha256')), 0) + 1
        if official is None:  # no file yet, or a file that cannot be tied to this race and FINAL
            n['result_missing_races' if result is None else 'result_unbound_races'] += 1
            continue
        row = _d41_compare(final, official, arms, names)
        if row is None:
            n['unsettleable_races'] += 1
            continue
        try:
            marked = mark({'race_id': rid, **row}, final, official)
        except (ValueError, TypeError, AttributeError, KeyError, IndexError, OverflowError):
            n['unsettleable_races'] += 1
            excluded.append({'race_id': rid, 'reason': 'MARK_INVALID'})
            continue
        n['comparable_races'] += 1
        rows.append(marked)
    return {'classification': 'FORWARD_OOS (both arms frozen, saved before post)',
            'first_eligible': first, 'race_gate': gate,
            'note': 'race_gate counts comparable_races, not the generic summary races',
            'code_sha256_races': codes,  # replay code that froze the verified races; check against the merged version
            'summary': {**n, **_d41_agg(rows, names)},
            # supplementary: refunds can leave the arms with different effective investments
            'equal_effective_investment': (lambda q: {'races': len(q), **_d41_agg(q, names)})(
                [x for x in rows if len({x[a]['investment'] for a in ('baseline', *names)}) == 1]), 'excluded': excluded, 'rows': rows}


# ---- DRIVE42: adopted W width, keep the old method's trios (n394), record only ----
# (中央版 Drive 精読タスク, 2026-12-20; profiles/KM_JRA_FORWARD_OOS_PREREG_20261226_DRIVE42.json)
DRIVE42_FIRST_ELIGIBLE = '20261226'
DRIVE42_RACE_GATE = '60 (closed at 120)'
DRIVE42_ARMS = ('W_WIDTH_TRIO_HOLD', 'W_WIDTH_TRIO_HOLD_STATIC_NEXT_CONTROL')


def _d42_trio(t):
    return (frozenset(map(_d41_key, t['selection'])) if str(t.get('bet_type') or '').upper() == 'TRIO' else None)


def drive42_plan(f):
    """{remove: [index], restore: [old-method trio], control: [[a, b, c]]} or None, all of the same length k.

    remove: exactas / trifectas NOT headed by the added head, last in the cut-back order (CORE first, then MEC order).
    restore: trios of the old method missing from production, first in the same order.
    control: the best Static trios (smallest rank sum, then smallest worst rank) in neither card."""
    rec = (f.get('final_prediction_package') or {}).get('w_width_adoption') or f.get('w_width_adoption') or {}
    if rec.get('status') != 'APPLIED' or not rec.get('added_head'):
        return None
    tk = (f.get('final_ticket') or {}).get('tickets') or []
    old = rec.get('baseline_tickets') or []
    have = {_d42_trio(t) for t in tk} - {None}
    order = lambda seq: (lambda i: (seq[i].get('mec_tier') != 'CORE', i))
    lost = [old[i] for i in sorted(range(len(old)), key=order(old)) if _d42_trio(old[i]) and _d42_trio(old[i]) not in have]
    free = [i for i in sorted(range(len(tk)), key=order(tk), reverse=True)
            if str(tk[i].get('bet_type') or '').upper() in ('EXACTA', 'TRIFECTA') and not _d41_is_head(tk[i], rec['added_head'])]
    k = min(len(lost), len(free))
    if not k:
        return None
    rank = [str(r) for r in (f.get('static_prediction') or {}).get('ranking') or []]
    used = have | {_d42_trio(t) for t in old}
    ctrl = [c for c in sorted(itertools.combinations(range(len(rank)), 3), key=lambda c: (sum(c), c[2], c))
            if frozenset(_d41_key(rank[i]) for i in c) not in used][:k]
    if len(ctrl) < k:
        return None
    return {'remove': sorted(free[:k]), 'restore': lost[:k], 'control': [[rank[i] for i in c] for c in ctrl]}


def drive42_tickets(f, control=False):
    plan = drive42_plan(f)
    if plan is None:
        return None
    tk = copy.deepcopy(f['final_ticket']['tickets'])
    for j, i in enumerate(plan['remove']):
        sel = plan['control'][j] if control else [str(x) for x in plan['restore'][j]['selection']]
        new = _d31_ticket('TRIO', sorted(sel, key=int), 'DRIVE42_STATIC_NEXT_TRIO' if control else 'DRIVE42_OLD_METHOD_TRIO')
        new['stake'] = int(tk[i].get('stake', 100))
        tk[i] = new
    return tk


def _drive42_arm(control, tag):
    def fn(f):
        tk = drive42_tickets(f, control)
        if tk is None:
            return False
        f['_replace_tickets'] = tk
        return True
    fn.__name__ = tag.lower()
    return fn


CANDIDATES.update({a: _drive42_arm(a != DRIVE42_ARMS[0], a) for a in DRIVE42_ARMS})

# DRIVE44 (地方/ばんえい Drive 精読タスク J2, 2026-12-23 03時台 JST; profiles/KM_JRA_FORWARD_OOS_PREREG_20261226_DRIVE44.json).
#  n375 FORM_FRESH_P3: 近走の古さ。地方 B3 FORMAGE (runtime/local_autopilot/b3_labels.form_age_shift) と同じ定義を
#  凍結出馬表の recent_runs に当てる。UP（減衰で +0.03 超上がる＝良い走りが新しい）の P3 外を Static 上位から最大2頭 P3 に残す。
#  対照は UP でない P3 外を発走前の公式市場順に同数（両方とも出馬表・市場がある場合だけ発火）。記録のみ.
FORM_AGE_RECENCY = (0.30, 0.25, 0.20, 0.15, 0.10)
FORM_AGE_HALF_LIFE, FORM_AGE_BAND = 180.0, 0.03
DRIVE44_MAX = 2


def _race_day(f):
    import datetime as dt
    try:
        t = f['race_id'].split('-')[3]
        return dt.date(int(t[:4]), int(t[4:6]), int(t[6:8]))
    except (KeyError, IndexError, TypeError, ValueError, AttributeError):
        return None


def form_age_shift_jra(runner, race_day):
    """Day-decayed minus plain recency-weighted relative finish (last 5 placed starts before race_day); None under 2."""
    import datetime as dt
    if race_day is None:
        return None
    rows = []
    for x in runner.get('recent_runs') or []:
        try:
            g = (race_day - dt.date.fromisoformat(str(x.get('date')))).days
            fin, n = int(x.get('finish')), int(x.get('field_size'))
        except (TypeError, ValueError):
            continue
        if g <= 0 or n < 2 or not 1 <= fin <= n:
            continue
        rows.append((g, (n - fin) / (n - 1)))
    rows.sort()
    rows = rows[:len(FORM_AGE_RECENCY)]
    if len(rows) < 2:
        return None
    plain = FORM_AGE_RECENCY[:len(rows)]
    dec = [w * 2 ** (-g / FORM_AGE_HALF_LIFE) for w, (g, _) in zip(plain, rows)]
    return (sum(w * q for w, (_, q) in zip(dec, rows)) / sum(dec)
            - sum(w * q for w, (_, q) in zip(plain, rows)) / sum(plain))


def _drive44_picks(f, control):
    rc_ = race_card(f)
    mk = market_ranking(f)
    if rc_ is None or mk is None:
        return None
    _, runners = rc_
    day = _race_day(f)
    band = set()
    for k, r in runners.items():
        d = form_age_shift_jra(r, day)
        if d is not None and d > FORM_AGE_BAND:
            band.add(k)
    taken = set(_live(f, 'P3'))
    hit = [k for k in _static_order(f) if k in band and k not in taken][:DRIVE44_MAX]
    if not hit:
        return None
    ctl = [k for k in (str(x) for x in mk) if k not in band and k not in taken][:len(hit)]
    if len(ctl) != len(hit):
        return None
    return ctl if control else hit


def _drive44_arm(control, tag):
    def fn(f):
        picks = _drive44_picks(f, control)
        return bool(picks) and _add_thirds(f, picks, tag)
    fn.__name__ = tag.lower()
    return fn


CANDIDATES.update({
    'FORM_FRESH_P3': _drive44_arm(False, 'FORM_FRESH_P3'),
    'FORM_FRESH_MARKET_CONTROL': _drive44_arm(True, 'FORM_FRESH_MARKET_CONTROL'),
})


def drive42_review(dates, root=ROOT):
    """Known-result reference (NOT forward OOS). Pre-adoption FINALs are emulated; baseline = the adopted rule."""
    rows, n = [], dict.fromkeys(('width_applied_races', 'both_arms_fired_races', 'result_missing_races',
                                 'unsettleable_races', 'comparable_races'), 0)
    for d in dates:
        for p in sorted(glob.glob(str(root / f'runtime/final_artifacts/KM-JRA-*-{d}-R*.json'))):
            final = json.loads(Path(p).read_text())
            if not (final.get('final_ticket') or {}).get('tickets'):
                continue
            rec = (final.get('final_prediction_package') or {}).get('w_width_adoption')
            if rec is None:
                final = _d41_emulate_adoption(final)
            if final is None or (rec is not None and rec.get('status') != 'APPLIED'):
                continue
            n['width_applied_races'] += 1
            if drive42_plan(final) is None:
                continue
            n['both_arms_fired_races'] += 1
            rp = root / 'runtime/results' / f'{Path(p).stem}.json'
            if not rp.exists():
                n['result_missing_races'] += 1
                continue
            official = json.loads(rp.read_text())['official_result']
            old = (rec or final.get('w_width_adoption'))['baseline_tickets']
            names = (*DRIVE42_ARMS, 'OLD_METHOD')
            row = _d41_compare(final, official, {DRIVE42_ARMS[0]: drive42_tickets(final),
                                                 DRIVE42_ARMS[1]: drive42_tickets(final, control=True), 'OLD_METHOD': old}, names)
            if row is None:
                n['unsettleable_races'] += 1
                continue
            n['comparable_races'] += 1
            rows.append({'race_id': Path(p).stem, **row})
    return {'profile': 'KM-JRA-DRIVE42-W-WIDTH-TRIO-HOLD-REVIEW-v1',
            'classification': 'KNOWN_RESULT_REPLAY / NOT_FORWARD_OOS / NON_PRODUCTION',
            'summary': {**n, **_d41_agg(rows, (*DRIVE42_ARMS, 'OLD_METHOD'))}, 'rows': rows}


def evaluate_drive42_forward(root=ROOT, saved_at=_d41_git_saved_at):
    """Same time / identity / result-binding checks and counts as DRIVE41."""
    return evaluate_drive41_forward(root, saved_at, DRIVE42_ARMS, drive42_tickets, lambda row, *_: row,
                                    DRIVE42_FIRST_ELIGIBLE, DRIVE42_RACE_GATE)


# ---- DRIVE43: research path count, third-place width per pair at the same 27 paths (n425), record only ----
# (中央版 Drive 精読タスク, 2026-12-21; profiles/KM_JRA_FORWARD_OOS_PREREG_20261226_DRIVE43.json;
#  source: Astra HQ3_JRA_CP022 J22_FUTURE.md / CANDIDATE_PREREG.json, study JRA-ASTRA-P3-27-01)
# Ordered-path capture only: no stake, purchase, payout or profit is attached, and production tickets are untouched.
# The widths were chosen on known results (the earlier 127 races), so nothing before 12/26 counts as evidence.
DRIVE43_FIRST_ELIGIBLE = '20261226'
DRIVE43_LAST_CARD = '20281231'
DRIVE43_RACE_GATE = '3240 races and 90 dates (whole last date), or 2028-12-31'
DRIVE43_ARMS = ('P3_27_VARWIDTH', 'P3_27_FIXED3_CONTROL')
DRIVE43_WIDTHS = (3, 3, 2, 4, 4, 3, 4, 2, 2)
DRIVE43_CONTROL_WIDTHS = (3,) * 9
DRIVE43_FIELD = (6, 18)
DRIVE43_FREEZE_MARGIN_S = 120
DRIVE43_SEED = 2026122122


def drive43_paths(ranking, widths=DRIVE43_WIDTHS):
    """27 ordered (1st, 2nd, 3rd) paths from one ranking, or None outside 6..18 runners.

    Heads: ranks 1-3. Seconds: the best three of the rest for each head. Pairs in head rank, then second rank.
    Thirds: the best `widths[k]` runners left after removing the pair's two."""
    rank = [str(r) for r in ranking or []]
    if len(set(rank)) != len(rank) or not DRIVE43_FIELD[0] <= len(rank) <= DRIVE43_FIELD[1]:
        return None
    pairs = [(h, s) for h in rank[:3] for s in [x for x in rank if x != h][:3]]
    if len(widths) != len(pairs) or sum(widths) != 27:
        raise ValueError('DRIVE43 widths must give 9 pairs and 27 paths')
    return [(h, s, t) for (h, s), w in zip(pairs, widths) for t in [x for x in rank if x not in (h, s)][:w]]


def drive43_capture(paths, finish_order, legal_orders=None):
    """1 if the official ordered top three is one of the paths, else 0 (None if fewer than three finishers).

    At a dead heat the official result lists one order, but every permitted order is correct: a path that keeps
    any one of `legal_orders` (official top3_orders, canonical) counts once per race (CP044 P0 J44Grade, n489)."""
    top3 = tuple(_d43_horse(x) or str(x) for x in (finish_order or [])[:3])
    if len(top3) < 3 or paths is None:
        return None
    ok = {top3} | {tuple(o) for o in (legal_orders or [])}
    return int(bool(ok & set(paths)))


def _d43_legal_orders(official):
    """Canonical permitted top-three orders from official top3_orders, [] when absent or malformed.

    Malformed or disagreeing lists are caught by drive43_forward_exclusion (FINISH_ORDER_INVALID); here they never
    widen the capture (n489)."""
    legal = (official or {}).get('top3_orders')
    if not isinstance(legal, list):
        return []
    out = []
    for row in legal:
        if not isinstance(row, list) or len(row) != 3:
            return []
        order = _d43_canon(row)
        if not order or len(set(order)) != 3:
            return []
        out.append(order)
    return out


def _d43_horse(x):
    """Canonical horse number ('1'..'18') or None: bool, blank, None, non-ASCII digits and out-of-range values are
    not horse numbers. '01' and 1 both become '1', so an alias cannot hide a duplicated runner (CP027 J27_IDENT, n439)."""
    if isinstance(x, bool):
        return None
    if isinstance(x, int):
        v = x
    elif isinstance(x, str) and x.isascii() and x.isdigit():
        v = int(x)
    else:
        return None
    return str(v) if 1 <= v <= DRIVE43_FIELD[1] else None


def _d43_canon(seq):
    """Canonical list of horse numbers, or None if any element is not a horse number."""
    out = [_d43_horse(x) for x in seq]
    return None if any(x is None for x in out) else out


def _d43_ranking(final):
    raw = (final.get('static_prediction') or {}).get('ranking')
    if not isinstance(raw, list):
        return None
    return _d43_canon(raw) or None


def _d43_roster(final):
    """Runner set the FINAL was computed on (evidence_feature_compiler_attestation.runners), canonical, or None."""
    att = final.get('evidence_feature_compiler_attestation')
    if not isinstance(att, dict):
        return None  # non-dict container: runner set unknown (CP028 HOLD.patch, n443)
    runners = att.get('runners')
    if not isinstance(runners, (dict, list)) or not runners:
        return None
    c = _d43_canon(list(runners))
    return set(c) if c is not None and len(set(c)) == len(c) else None


def _d43_orders_disagree(official, final):
    """Validate the entire tie, including orders other than the listed finish (J47).
    A compact legacy row can prove consistency, never the authenticity of a result."""
    if not isinstance(official, dict):
        return True
    legal = official.get('top3_orders')
    if isinstance(legal, list) and len(legal) > 18 * 17 * 16:
        return True
    if _d41_finish_disagrees(official, final):
        return True
    groups = official.get('finish_groups')
    if official.get('top3_orders') is None:
        return (groups is not None or official.get('dead_heat') is True or
                official.get('top3_is_legacy_representative') is True)
    orders = _d43_legal_orders(official)  # distinct, on-field and including the primary, checked above
    flag = official.get('dead_heat')
    if flag is not None and flag is not (len(orders) > 1):
        return True
    legacy = official.get('top3')
    if official.get('top3_is_legacy_representative') is True and legacy is None:
        return True
    if legacy is not None and (not isinstance(legacy, list) or
                               _d43_canon(legacy) != min(orders, key=lambda o: tuple(map(int, o)))):
        return True
    # A tie occupies consecutive columns with the same participants, disjoint from other blocks.
    # All except the final block must fit exactly. The last may straddle third place.
    cols = [set(c) for c in zip(*orders)]
    expected = 1
    for i, c in enumerate(cols):
        if any(c & prev and (prev != c or cols[i - 1] != c) for prev in cols[:i]):
            return True
        remaining = len(c) - cols[:i].count(c)
        if i < 2 and cols[i + 1] != c and remaining != 1:
            return True
        expected *= remaining
    if len(orders) != expected:
        return True
    if groups is None:
        return flag is True  # a modern declared tie must include the source groups
    if not isinstance(groups, list) or not groups:
        return True
    by_rank, used = {}, set()
    field = set(_d43_ranking(final))
    for g in groups:
        if not isinstance(g, dict) or not isinstance(g.get('horse_numbers'), list):
            return True
        r, ids = g.get('finish'), _d43_canon(g['horse_numbers'])
        if (type(r) is not int or r < 1 or r in by_rank or not ids or len(set(ids)) != len(ids)
                or set(ids) & used or not set(ids) <= field):
            return True
        used.update(ids)
        by_rank[r] = set(ids)
    fo = _d43_canon(official['finish_order'])
    if not fo or len(fo) != len(set(fo)):
        return True
    pos = 0
    for r in sorted(by_rank):
        if pos < 3 and (r != pos + 1 or by_rank[r] != cols[pos]):
            return True
        end = pos + len(by_rank[r])
        if not set(fo[pos:end]) <= by_rank[r]:
            return True
        pos = end
    return pos < len(fo)


def _d43_row(final, official):
    rank = _d43_ranking(final)
    if rank is None:
        return None
    a, c = drive43_paths(rank), drive43_paths(rank, DRIVE43_CONTROL_WIDTHS)
    if a is None:
        return None
    if _d43_orders_disagree(official, final):
        return None
    legal = _d43_legal_orders(official)
    ka = drive43_capture(a, official.get('finish_order'), legal)
    kc = drive43_capture(c, official.get('finish_order'), legal)
    if ka is None:
        return None
    return {'date': str(final.get('race_id') or '')[-12:-4], DRIVE43_ARMS[0]: ka, DRIVE43_ARMS[1]: kc, 'diff': ka - kc}


def drive43_day_interval(rows, n_boot=100000, seed=DRIVE43_SEED):
    """Mean capture difference (candidate - control, one vote per race) and a paired meeting-day bootstrap 95% interval."""
    import numpy as np
    days = sorted({r['date'] for r in rows})
    if not rows:
        return {'races': 0, 'dates': 0, 'diff': None, 'ci95': None}
    s = np.array([sum(r['diff'] for r in rows if r['date'] == d) for d in days], dtype=float)
    n = np.array([sum(1 for r in rows if r['date'] == d) for d in days], dtype=float)
    out = {'races': int(n.sum()), 'dates': len(days), 'diff': float(s.sum() / n.sum())}
    if len(days) < 4:
        return {**out, 'ci95': None, 'note': 'fewer than 4 dates: no interval'}
    g = np.random.Generator(np.random.PCG64(seed))
    idx = g.integers(0, len(days), size=(n_boot, len(days)))
    lo, hi = np.quantile(s[idx].sum(1) / n[idx].sum(1), [0.025, 0.975])
    return {**out, 'ci95': [float(lo), float(hi)]}


def drive43_verdict(summary):
    """HOLD until the gate; then SUPPORTED (lower > 0), WORSE (upper < 0) or NO_DIFFERENCE."""
    if summary.get('races', 0) < 3240 or summary.get('dates', 0) < 90 or not summary.get('ci95'):
        return 'HOLD'
    lo, hi = summary['ci95']
    return 'SUPPORTED' if lo > 0 else 'WORSE' if hi < 0 else 'NO_DIFFERENCE'


def drive43_review(dates, root=ROOT):
    """Known-result reference (NOT forward OOS, NOT evidence): the stored Static ranking of each FINAL."""
    rows = []
    for d in dates:
        for p in sorted(glob.glob(str(root / f'runtime/final_artifacts/KM-JRA-*-{d}-R*.json'))):
            rp = root / 'runtime/results' / f'{Path(p).stem}.json'
            if not rp.exists():
                continue
            row = _d43_row(json.loads(Path(p).read_text()), json.loads(rp.read_text())['official_result'])
            if row is not None:
                rows.append({'race_id': Path(p).stem, **row})
    summ = drive43_day_interval(rows, n_boot=10000)
    return {'profile': 'KM-JRA-DRIVE43-P3-WIDTH-REVIEW-v1',
            'classification': 'KNOWN_RESULT_REPLAY / NOT_FORWARD_OOS / NON_PRODUCTION / NOT_EVIDENCE',
            'summary': {**summ, **{a: sum(r[a] for r in rows) for a in DRIVE43_ARMS}}, 'rows': rows}


def drive43_forward_exclusion(final, official, saved_at, first=DRIVE43_FIRST_ELIGIBLE, last=DRIVE43_LAST_CARD):
    """Why a FINAL cannot count as forward evidence for DRIVE43, or None.

    The paths are a fixed function of the frozen Static ranking, so the FINAL (saved >= 120 s before the
    scheduled post, on the race id's JST day) is the frozen input. Unresolved races stay on the roster."""
    rid = str(final.get('race_id') or '')
    if not (first <= rid[-12:-4] <= last):
        return 'OUTSIDE_PERIOD'
    sp = final.get('static_prediction')
    if not isinstance(sp, dict):
        return 'RANKING_INVALID'  # a list / string container must not raise for the whole roster (CP028 HOLD.patch, n443)
    raw = sp.get('ranking')
    if not isinstance(raw, list) or not raw:
        return 'RANKING_INVALID'  # missing / empty / non-list ranking: unresolved, never FIELD_OUTSIDE_6_18 (CP026 #833)
    rank = _d43_canon(raw)
    if rank is None or len(set(rank)) != len(rank):
        # duplicated runner (also via aliases such as '1' / '01'), blank, None, bool or a number outside 1..18:
        # unresolved, not a legitimate field exclusion (CP027 J27_IDENT, n439)
        return 'RANKING_INVALID'
    roster = _d43_roster(final)
    if roster is None:
        return 'RANKING_ROSTER_UNKNOWN'  # the frozen runner set cannot be checked: unresolved (n439)
    if set(rank) != roster:
        return 'RANKING_ROSTER_MISMATCH'  # partial save / extra or missing runner vs the computed field: unresolved (n439)
    if drive43_paths(rank) is None:
        return 'FIELD_OUTSIDE_6_18'
    post = _d41_time(final.get('scheduled_post_at'))
    if post is None or not final.get('sha256'):
        return 'TIME_OR_IDENTITY_UNKNOWN'
    if post.astimezone(_D41_JST).strftime('%Y%m%d') != rid[-12:-4]:
        return 'RACE_DATE_MISMATCH'
    if saved_at is None:
        return 'SAVED_AT_UNKNOWN'
    if (post - saved_at).total_seconds() < DRIVE43_FREEZE_MARGIN_S:
        return 'SAVED_WITHIN_120S_OF_POST'
    if official is None:
        return 'RESULT_UNRESOLVED'
    captured = _d41_time(official.get('captured_at'))
    if captured is None or captured < post:
        return 'RESULT_TIME_INVALID'
    fo = official.get('finish_order')
    if fo is not None and not isinstance(fo, list):
        return 'FINISH_ORDER_INVALID'  # e.g. "123" must not pass as a list (CP026 #833)
    if len(fo or []) < 3:
        if (official.get('top3_orders') is not None or official.get('finish_groups') is not None
                or official.get('dead_heat') is True or official.get('top3_is_legacy_representative') is True):
            return 'FINISH_ORDER_INVALID'
        return 'FEWER_THAN_3_FINISHERS'
    top3 = [_d43_horse(x) for x in fo[:3]]
    if None in top3 or len(set(top3)) != 3 or not set(top3) <= set(rank):
        return 'FINISH_ORDER_INVALID'  # duplicated or off-field finisher: unresolved (CP025 J25_829), never a double miss
    if _d43_orders_disagree(official, final):
        return 'FINISH_ORDER_INVALID'  # malformed permitted orders, or the listed order is not one of them (n489)
    return None


def _d43_load(path):
    """Parsed JSON or the sentinel _D43_BAD for unreadable bytes / invalid JSON (one bad file must not stop the roster)."""
    try:
        return json.loads(Path(path).read_text())
    except (UnicodeDecodeError, ValueError, OSError):
        return _D43_BAD


_D43_BAD = object()


def _d43_today_jst():
    return _d41dt.datetime.now(_D41_JST).strftime('%Y%m%d')


def evaluate_drive43_forward(root=ROOT, saved_at=_d41_git_saved_at, n_boot=100000, today=None, plan=None, calendar=None):
    """Forward judging. A meeting date counts as closed only once it is before `today` (JST); the gate date must be
    closed or the verdict stays HOLD (CP028 J28_CLOSED: one more race on the gate day can flip SUPPORTED ->
    NO_DIFFERENCE, and a FINAL not yet saved is invisible to file listing). Unreadable or wrongly shaped FINAL /
    result files stay on the roster as unresolved instead of stopping the run (CP028 HOLD.patch, n443)."""
    rows, excluded = [], []
    for p in sorted(glob.glob(str(root / 'runtime/final_artifacts/KM-JRA-*-R*.json'))):
        rid = Path(p).stem
        if not (DRIVE43_FIRST_ELIGIBLE <= rid[-12:-4] <= DRIVE43_LAST_CARD):
            continue
        final = _d43_load(p)
        if final is _D43_BAD:
            excluded.append({'race_id': rid, 'reason': 'FINAL_PARSE_INVALID'})
            continue
        if not isinstance(final, dict) or final.get('race_id') != rid:
            excluded.append({'race_id': rid, 'reason': 'FILE_ID_MISMATCH'})  # stays on the roster as unresolved
            continue
        rp = root / 'runtime/results' / f'{rid}.json'
        result = _d43_load(rp) if rp.exists() else None
        if result is _D43_BAD:
            excluded.append({'race_id': rid, 'reason': 'RESULT_PARSE_INVALID'})
            continue
        if result is not None and (not isinstance(result, dict) or any(
                result.get(k) is not None and not isinstance(result[k], dict)
                for k in ('frozen_prediction_ref', 'official_result', 'settlement'))):
            excluded.append({'race_id': rid, 'reason': 'RESULT_STRUCTURE_INVALID'})
            continue
        official = result['official_result'] if result is not None and drive41_result_bound(result, final) else None
        saved = saved_at(Path(p))
        try:
            reason = drive43_forward_exclusion(final, official, saved)
            if not reason and _d41_finish_disagrees(official, final):
                reason = 'FINISH_ORDER_INVALID'
        except (ValueError, TypeError, AttributeError, KeyError, IndexError, OverflowError):
            reason = 'NESTED_RECORD_INVALID'
        if reason:
            excluded.append({'race_id': rid, 'reason': reason})
            continue
        rows.append({'race_id': rid, **_d43_row(final, official)})
    today = today or _d43_today_jst()
    closed = (_d41dt.datetime.strptime(today, "%Y%m%d") - _d41dt.timedelta(days=1)).strftime('%Y%m%d')
    schedule = drive43_schedule_check(rows, excluded, root=root, plan=plan, calendar=calendar)
    return drive43_gate_report(rows, excluded, n_boot=n_boot, closed_through=closed, schedule=schedule)


# ---- DRIVE43 roster vs the day plan saved before the races (CP029 J29_COMPLETE, n449) ----
DRIVE43_SCHEDULE_BENIGN = ('SCHEDULE_SCOPE_EXCLUDED', 'SOURCE_GAP_NO_FINAL')


def _d43_day_plan(root, date):
    """(management race ids, scope-excluded ids) from runtime/jra_race_day_plan/<YYYY-MM-DD>.json, or None."""
    p = Path(root) / 'runtime/jra_race_day_plan' / f'{date[:4]}-{date[4:6]}-{date[6:]}.json'
    d = _d43_load(p) if p.exists() else None
    if not isinstance(d, dict) or d.get('race_date') not in (date, p.stem):
        return None
    ids = d.get('management_race_ids')
    if (not isinstance(ids, list) or not ids or
            not all(isinstance(x, str) and _re.fullmatch(r'KM-JRA-[A-Z0-9]{3}-' + date + r'-R[0-9]{2}', x) for x in ids)
            or len(set(ids)) != len(ids)):
        return None
    held = d.get('scope_exclusions', [])
    if not isinstance(held, list) or not all(isinstance(v, dict) and isinstance(v.get('race_id'), str) for v in held):
        return None
    ex = {v['race_id'] for v in held}
    if not ex <= set(ids) or len(ex) != len(held):
        return None

    def ok(t, key):
        import hashlib
        value = {k: v for k, v in t.items() if k != key}
        raw = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()
        return t.get(key) == hashlib.sha256(raw).hexdigest()

    if 'cohort' in d:
        c = d['cohort']
        if not isinstance(c, dict) or not ok(c, 'sha256') or not ok(d, 'plan_sha256'):
            return None
        if c.get('race_ids') != sorted(set(ids) - ex) or c.get('race_count') != len(ids) - len(ex):
            return None
    elif 'plan_sha256' in d and not ok(d, 'plan_sha256'):
        return None
    return set(ids), ex


# ---- DRIVE43 meeting calendar registered apart from the day-plan generator (CP031 J31_CLAUDE / FINDINGS §1, n459) ----
DRIVE43_CALENDAR = 'runtime/jra_index_research/drive43_meeting_calendar.json'


def _d43_calendar(root, with_slots=False):
    """({YYYYMMDD: scheduled race count}, covered_through YYYYMMDD) or None when absent / wrongly shaped.
    The list must come from a source independent of the day-plan generator (e.g. the JRA published meeting
    calendar copied by hand); a plan file whose name and content agree does not prove a date is complete.
    Optional race_ids {YYYYMMDD: [race_id, ...]} binds venue and race number as well as the count: a same-count
    substitution (阪神 -> 京都) passes the count check (Astra HQ3_JRA_CP033 J33slots, synthetic). A malformed
    race_ids list makes the whole calendar unreadable (never silently dropped). with_slots=True returns
    (dates, covered_through, race_ids or None)."""
    p = Path(root) / DRIVE43_CALENDAR
    d = _d43_load(p) if p.exists() else None
    if not isinstance(d, dict) or not isinstance(d.get('dates'), dict) or not isinstance(d.get('source'), str):
        return None
    if not d['source'].strip():
        return None
    ct = d.get('covered_through')
    if not (isinstance(ct, str) and _re.fullmatch(r'20[0-9]{6}', ct)):
        return None
    slots = d.get('race_ids')
    if 'race_ids' in d and (not isinstance(slots, dict) or set(slots) != set(d['dates'])):
        return None
    out, slot_out = {}, {}
    for k, v in d['dates'].items():
        if not (isinstance(k, str) and _re.fullmatch(r'20[0-9]{6}', k) and k <= ct):
            return None
        if isinstance(v, bool) or not isinstance(v, int) or not 1 <= v <= 48:
            return None
        out[k] = v
        if slots is not None:
            items = slots[k]
            pat = r'KM-JRA-[A-Z]{3}-' + k + r'-R(?:0[1-9]|1[0-2])'
            # strings first: set() of a nested list/dict raised TypeError instead of refusing the calendar (CP035)
            if (not isinstance(items, list) or len(items) != v
                    or not all(isinstance(x, str) and _re.fullmatch(pat, x) for x in items) or len(set(items)) != v):
                return None
            slot_out[k] = sorted(items)
    if with_slots:
        return out, ct, (slot_out if slots is not None else None)
    return out, ct


def _d43_gap_encoding(obj):
    # jra_execution_maturity_bridge._canon; this checks internal continuity only.
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()


def _d43_prep_matches(g, rid, stage, runs):
    """A full preparation must carry the report and manifest stamps. Keep compact gap markers separate."""
    from datetime import datetime, timedelta, timezone
    import hashlib

    def stamped(doc):
        return doc.get('sha256') == hashlib.sha256(
            _d43_gap_encoding({k: v for k, v in doc.items() if k != 'sha256'})).hexdigest()

    m = g.get('source_checkpoint_manifest')
    if 'status' in g and g['status'] not in ('PRODUCTION_HANDOFF_BLOCKED', 'PARTIAL_EXACT_GAP_IDENTIFIED'):
        return False
    if 'independent_blockers' in g:
        b = g['independent_blockers']
        if not isinstance(b, list) or not b or not isinstance(b[0], dict) or b[0].get('stage') != stage:
            return False
    if 'source_checkpoint_manifest' in g and (
            not isinstance(m, dict) or m.get('race_id') != rid or not m.get('source_execution_id')):
        return False
    if 'sha256' not in g and not (m and 'sha256' in m):
        # A full preparation without stamps cannot be silently reduced to a short marker.
        return m is None or set(m) == {'race_id', 'source_execution_id'}
    if (not m or not stamped(m) or 'status' not in g or 'independent_blockers' not in g
            or g.get('family_id') != 'JRA' or g.get('production_prediction_change') is not False
            or g.get('production_full_pipeline_ready') is not False
            or any(not isinstance(m.get(k), str) or not m[k].strip()
                   for k in ('runtime_revision', 'source_freeze_at', 'prediction_cutoff'))
            or any(not isinstance(m.get(k), str) or not _re.fullmatch('[0-9a-f]{64}', m[k])
                   for k in ('source_snapshot_sha256', 'receipt_sha256'))):
        return False
    start, end = [datetime.fromisoformat(m[k].replace('Z', '+00:00'))
                  for k in ('source_freeze_at', 'prediction_cutoff')]
    if (start.utcoffset() is None or end.utcoffset() is None or start >= end
            or end.astimezone(timezone(timedelta(hours=9))).strftime('%Y%m%d') != rid.split('-')[3]):
        return False
    if not runs:
        return stamped(g)
    # record_formal_failure adds the history and may append one explanatory hint after preparation.
    before = {k: v for k, v in g.items() if k not in ('formal_execution_failure', 'formal_execution_failures')}
    if stamped(before):
        return True
    if any(before.get('auto_handoff_error') == 'FORMAL_WORKFLOW_FAILED:' + str(v.get('error') or v.get('conclusion'))
           for v in runs.values()):
        before.pop('auto_handoff_error')
        return stamped(before)
    return False


def _d43_gap_record_ok(path, rid):
    """Unparseable evidence remains on HOLD. No signature, eligibility or authority is inferred."""
    try:
        return _d43_gap_contents_ok(path, rid)
    except (KeyError, IndexError, TypeError, ValueError, OverflowError, RecursionError, OSError):
        return False


def _d43_gap_contents_ok(path, rid):
    """One runtime/exact_gaps record that can stand for "no FINAL ever existed" (CP035 J35gapGuard, n470).
    A file name alone is not evidence: empty, truncated, other-race, duplicate-key or signed-looking records
    (and symlinks) were counted as SOURCE_GAP_NO_FINAL. Shape check only, not a signature or provenance proof."""
    def unique(items):
        doc = dict(items)
        if len(doc) != len(items):
            raise ValueError('duplicate key')
        return doc
    try:
        if path.is_symlink() or not path.is_file():
            return False
        g = json.loads(path.read_text(encoding='utf-8'), object_pairs_hook=unique)
    except (ValueError, OSError, RecursionError, UnicodeDecodeError):
        return False
    if (not isinstance(g, dict) or g.get('race_id') != rid or g.get('family_id', 'JRA') != 'JRA'
            or not _re.fullmatch(_re.escape(rid) + r'-[A-Za-z0-9._-]+', path.stem)
            or g.get('signed_final', False) is not False
            or g.get('final_sha256') or g.get('immutable_final_sha256')):
        return False
    stage = g.get('first_blocked_stage')
    if not isinstance(stage, str) or not stage.strip():
        return False
    # CP036 J36guard (n478): contradictions inside the record. Still not a signature or provenance proof.
    eid = path.stem

    _d43_gap_encoding(g)  # reject non-finite values ignored by Python's permissive JSON parser
    def same_exec(doc):
        # A derived filename may append a suffix. A race ID or an arbitrary prefix is not an execution ID.
        for k in ('execution_id', 'source_execution_id'):
            if k not in doc:
                continue
            v = doc[k]
            if (not isinstance(v, str) or not v.startswith(rid + '-') or len(v) <= len(rid) + 1
                    or (v != eid and not eid.startswith(v + '-'))):
                return False
        return True

    def no_claim(doc):
        return (doc.get('family_id', 'JRA') == 'JRA'
                and all(doc.get(k, False) is False for k in (
                    'acceptance_only', 'signed_final', 'production_prediction_change', 'production_full_pipeline_ready'))
                and all(doc.get(k) in ('', None) for k in (
                    'final_sha256', 'immutable_final_sha256', 'final_receipt_sha256')))

    runs = {}
    if not same_exec(g) or not no_claim(g):
        return False
    if 'formal_execution_failures' in g or 'formal_execution_failure' in g:
        runs = g.get('formal_execution_failures')
        if not isinstance(runs, dict) or not runs:
            return False
        for k, r in runs.items():
            if (not isinstance(r, dict) or not _re.fullmatch(r'[1-9][0-9]*', k) or str(r.get('run_id')) != k
                    or r.get('race_id') != rid or r.get('family_id', 'JRA') != 'JRA'
                    or r.get('execution_id') != eid or r.get('production_prediction_change') is not False
                    or r.get('signed_final') is not False or not same_exec(r) or not no_claim(r)
                    or r.get('conclusion') not in (None, 'failure', 'timed_out', 'cancelled')
                    or not isinstance(r.get('first_failed_stage'), str) or not r['first_failed_stage'].strip()):
                return False
        # record_formal_failure keeps the numerically largest run as the latest one (not the last lexical key).
        # Typed, exact comparison (True is not run id 1), preserving numeric order on decimal keys.
        latest = max(runs, key=lambda v: (len(v), v))
        if _d43_gap_encoding(g.get('formal_execution_failure')) != _d43_gap_encoding(runs[latest]):
            return False
    m = g.get('source_checkpoint_manifest')
    if m is not None and (not isinstance(m, dict) or not same_exec(m) or not no_claim(m)):
        return False
    return _d43_prep_matches(g, rid, stage, runs)


def _d43_recorded_gap(root, rid):
    """Every gap record for the race passes the shape check, and no FINAL or settled result for it is on disk."""
    base = Path(root) / 'runtime'
    # A settled result (runtime/results/<race_id>.json) implies a frozen prediction existed (CP036 has_result, n478).
    if any((base / store / f'{rid}.json').exists() or (base / store / f'{rid}.json').is_symlink()
           for store in ('final_artifacts', 'results')):
        return False
    paths = sorted((base / 'exact_gaps').glob(f'{rid}-*.json'))
    return bool(paths) and all(_d43_gap_record_ok(q, rid) for q in paths)


def drive43_schedule_check(rows, excluded, root=ROOT, plan=None, calendar=None):
    """Check the roster against the day plan of every meeting date in the period (mutates `excluded`).

    A FINAL that was never saved (or was removed) is invisible to the file listing: with the date check alone,
    dropping one race from both the counted rows and the exclusions could turn NO_DIFFERENCE into SUPPORTED
    (CP029 J29_COMPLETE, synthetic). Each scheduled race must be accounted for: counted, excluded with a reason,
    scope-excluded in the plan, or a recorded source gap (runtime/exact_gaps/<race_id>-*.json that passes
    _d43_gap_record_ok, no FINAL on disk; CP035 n470). Anything else is SCHEDULED_FINAL_MISSING (unresolved). Dates without a readable plan, and counted
    races the plan does not list, are reported and keep the verdict HOLD up to the gate date.
    plan(date) -> (ids, scope_excluded) or None; default reads runtime/jra_race_day_plan."""
    plan = plan or (lambda d: _d43_day_plan(root, d))
    cal = calendar() if callable(calendar) else calendar if calendar is not None else _d43_calendar(root, with_slots=True)
    seen, conflicts = {}, set()
    for x in [*rows, *excluded]:
        rid = str(x['race_id'])
        date = rid[-12:-4]
        if rid in seen.setdefault(date, set()) or x.get('date',date) != date:
            conflicts.add(date)
        seen[date].add(rid)
    dates = set(seen)
    pd = Path(root) / 'runtime/jra_race_day_plan'
    for p in (pd.glob('????-??-??.json') if pd.is_dir() else []):
        d = p.stem.replace('-', '')
        if DRIVE43_FIRST_ELIGIBLE <= d <= DRIVE43_LAST_CARD:
            dates.add(d)
    cal_dates, cal_ct = cal[:2] if cal else ({}, None)
    slot_map = cal[2] if cal and len(cal) > 2 else None  # CP033 J33slots: venue + race number, not count only
    slot_mismatch = []
    off_calendar = sorted(d for d in dates if cal_ct and d <= cal_ct and d not in cal_dates)
    for d in cal_dates:  # a date that lost its plan, FINALs and results together still appears here (n459)
        if DRIVE43_FIRST_ELIGIBLE <= d <= DRIVE43_LAST_CARD:
            dates.add(d)
    no_plan, unexpected, missing, count_mismatch = [], [], [], []
    for d in sorted(dates):
        got = plan(d)
        if got is None or d in conflicts:
            no_plan.append(d)
            continue
        ids, scope_ex = got
        if d in cal_dates and len(ids) != cal_dates[d]:
            count_mismatch.append(d)
        if slot_map is not None and d in cal_dates and set(ids) != set(slot_map.get(d, ())):
            slot_mismatch.append(d)
        if seen.get(d, set()) & scope_ex:
            no_plan.append(d)
            continue
        unexpected += sorted(seen.get(d, set()) - ids)
        for rid in sorted(ids - seen.get(d, set())):
            if rid in scope_ex:
                reason = 'SCHEDULE_SCOPE_EXCLUDED'
            elif _d43_recorded_gap(root, rid):
                reason = 'SOURCE_GAP_NO_FINAL'
            else:
                reason = 'SCHEDULED_FINAL_MISSING'
                missing.append(rid)
            excluded.append({'race_id': rid, 'reason': reason})
    return {'checked_dates': len(dates) - len(no_plan), 'dates_without_plan': no_plan,
            'not_in_plan': unexpected, 'scheduled_final_missing': missing,
            'calendar': {'registered': cal is not None, 'covered_through': cal_ct,
                         'count_mismatch': count_mismatch, 'off_calendar': off_calendar,
                         'ids_checked': slot_map is not None, 'slot_mismatch': slot_mismatch}}


def drive43_gate_date(rows, races=3240, dates=90):
    """First meeting date at which the counted rows (whole dates, in date order) reach the gate, or None."""
    n, seen = 0, 0
    for d in sorted({r['date'] for r in rows}):
        n += sum(1 for r in rows if r['date'] == d)
        seen += 1
        if n >= races and seen >= dates:
            return d
    return None


def drive43_gate_report(rows, excluded, n_boot=100000, closed_through=None, schedule=None):
    """closed_through (YYYYMMDD): last meeting date known to be complete; when given, a gate date after it keeps
    the verdict HOLD (CP028 J28_CLOSED, n443). None = not checked (direct calls / known-result tests).
    The verdict is fixed on the rows up to the first gate date (CP025 J25_829): later dates are reported
    separately (for rollback_if) and never re-decide the gate. Unresolved races up to that date keep it HOLD."""
    benign = ('OUTSIDE_PERIOD', 'FIELD_OUTSIDE_6_18', *DRIVE43_SCHEDULE_BENIGN)
    gd = drive43_gate_date(rows)
    # schedule (drive43_schedule_check, n449): None = not checked (direct calls / known-result tests)
    sched_dates = [] if schedule is None else [*schedule['dates_without_plan'],
                                               *(str(r)[-12:-4] for r in schedule['not_in_plan'])]
    cal = (schedule or {}).get('calendar')  # absent = not checked (legacy callers)
    if cal is not None:
        sched_dates += [*cal.get('count_mismatch', []), *cal.get('off_calendar', []), *cal.get('slot_mismatch', [])]
    sched_open = any(gd is None or d <= gd for d in sched_dates)
    # n459: the gate date must lie inside an independently registered meeting calendar
    if cal is not None and gd is not None and (not cal.get('registered') or (cal.get('covered_through') or '') < gd):
        sched_open = True
    upto = [r for r in rows if gd is None or r['date'] <= gd]
    later = [r for r in rows if gd is not None and r['date'] > gd]
    unresolved = sum(1 for x in excluded if x['reason'] not in benign and (gd is None or str(x['race_id'])[-12:-4] <= gd))
    summ = drive43_day_interval(upto, n_boot=n_boot)
    return {'classification': 'FORWARD_OOS research path count (no stake, no payout)',
            'first_eligible': DRIVE43_FIRST_ELIGIBLE, 'race_gate': DRIVE43_RACE_GATE,
            'summary': {**summ, 'gate_date': gd, 'unresolved_on_roster': unresolved,
                        'gate_day_closed': None if closed_through is None or gd is None else gd <= closed_through,
                        'schedule_check': schedule,
                        'verdict': 'HOLD' if unresolved or sched_open or (closed_through is not None and gd is not None
                                                            and gd > closed_through) else drive43_verdict(summ)},
            'after_gate': drive43_day_interval(later, n_boot=n_boot) if later else None,
            'excluded': excluded, 'rows': rows}


def _settle(f, official):
    s = settle_final(f, official)
    return s.get('effective_investment', s.get('total_investment', 0)) or 0, s.get('total_payout', 0) or 0


def run(dates, root=ROOT):
    rows = []
    for d in dates:
        for p in sorted(glob.glob(str(root / f'runtime/final_artifacts/KM-JRA-*-{d}-R*.json'))):
            rid = Path(p).stem
            rp = root / 'runtime/results' / f'{rid}.json'
            if not rp.exists():
                continue
            final = json.loads(Path(p).read_text())
            if not (final.get('final_ticket') or {}).get('tickets'):
                continue  # PAPER / NO-BET: not in the paid denominator
            official = json.loads(rp.read_text())['official_result']
            top3 = [str(x) for x in official['finish_order'][:3]]
            base_inv, base_pay = _settle(final, official)
            mk = market_ranking(final, root)
            row = {'race_id': rid, 'top3': top3, 'baseline': {'investment': base_inv, 'payout': base_pay,
                   'W_hit': top3[0] in _live(final, 'W'), 'P2_hit': top3[1] in _live(final, 'P2')},
                   'winner_market_rank': mk.index(top3[0]) + 1 if mk and top3[0] in mk else None}
            for name, fn in CANDIDATES.items():
                f = copy.deepcopy(final)
                if not fn(f):
                    row[name] = None
                    continue
                if f.get('_skip_bet'):
                    row[name] = {'investment': 0, 'payout': 0, 'W_hit': row['baseline']['W_hit'],
                                 'P2_hit': row['baseline']['P2_hit'], 'tickets': 0, 'skipped': True}
                    continue
                if f.get('_drop_bet_types') or f.get('_cap_tickets') or f.get('_replace_tickets') is not None:
                    tk, inv0 = _filtered_tickets(f)
                    f['final_ticket'] = {**f['final_ticket'], 'tickets': tk, 'total_investment': inv0}
                    inv, pay = _settle(f, official) if tk else (0, 0)
                    row[name] = {'investment': inv, 'payout': pay, 'W_hit': row['baseline']['W_hit'],
                                 'P2_hit': row['baseline']['P2_hit'], 'tickets': len(tk), 'skipped': not tk}
                    continue
                try:
                    mec = build_mec_plan(f)
                except Exception as exc:  # MEC refusal is itself a result
                    row[name] = {'mec_refused': str(exc)[:160], 'investment': row['baseline']['investment'],
                                 'payout': row['baseline']['payout'], 'W_hit': row['baseline']['W_hit'],
                                 'P2_hit': row['baseline']['P2_hit']}
                    continue
                tk = _post_mec_cap(f, mec['tickets'])
                f['final_ticket'] = {**f['final_ticket'], 'tickets': tk,
                                     'total_investment': sum(int(t.get('stake', 100)) for t in tk)
                                     if f.get('_post_mec_cap') else mec['minimum_required_capital']}
                inv, pay = _settle(f, official)
                row[name] = {'investment': inv, 'payout': pay, 'W_hit': top3[0] in _live(f, 'W'),
                             'P2_hit': top3[1] in _live(f, 'P2'), 'tickets': len(tk)}
            rows.append(row)
    return rows


def summarize(rows):
    out = {}
    for name in ['baseline', *CANDIDATES]:
        changed = [r for r in rows if r.get(name)] if name != 'baseline' else rows
        tot = lambda key, rs, side: sum((r[side] if r.get(side) else r['baseline'])[key] for r in rs)
        if name == 'baseline':
            inv, pay = tot('investment', rows, 'baseline'), tot('payout', rows, 'baseline')
            wh = sum(r['baseline']['W_hit'] for r in rows); p2 = sum(r['baseline']['P2_hit'] for r in rows)
        else:
            inv = sum((r[name] or r['baseline'])['investment'] for r in rows)
            pay = sum((r[name] or r['baseline'])['payout'] for r in rows)
            wh = sum((r[name] or r['baseline'])['W_hit'] for r in rows)
            p2 = sum((r[name] or r['baseline'])['P2_hit'] for r in rows)
        pays = sorted(((r[name] or r['baseline']) if name != 'baseline' else r['baseline'])['payout'] for r in rows)
        out[name] = {'races': len(rows), 'changed_races': len(changed) if name != 'baseline' else 0,
                     'investment': inv, 'payout': pay, 'pfs': round(pay / inv * 100, 2) if inv else None,
                     'pfs_excl_max_payout': round((pay - pays[-1]) / inv * 100, 2) if inv and pays else None,
                     'W_hit': wh, 'P2_hit': p2,
                     'hit_races': sum(1 for r in rows if ((r[name] or r['baseline']) if name != 'baseline' else r['baseline'])['payout'] > 0)}
    miss = [r for r in rows if not r['baseline']['W_hit']]
    out['winner_outside_W'] = {'races': len(miss),
                               'market_rank_1_3': sum(1 for r in miss if (r.get('winner_market_rank') or 99) <= 3),
                               'market_unknown': sum(1 for r in miss if r.get('winner_market_rank') is None)}
    return out


# ---- Forward OOS: freeze candidate tickets before post, evaluate after RESULT ----
FWD = 'runtime/jra_role_candidate_forward'


def _sha(obj):
    import hashlib
    return hashlib.sha256(json.dumps(obj, ensure_ascii=False, sort_keys=True).encode()).hexdigest()


# Arms whose forward recording the Owner stopped. Races on or after from_race_date get no new
# freeze for the arm (recorded as null with the reason in terminated_arms); freezes already
# written stay untouched and still count in evaluate_forward. The arm functions stay so the
# known-result replay and old freezes keep working.
TERMINATED_ARMS = {
    name: {'from_race_date': '20261208', 'decision': 'profiles/KM_JRA_FIRST_ADOPTION_DECISION_20261207.json',
           'reason': 'Owner 上濵さん 2026-12-07 第1回採否判断 ① 記録の中止（110R：同頭数の対照にも負け、棄却条件に該当）'}
    for name in ('W_PLUS_MARKET_TOP3', 'P2_MARKET_TOP3', 'P3_MARKET_TOP5')}


def terminated(name, date8):
    t = TERMINATED_ARMS.get(name)
    return bool(t) and str(date8) >= t['from_race_date']


def freeze_forward(date8, root=ROOT, now=None):
    """Freeze every candidate's role set and tickets for FINALs whose post time is still ahead.

    Never freezes after the scheduled post (or for races already resulted); existing
    freezes are immutable. Arms in TERMINATED_ARMS are not frozen from their stop date."""
    import datetime as dt
    now = now or dt.datetime.now(dt.timezone.utc)
    made = []
    for p in sorted(glob.glob(str(root / f'runtime/final_artifacts/KM-JRA-*-{date8}-R*.json'))):
        rid = Path(p).stem
        out = root / FWD / rid / 'pre_result.json'
        if out.exists() or (root / 'runtime/results' / f'{rid}.json').exists():
            continue
        final = json.loads(Path(p).read_text())
        post = dt.datetime.fromisoformat(final['scheduled_post_at'])
        if now >= post:
            continue
        body = {'profile': 'KM-JRA-ROLE-CANDIDATE-FORWARD-v1', 'race_id': rid, 'final_sha256': final.get('sha256'),
                'scheduled_post_at': final['scheduled_post_at'], 'frozen_at': now.isoformat(),
                'code_sha256': _sha(Path(__file__).read_text()), 'production_effect': 'NONE', 'arms': {}}
        stopped = sorted(n for n in CANDIDATES if terminated(n, date8))
        if stopped:
            body['terminated_arms'] = {n: TERMINATED_ARMS[n] for n in stopped}
        for name, fn in CANDIDATES.items():
            if name in stopped:
                body['arms'][name] = None
                continue
            f = copy.deepcopy(final)
            if not (final.get('final_ticket') or {}).get('tickets') or not fn(f):
                body['arms'][name] = None
                continue
            if f.get('_skip_bet'):
                body['arms'][name] = {'W': _live(f, 'W'), 'P2': _live(f, 'P2'), 'P3': _live(f, 'P3'),
                                      'tickets': [], 'investment': 0, 'skipped': True}
                continue
            if f.get('_drop_bet_types') or f.get('_cap_tickets') or f.get('_replace_tickets') is not None:
                tk, inv0 = _filtered_tickets(f)
                body['arms'][name] = {'W': _live(f, 'W'), 'P2': _live(f, 'P2'), 'P3': _live(f, 'P3'),
                                      'tickets': tk, 'investment': inv0, 'skipped': not tk,
                                      'dropped_bet_types': f.get('_drop_bet_types'), 'cap_tickets': f.get('_cap_tickets')}
                continue
            try:
                mec = build_mec_plan(f)
            except Exception as exc:
                body['arms'][name] = {'mec_refused': str(exc)[:160]}
                continue
            tk = _post_mec_cap(f, mec['tickets'])
            body['arms'][name] = {'W': _live(f, 'W'), 'P2': _live(f, 'P2'), 'P3': _live(f, 'P3'),
                                  'tickets': tk,
                                  'investment': sum(int(t.get('stake', 100)) for t in tk)
                                  if f.get('_post_mec_cap') else mec['minimum_required_capital'],
                                  'post_mec_cap': f.get('_post_mec_cap')}
        body['noninterference'] = authority_noninterference(final)  # DRIVE32 (n204/n206), record only
        body['p3_termination'] = p3_termination(final)  # DRIVE36 (n201), record only
        if not (final.get('final_ticket') or {}).get('tickets'):
            body['nobet_virtual'] = {**nobet_virtual(final), 'gate': nobet_gate(final)}  # DRIVE33 (n178/n184), record only
            d35 = drive35_pair(final)  # DRIVE35 (n198), record only
            if d35:
                body['drive35_nobet'] = {'WP2_DUP_P3_SECONDS': d35[0], 'MARKET_TOP3_SAME_SHAPE_CONTROL': d35[1]}
        body['sha256'] = _sha(body)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(body, ensure_ascii=False, indent=1) + '\n')
        made.append(rid)
    return made


# ---- DRIVE32: Authority non-interference audit (n204 / n206), record only ----
_ARM_MARKS = ('_skip_bet', '_drop_bet_types', '_cap_tickets', '_replace_tickets', '_post_mec_cap')


def _arm_fingerprint(f):
    """What a candidate produced on its own copy: live role sets plus the ticket-control marks."""
    return _sha({'W': sorted(map(str, _live(f, 'W'))), 'P2': sorted(map(str, _live(f, 'P2'))),
                 'P3': sorted(map(str, _live(f, 'P3'))),
                 'marks': {k: f.get(k) for k in _ARM_MARKS if f.get(k) is not None}})


def _arm_pass(final, candidates):
    out = {}
    for name, fn in candidates.items():
        f = copy.deepcopy(final)
        try:
            fired = bool(fn(f))
        except Exception as exc:  # an arm error is recorded, never raised into production
            out[name] = 'ERROR:' + type(exc).__name__
            continue
        out[name] = _arm_fingerprint(f) if fired else None
    return out


def authority_noninterference(final, candidates=None):
    """OFF -> ON -> OFF hash of the signed FINAL plus a second ON pass for determinism (n204/n206)."""
    candidates = CANDIDATES if candidates is None else candidates
    off1 = _sha(final)
    leak = []
    first = {}
    for name, fn in candidates.items():
        before = _sha(final)
        first.update(_arm_pass(final, {name: fn}))
        if _sha(final) != before:
            leak.append(name)
    on = _sha(final)
    second = _arm_pass(final, candidates)
    off2 = _sha(final)
    nondet = sorted(n for n in candidates if first.get(n) != second.get(n))
    status = 'AUTHORITY_LEAKAGE' if (leak or on != off1 or off2 != off1) else (
        'NONDETERMINISTIC' if nondet else 'PASS')
    return {'profile': 'KM-JRA-AUTHORITY-NONINTERFERENCE-v1', 'status': status,
            'final_sha_off': off1, 'final_sha_on': on, 'final_sha_off2': off2,
            'leak_arms': leak, 'nondeterministic_arms': nondet,
            'arms_checked': len(candidates), 'arms_fired': sum(1 for v in first.values() if v and not str(v).startswith('ERROR')),
            'arm_errors': sorted(n for n, v in first.items() if str(v).startswith('ERROR'))}


def audit_dates(dates, root=ROOT):
    """Summarise the non-interference audit over stored FINALs (known or unknown result alike)."""
    rows = []
    for d in dates:
        for p in sorted(glob.glob(str(root / f'runtime/final_artifacts/KM-JRA-*-{d}-R*.json'))):
            final = json.loads(Path(p).read_text())
            r = authority_noninterference(final)
            rows.append({'race_id': Path(p).stem, **{k: r[k] for k in ('status', 'leak_arms', 'nondeterministic_arms', 'arms_fired')}})
    from collections import Counter
    return {'classification': 'AUDIT / NON_PRODUCTION', 'races': len(rows),
            'status': dict(Counter(r['status'] for r in rows)), 'rows': rows}


# ---- DRIVE33: No-Bet / PAPER counterfactual review (n178 / n184), record only ----
NOBET_CLASSES = ('EXECUTION_BLOCK', 'PREDICTION_CORRECT_BUDGET_INCOMPATIBLE', 'CAPITAL_ABSTENTION',
                 'OPPORTUNITY_LOSS', 'PREDICTION_WEAK', 'APPROPRIATE_LOSS_AVOIDANCE')


def nobet_gate(final):
    """Why the FINAL has no tickets, from the frozen bet_type_dispositions (CAPITAL / INFORMATION / OTHER)."""
    rs = ' '.join(str(d.get('reason') or '') for d in (final.get('final_ticket') or {}).get('bet_type_dispositions') or [])
    if 'capital exceeds' in rs or 'budget' in rs.lower():
        return 'CAPITAL'
    if 'PAPER' in rs or 'information gate' in rs:
        return 'INFORMATION'
    return 'OTHER'


def nobet_virtual(final):
    """The MEC tickets the frozen roles would have produced, without the budget / PAPER gate.

    Works on a deepcopy; returns {'tickets', 'investment'} or {'error'}."""
    f = copy.deepcopy(final)
    if not _live(f, 'W'):
        return {'error': 'NO_LIVE_W'}
    try:
        mec = build_mec_plan(f)
    except Exception as exc:
        return {'error': 'MEC_REFUSED:' + str(exc)[:120]}
    tk = list(mec.get('tickets') or [])
    if not tk:
        return {'error': 'MEC_EMPTY'}
    return {'tickets': tk, 'investment': sum(int(t.get('stake', 100)) for t in tk)}


def _virtual_settle(final, virt, official):
    f = copy.deepcopy(final)
    f['final_ticket'] = {**(f.get('final_ticket') or {}), 'tickets': virt['tickets'],
                         'total_investment': virt['investment'], 'no_bet': False}
    return _settle(f, official)


def classify_nobet(final, official, virt=None):
    """§30 No-Bet Review class of one no-bet FINAL (ADAPT, see module docstring)."""
    top3 = [str(x) for x in official['finish_order'][:3]]
    virt = nobet_virtual(final) if virt is None else virt
    gate = nobet_gate(final)
    roles_ok = (len(top3) == 3 and top3[0] in _live(final, 'W') and top3[1] in _live(final, 'P2')
                and top3[2] in _live(final, 'P3'))
    row = {'race_id': final.get('race_id'), 'gate': gate, 'top3': top3, 'roles_correct': roles_ok,
           'W_hit': bool(top3) and top3[0] in _live(final, 'W')}
    if 'error' in virt:
        return {**row, 'class': 'EXECUTION_BLOCK', 'error': virt['error'], 'investment': 0, 'payout': 0}
    inv, pay = _virtual_settle(final, virt, official)
    row.update({'investment': inv, 'payout': pay, 'tickets': len(virt['tickets']), 'virtual_profit': pay > inv})
    if gate == 'CAPITAL':
        row['class'] = 'PREDICTION_CORRECT_BUDGET_INCOMPATIBLE' if roles_ok else 'CAPITAL_ABSTENTION'
    elif pay > inv:
        row['class'] = 'OPPORTUNITY_LOSS'
    elif not row['W_hit']:
        row['class'] = 'PREDICTION_WEAK'
    else:
        row['class'] = 'APPROPRIATE_LOSS_AVOIDANCE'
    return row


def _agg_virtual(rows):
    inv = sum(r.get('investment', 0) for r in rows)
    pay = sum(r.get('payout', 0) for r in rows)
    return {'races': len(rows), 'investment': inv, 'payout': pay, 'pfs': round(pay / inv * 100, 2) if inv else None,
            'hit_races': sum(1 for r in rows if r.get('payout', 0) > 0),
            'W_hit': sum(1 for r in rows if r.get('W_hit'))}


def nobet_review(dates, root=ROOT):
    """KNOWN_RESULT review: no-bet FINALs vs the same count of purchased FINALs, both with rebuilt MEC tickets."""
    import hashlib
    from collections import Counter
    nob, paid = [], []
    for d in dates:
        for p in sorted(glob.glob(str(root / f'runtime/final_artifacts/KM-JRA-*-{d}-R*.json'))):
            rid = Path(p).stem
            rp = root / 'runtime/results' / f'{rid}.json'
            if not rp.exists():
                continue
            final = json.loads(Path(p).read_text())
            official = json.loads(rp.read_text())['official_result']
            if not official.get('finish_order'):
                continue  # e.g. 20260921 acceptance results carry no finish order
            if (final.get('final_ticket') or {}).get('tickets'):
                paid.append((hashlib.sha256(rid.encode()).hexdigest(), rid, final, official))
            else:
                nob.append(classify_nobet(final, official))
    ctl = []
    for _, rid, final, official in sorted(paid)[:len(nob)]:
        virt = nobet_virtual(final)
        top3 = [str(x) for x in official['finish_order'][:3]]
        row = {'race_id': rid, 'W_hit': bool(top3) and top3[0] in _live(final, 'W')}
        if 'error' in virt:
            ctl.append({**row, 'error': virt['error'], 'investment': 0, 'payout': 0})
            continue
        inv, pay = _virtual_settle(final, virt, official)
        ctl.append({**row, 'investment': inv, 'payout': pay, 'tickets': len(virt['tickets'])})
    return {'profile': 'KM-JRA-NOBET-COUNTERFACTUAL-REVIEW-v1',
            'classification': 'KNOWN_RESULT_REPLAY / NOT_FORWARD_OOS / NON_PRODUCTION',
            'classes': {c: n for c, n in Counter(r['class'] for r in nob).items()},
            'gates': dict(Counter(r['gate'] for r in nob)),
            'NOBET_COUNTERFACTUAL_REVIEW': _agg_virtual(nob),
            'NOBET_PURCHASED_SAME_COUNT_CONTROL': _agg_virtual(ctl),
            'rows': nob, 'control_rows': ctl}


# Independent audit of the three legacy research readers only. DRIVE41-43 use
# their own registered gates. No signing, inference, settlement or freeze writer changes.
class _RoleHold(ValueError):
    pass


def _role_unique(pairs):
    data = dict(pairs)
    if len(data) != len(pairs):
        raise _RoleHold('DUPLICATE_JSON_KEY')
    return data


def _role_packet(path):
    from math import isfinite

    def finite(s):
        n = float(s)
        if not isfinite(n):
            raise _RoleHold('NONFINITE')
        return n

    value = json.loads(path.read_bytes(), object_pairs_hook=_role_unique,
                       parse_float=finite, parse_constant=finite)
    if not isinstance(value, dict):
        raise _RoleHold('INVALID_OBJECT')
    return value


def _role_time(s):
    value = _d41_time(s) if isinstance(s, str) else None
    if value is None:
        raise _RoleHold('TIME_UNKNOWN')
    return value.astimezone(_d41dt.timezone.utc)


def _role_evidence(root, p, rid, pre, final, result):
    import jra_production_postresult as pp

    if (pre.get('profile') != 'KM-JRA-ROLE-CANDIDATE-FORWARD-v1' or pre.get('production_effect') != 'NONE'
            or pre.get('sha256') != _sha({k: v for k, v in pre.items() if k != 'sha256'})):
        raise _RoleHold('FREEZE_NOT_IDENTICAL')
    if final.get('race_id') != rid or not pre.get('final_sha256') or pre['final_sha256'] != final.get('sha256'):
        raise _RoleHold('FINAL_NOT_IDENTICAL')
    if not drive41_result_bound(result, final):
        raise _RoleHold('RESULT_NOT_BOUND')
    official = result['official_result']
    post = _role_time(final['scheduled_post_at'])
    freeze = _role_time(pre['frozen_at'])
    if (_role_time(pre['scheduled_post_at']) != post
            or post.astimezone(_D41_JST).strftime('%Y%m%d') != rid[-12:-4]):
        raise _RoleHold('POST_MISMATCH')
    saved = _d41_git_saved_at(p)
    if saved is None or saved.tzinfo is None or _role_packet(p) != pre:
        raise _RoleHold('SAVE_UNPROVEN')
    # Commit records only carry integer seconds. Use the registered floor on freeze,
    # and never accept a commit at the post.
    if not (freeze < post and freeze.replace(microsecond=0) <= saved < post <= _role_time(official['captured_at'])):
        raise _RoleHold('EVENT_ORDER')
    receipt = final['final_receipt']['receipt']
    if (receipt.get('race_id') != rid or _role_time(receipt['timestamp']) > freeze
            or pp._sha(receipt) != final.get('final_receipt_sha256')):
        raise _RoleHold('RECEIPT_NOT_BOUND')
    try:
        pp.verify_final(final)
        pp.verify_archived_final_signature(final, root=root, race_id=rid)
    except (pp.ProductionPostResultError, ImportError) as exc:
        raise _RoleHold('ARCHIVED_FINAL_UNVERIFIED') from exc
    finish = official.get('finish_order')
    if (not isinstance(finish, list) or len(finish) < 3
            or any(type(i) is not int or not 1 <= i <= 18 for i in finish)
            or len(set(finish)) != len(finish) or set(finish).intersection(official.get('refund_runner_ids') or [])
            or finish[:3] not in official.get('top3_orders', [official.get('top3')])):
        raise _RoleHold('FINISH_ORDER_UNRESOLVED')
    actual = settle_final(final, official)
    for field in ('total_investment', 'refund', 'effective_investment', 'total_payout'):
        if type(result['settlement'].get(field)) is not int or result['settlement'][field] != actual[field]:
            raise _RoleHold('SETTLEMENT_MISMATCH')
    return official


def _role_study(root, lane, build):
    """Hold an uncertain source without dropping other races or awarding Forward certification."""
    import jra_production_postresult as pp
    rows, excluded, skipped, ties = [], [], [], []
    for p in sorted((root / FWD).glob('*/pre_result.json')):
        rid = p.parent.name
        try:
            if not _re.fullmatch(r'KM-JRA-[A-Z0-9]+-[0-9]{8}-R[0-9]{2}', rid):
                raise _RoleHold('RACE_PATH_INVALID')
            pre = _role_packet(p)
            if pre.get('race_id') != rid:
                raise _RoleHold('RACE_ID_MISMATCH')
            rp = root / 'runtime/results' / (rid + '.json')
            if not rp.is_file():
                raise _RoleHold('AWAITING_RESULT')
            final = _role_packet(root / 'runtime/final_artifacts' / (rid + '.json'))
            official = _role_evidence(root, p, rid, pre, final, _role_packet(rp))
            arms = pre.get('arms')
            if not isinstance(arms, dict) or set(arms).intersection(('race_id', 'baseline', 'strata')):
                raise _RoleHold('INVALID_ARMS')
            paid = bool(final['final_ticket']['tickets'])
            if ((paid and ('nobet_virtual' in pre or 'drive35_nobet' in pre))
                    or (not paid and any(v is not None for v in arms.values()))):
                raise _RoleHold('TICKET_LAYER_MISMATCH')
            if ((lane == 'paid') != paid or (lane == 'd35' and 'drive35_nobet' not in pre)):
                skipped.append(rid)
                continue
            if not paid and rid[-12:-4] < '20261219':  # DRIVE33 / DRIVE35 registration
                raise _RoleHold('BEFORE_FIRST_ELIGIBLE_CARD')
            row = build(rid, pre, final, official)
            if len(official.get('top3_orders') or []) > 1:
                ties.append(rid)  # payout includes all winning orders. Role class is diagnostic only.
            rows.append(row)
        except _RoleHold as exc:
            excluded.append({'race_id': rid, 'reason': str(exc)})
        except (AttributeError, TypeError, ValueError, OverflowError, IndexError, KeyError, OSError,
                RecursionError, pp.ProductionPostResultError) as exc:
            excluded.append({'race_id': rid, 'reason': 'INPUT_OR_SETTLEMENT_' + type(exc).__name__})
    return rows, {'classification': 'PRESTART_RESEARCH_REPLAY / NOT_CERTIFIED',
                  'note': 'Evidence of preregistration, delivery and independent pre-cutoff readback is separate.',
                  'evidence': {'certified_forward': 0, 'not_applicable': skipped, 'tied_diagnostic': ties},
                  'excluded': excluded}


def evaluate_nobet_forward(root=ROOT):
    from collections import Counter
    def settle(rid, pre, final, official):
        return classify_nobet(final, official, pre['nobet_virtual'])
    rows, report = _role_study(root, 'review', settle)
    return {**report, 'classes': dict(Counter(r['class'] for r in rows)), 'summary': _agg_virtual(rows), 'rows': rows}


# ---- DRIVE35: W=P2 duplication on every FINAL (n198), record only ----
def _d35_settle(final, tickets, official):
    return _virtual_settle(final, {'tickets': tickets, 'investment': 100 * len(tickets)}, official)


def _d35_row(rid, final, official, cand, ctl):
    ci, cp = _d35_settle(final, cand, official)
    ki, kp = _d35_settle(final, ctl, official)
    return {'race_id': rid, 'layer': 'PURCHASED' if (final.get('final_ticket') or {}).get('tickets') else 'NO_BET',
            'WP2_DUP_P3_SECONDS': {'investment': ci, 'payout': cp},
            'MARKET_TOP3_SAME_SHAPE_CONTROL': {'investment': ki, 'payout': kp}, 'same_tickets': cand == ctl}


def _d35_agg(rows):
    out = {}
    for layer in ('ALL', 'PURCHASED', 'NO_BET'):
        rs = [r for r in rows if layer == 'ALL' or r['layer'] == layer]
        out[layer] = {}
        for arm in ('WP2_DUP_P3_SECONDS', 'MARKET_TOP3_SAME_SHAPE_CONTROL'):
            a = {k: v for k, v in _agg_virtual([r[arm] for r in rs]).items() if k != 'W_hit'}
            pays = sorted(r[arm]['payout'] for r in rs)
            a['pfs_excl_max_payout'] = round((a['payout'] - pays[-1]) / a['investment'] * 100, 2) if a['investment'] else None
            out[layer][arm] = a
        out[layer]['races'] = len(rs)
    return out


def drive35_review(dates, root=ROOT):
    """KNOWN_RESULT replay over every stored FINAL (purchased and no-bet) where the W=P2 duplication fires."""
    rows = []
    for d in dates:
        for p in sorted(glob.glob(str(root / f'runtime/final_artifacts/KM-JRA-*-{d}-R*.json'))):
            rid = Path(p).stem
            rp = root / 'runtime/results' / f'{rid}.json'
            if not rp.exists():
                continue
            final = json.loads(Path(p).read_text())
            official = json.loads(rp.read_text())['official_result']
            pair = drive35_pair(final) if official.get('finish_order') else None
            if not pair:
                continue
            try:
                rows.append(_d35_row(rid, final, official, *pair))
            except Exception as exc:  # e.g. OFFICIAL_PAYOUT_INVALID on a result without payouts
                rows.append({'race_id': rid, 'error': type(exc).__name__})
    ok = [r for r in rows if 'error' not in r]
    return {'profile': 'KM-JRA-DRIVE35-WP2-DUP-REVIEW-v1',
            'classification': 'KNOWN_RESULT_REPLAY / NOT_FORWARD_OOS / NON_PRODUCTION',
            'summary': _d35_agg(ok), 'errors': len(rows) - len(ok), 'rows': rows}


def evaluate_drive35_forward(root=ROOT):
    def settle(rid, pre, final, official):
        pair = pre['drive35_nobet']
        return _d35_row(rid, final, official, pair['WP2_DUP_P3_SECONDS'], pair['MARKET_TOP3_SAME_SHAPE_CONTROL'])
    rows, report = _role_study(root, 'd35', settle)
    return {**report, 'summary': _d35_agg(rows), 'rows': rows}


def evaluate_forward(root=ROOT):
    def settle(rid, pre, final, official):
        base_inv, base_pay = _settle(final, official)
        row = {'race_id': rid, 'baseline': {'investment': base_inv, 'payout': base_pay}}
        for name, arm in pre['arms'].items():
            if not arm or 'tickets' not in arm:
                row[name] = None
                continue
            if arm.get('skipped'):
                row[name] = {'investment': 0, 'payout': 0}
                continue
            f = copy.deepcopy(final)
            f['final_ticket'] = {**f['final_ticket'], 'tickets': arm['tickets'], 'total_investment': arm['investment']}
            inv, pay = _settle(f, official)
            row[name] = {'investment': inv, 'payout': pay}
        return row
    rows, report = _role_study(root, 'paid', settle)
    agg = {}
    for name in ['baseline', *CANDIDATES]:
        inv = sum((r.get(name) or r['baseline'])['investment'] for r in rows)
        pay = sum((r.get(name) or r['baseline'])['payout'] for r in rows)
        agg[name] = {'races': len(rows), 'investment': inv, 'payout': pay,
                     'pfs': round(pay / inv * 100, 2) if inv else None}
    from jra_oos_strata import conditions, keys, split, venue_rule
    for r in rows:
        r['strata'] = keys(r['race_id'], conditions(root, r['race_id']))
    by_arm = {}
    for name in CANDIDATES:
        live = [r for r in rows if r.get(name)]
        if live:  # effect = net profit change vs the frozen Production tickets (yen)
            sp = split(live, lambda r, n=name: (r[n]['payout'] - r[n]['investment'])
                       - (r['baseline']['payout'] - r['baseline']['investment']))
            by_arm[name] = {'strata': sp, 'venue_rule': venue_rule(sp)}
    return {**report,
            'summary': agg, 'by_arm': by_arm}


if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] in ('freeze', 'evaluate', 'noninterference', 'nobet', 'nobet-forward',
                                                              'drive35', 'drive35-forward', 'drive36', 'drive37', 'drive38', 'drive39', 'drive40', 'drive41', 'drive41-forward', 'drive42', 'drive42-forward', 'drive43', 'drive43-forward'):
    if sys.argv[1] in ('drive43', 'drive43-forward'):
        rep = (drive43_review([d.replace('-', '') for d in sys.argv[2:]]) if sys.argv[1] == 'drive43'
               else evaluate_drive43_forward())
        print(json.dumps({k: v for k, v in rep.items() if k != 'rows'}, ensure_ascii=False, indent=1))
    elif sys.argv[1] in ('drive42', 'drive42-forward'):
        rep = (drive42_review([d.replace('-', '') for d in sys.argv[2:]]) if sys.argv[1] == 'drive42'
               else evaluate_drive42_forward())
        print(json.dumps({k: v for k, v in rep.items() if k != 'rows'}, ensure_ascii=False, indent=1))
    elif sys.argv[1] in ('drive41', 'drive41-forward'):
        rep = (drive41_review([d.replace('-', '') for d in sys.argv[2:]]) if sys.argv[1] == 'drive41'
               else evaluate_drive41_forward())
        print(json.dumps({k: v for k, v in rep.items() if k != 'rows'}, ensure_ascii=False, indent=1))
    elif sys.argv[1] == 'drive40':
        rep = drive40_review([d.replace('-', '') for d in sys.argv[2:]])
        print(json.dumps({k: v for k, v in rep.items() if k != 'rows'}, ensure_ascii=False, indent=1))
    elif sys.argv[1] == 'drive39':
        rep = drive39_review([d.replace('-', '') for d in sys.argv[2:]])
        print(json.dumps({k: v for k, v in rep.items() if k != 'rows'}, ensure_ascii=False, indent=1))
    elif sys.argv[1] == 'drive38':
        rep = drive38_review([d.replace('-', '') for d in sys.argv[2:]])
        print(json.dumps({k: v for k, v in rep.items() if k != 'rows'}, ensure_ascii=False, indent=1))
    elif sys.argv[1] == 'drive37':
        rep = drive37_review([d.replace('-', '') for d in sys.argv[2:]])
        print(json.dumps({k: v for k, v in rep.items() if k != 'rows'}, ensure_ascii=False, indent=1))
    elif sys.argv[1] == 'drive36':
        rep = drive36_review([d.replace('-', '') for d in sys.argv[2:]])
        print(json.dumps({k: v for k, v in rep.items() if k != 'rows'}, ensure_ascii=False, indent=1))
    elif sys.argv[1] in ('drive35', 'drive35-forward'):
        rep = (drive35_review([d.replace('-', '') for d in sys.argv[2:]]) if sys.argv[1] == 'drive35'
               else evaluate_drive35_forward())
        print(json.dumps({k: v for k, v in rep.items() if k != 'rows'}, ensure_ascii=False, indent=1))
    elif sys.argv[1] in ('nobet', 'nobet-forward'):
        rep = (nobet_review([d.replace('-', '') for d in sys.argv[2:]]) if sys.argv[1] == 'nobet'
               else evaluate_nobet_forward())
        print(json.dumps({k: v for k, v in rep.items() if k not in ('rows', 'control_rows')}, ensure_ascii=False, indent=1))
    elif sys.argv[1] == 'noninterference':
        rep = audit_dates([d.replace('-', '') for d in sys.argv[2:]])
        print(json.dumps({k: rep[k] for k in ('classification', 'races', 'status')}, ensure_ascii=False))
    elif sys.argv[1] == 'freeze':
        print(json.dumps({'frozen': freeze_forward(sys.argv[2].replace('-', ''))}))
    else:
        print(json.dumps(evaluate_forward(), ensure_ascii=False, indent=1))
    sys.exit(0)

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--dates', nargs='+', required=True); ap.add_argument('--out')
    a = ap.parse_args()
    rows = run([d.replace('-', '') for d in a.dates])
    rep = {'profile': 'KM-JRA-ROLE-CANDIDATE-REPLAY-v1', 'classification': 'KNOWN_RESULT_REPLAY / NOT_FORWARD_OOS / NON_PRODUCTION',
           'summary': summarize(rows), 'races': rows}
    if a.out:
        Path(a.out).write_text(json.dumps(rep, ensure_ascii=False, indent=1) + '\n')
    print(json.dumps(rep['summary'], ensure_ascii=False, indent=1))
