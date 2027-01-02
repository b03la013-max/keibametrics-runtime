# 2027-01-02 SON_04 詳細反省（自動・実購入なし）

- 公式着順：11-9-3-8-10（上位3頭 [11, 9, 3]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 3／2着 1／3着 8；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 900／返還 0／払戻 0／損益 -900／PFS 0.0%
- 参照：{"revision": "SON_04.r2", "ticket_sha256": "e65019e6482f9165a7fcd7aa85a6469410f37ab1273f1c1ed0cb74376a2d10c6", "frozen_at": "2027-01-02T11:41:43.072693+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 10；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 1010／損益 -4990／PFS 16.8%
- 参照：{"final_receipt_sha256": "8a42345786a89dad125a41d1719912e11656e8a5882a49cd8032111811b85928", "result_receipt_sha256": "20a37bd7016bb8863e963cde982179d5f7e982aef5c866d36fc6a17a9adaf645", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "9e6832c5522265bbb4ffa5d2b4fe6fb10891f93f95ff0a78029e213b37abae71", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 1730, "pfs": 11.1}, "effective_revision": "REVISION_1", "source_at": "2027-01-02T02:55:46.401257+00:00", "source_receipt_sha256": "1eeda361dfba535dcaa2d51aba28796de81a44ada51ed3b694b3ddad54344cb2", "signed_final_at": "2027-01-02T02:56:25.736014+00:00", "delivered_ticket_sha256": "a37a6c0aeb94240474e9a0a2652e9afc0d03f121375bae481b5823d710b63dea", "settled_ticket_sha256": "8a42345786a89dad125a41d1719912e11656e8a5882a49cd8032111811b85928", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 2, "SRI-L": 5, "T3I-L": 5, "HPI-L": 3}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補5頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 10, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [11, 9, 3], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 16.8, "profit_loss": -4990, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 16.8, "tickets": 60, "payout": 1010} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `6c8835580e34f6ca`／Learning State `231fbd79218d`</sub>
