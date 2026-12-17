# 2026-12-17 SON_06 詳細反省（自動・実購入なし）

- 公式着順：3-1-4-9-10（上位3頭 [3, 1, 4]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 5／3着 12；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "SON_06.r2", "ticket_sha256": "7b0d2d6eebb43ee98d0d4efe9ffbbd542a938a0fc690c5eb40600b5dda53e929", "frozen_at": "2026-12-17T12:27:33.564118+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 8；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 970／損益 -2030／PFS 32.3%
- 参照：{"final_receipt_sha256": "65ec6f6b261c51bd085d86ab279941dfcc2f417f640814fc087d37e521c03edd", "result_receipt_sha256": "a46a70d619585aa6890c97b653fb7209d9829ff61c56eed786e0f490368653cc", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "bca85c72991ae294e1b6ed2d3eb6c51485a896e651acac16c46835668fe3f1eb", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 14730, "pfs": 94.4}, "effective_revision": "REVISION_2", "source_at": "2026-12-17T04:03:20.168675+00:00", "source_receipt_sha256": "8ab851526f6315adf45c4245fc2af6fe28de2d09fd8332914da87a84bf6e1998", "signed_final_at": "2026-12-17T04:03:35.444066+00:00", "delivered_ticket_sha256": "22da7aa69590b311de7123cfe0e5db6685c2eae2452f8f1ee6dbce07416ecdc0", "settled_ticket_sha256": "65ec6f6b261c51bd085d86ab279941dfcc2f417f640814fc087d37e521c03edd"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 1, "SRI-L": 1, "T3I-L": 5, "HPI-L": 1}, "ruled_neutral_share": 0.003} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補5頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 8, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [3, 1, 4], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 32.3, "profit_loss": -2030, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 32.3, "tickets": 30, "payout": 970} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `503403eeec024d76`／Learning State `1665dce3d90a`</sub>
