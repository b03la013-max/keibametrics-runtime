# 2026-12-01 MIZ_05 詳細反省（自動・実購入なし）

- 公式着順：5-9-1-6-3（上位3頭 [5, 9, 1]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 8／2着 2／3着 1；W False・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 250／損益 -450／PFS 35.7%
- 参照：{"revision": "MIZ_05.r2", "ticket_sha256": "df6ac4ac69c9073003cc376fcc8e03af1ef36ddfe27376a92287065401f0fa7e", "frozen_at": "2026-12-01T13:20:15.334761+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 8／2着 2／3着 1；W False・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 33280／損益 27280／PFS 554.7%
- 参照：{"final_receipt_sha256": "84b6c3af4cfbba33c1772af0fee5210861b58a9c04cfcf2d5c553f49672fb2bf", "result_receipt_sha256": "c3793b75ad75a1940414e86777b7163dc7a9e7a2c619086d05a872d1bc2470a0", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "5d43cf3f77e4e2372a08b2224b67a717d870ad40640d8567b033230f1914d8e3", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_2", "source_at": "2026-12-01T04:57:20.320160+00:00", "source_receipt_sha256": "f68ada379eba8f98c46537ebe18c5c478b4aacf313f93bd35eb8f5195122c366", "signed_final_at": "2026-12-01T04:57:32.425151+00:00", "delivered_ticket_sha256": "bd76a5451bd13696b6584ff54a5f7bad97e031e40b5338bd3a8de5c1a829593e", "settled_ticket_sha256": "84b6c3af4cfbba33c1772af0fee5210861b58a9c04cfcf2d5c553f49672fb2bf"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 9, "TPI-L": 7, "SRI-L": 10, "T3I-L": 7, "HPI-L": 10}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（セブンスキメラ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 8, "second_pre_rank": 2, "third_pre_rank": 1, "winner_in_W": false, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [5, 9, 1], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONF |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | OK | {"pfs": 554.7, "profit_loss": 27280, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 8, "alternative_signals_that_had_winner_top": []} | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `bfd5826ea1c395b3`／Learning State `8dd87091cf00`</sub>
