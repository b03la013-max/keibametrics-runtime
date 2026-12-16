# 2026-12-16 KSM_05 詳細反省（自動・実購入なし）

- 公式着順：2-8-4-5-7（上位3頭 [2, 8, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 3／3着 4；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 800／返還 0／払戻 1310／損益 510／PFS 163.8%
- 参照：{"revision": "KSM_05.r2", "ticket_sha256": "462ac948140a6b5dd47c23d9f36d812bc9a052a3f4dbdf334ea20ca339977cd0", "frozen_at": "2026-12-16T12:18:23.158994+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 4／3着 1；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 1930／損益 -1070／PFS 64.3%
- 参照：{"final_receipt_sha256": "c1249e76c09030dc4b765390616a781da66b0696a6f1b4d0d549cd9187227e39", "result_receipt_sha256": "9c7809e77050ad4f72e19d745b60f79bd515c7831139ff45f1385ba8b71d5cff", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "2e94f7a9d7d055edc746f04effcb26f105f7b7c78172976a9611b49e80cb1087", "signed_final_ticket_count": 90, "signed_final_total_investment": 9000, "signed_final_settlement": {"invest": 9000, "refund": 0, "effective_invest": 9000, "payout": 1930, "pfs": 21.4}, "effective_revision": "REVISION_1", "source_at": "2026-12-16T03:20:35.742657+00:00", "source_receipt_sha256": "873fe0d595be7c2f8691a6ea646820708c5e53c63e09a4f7387441022fcbce66", "signed_final_at": "2026-12-16T03:20:45.002125+00:00", "delivered_ticket_sha256": "7f369d98f7dc5af090a136ea0513a3e5afeba0c25b5543324500b41c063db28c", "settled_ticket_sha256": "c1249e76c09030dc4b765390616a781da66b0696a6f1b4d0d549cd9187227e39"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [6]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 4, "SRI-L": 4, "T3I-L": 5, "HPI-L": 4}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 4, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [2, 8, 4], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 64.3, "profit_loss": -1070, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 64.3, "tickets": 30, "payout": 1930} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `1bff704e4498eafb`／Learning State `ec22ef45d21a`</sub>
