# 2026-12-29 MIZ_08 詳細反省（自動・実購入なし）

- 公式着順：1-3-8-10-2（上位3頭 [1, 3, 8]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 3／3着 6；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "MIZ_08.r2", "ticket_sha256": "4e4efcb952fed3b90cd1c5e772c8a19522c1a281f9339a8791d4961f9fa47ad9", "frozen_at": "2026-12-29T14:09:06.425805+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 1／3着 5；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 18490／損益 12490／PFS 308.2%
- 参照：{"final_receipt_sha256": "87c781669eeee9d3001dab415cbb3bb9eb09392fd00d5e72810b0b5e72b898ba", "result_receipt_sha256": "a9190aa02a4fa9195cfb3c0bcb2bca7e42320b5e12facaaafd8625f82b0355eb", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "d28962e96dced678223bd7b04b3b24f2953890ff3fba4c8a0c70bbd07d45ac36", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 18490, "pfs": 154.1}, "effective_revision": "REVISION_1", "source_at": "2026-12-29T05:28:28.727323+00:00", "source_receipt_sha256": "a363f489722aa95ec90210eca12597664f295178dbd318da0fda305d2638476c", "signed_final_at": "2026-12-29T05:28:41.772400+00:00", "delivered_ticket_sha256": "10131e06c7774f8ef657373885c2488f8898e2c5f020fc5c5d223824f609aaab", "settled_ticket_sha256": "87c781669eeee9d3001dab415cbb3bb9eb09392fd00d5e72810b0b5e72b898ba", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [5]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 6, "TPI-L": 6, "SRI-L": 5, "T3I-L": 8, "HPI-L": 4}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 1, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [1, 3, 8], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONF |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 308.2, "profit_loss": 12490, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `f2e7be594238f840`／Learning State `c22ec68a0c2a`</sub>
