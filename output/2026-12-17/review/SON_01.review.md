# 2026-12-17 SON_01 詳細反省（自動・実購入なし）

- 公式着順：2-3-9-12-11（上位3頭 [2, 3, 9]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 3／3着 8；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 1600／返還 0／払戻 4400／損益 2800／PFS 275.0%
- 参照：{"revision": "SON_01.r2", "ticket_sha256": "db7d27817d304249cb010cf333db687f2d56c39bd7aea0d655e2e5704c06a0dc", "frozen_at": "2026-12-17T09:55:26.544808+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 5；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 1060／損益 -1940／PFS 35.3%
- 参照：{"final_receipt_sha256": "16c1a92e2347a245a74b98c54d761b53ec2fd61f5afda47ba32c2524808c3071", "result_receipt_sha256": "f6c57c2d7d9ab226b9808a670e31c3d03b59cdd7b537f2176303d9700715863f", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "fa428e4cad5329c26a88c107b02f36f20e128f88e03ea2b20f398e497e2571de", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 3430, "pfs": 22.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-17T00:58:53.609784+00:00", "source_receipt_sha256": "8a5ed89c25a40fb57ca11a8559991d513df6abe5eac88216a44efc74c665fbd7", "signed_final_at": "2026-12-17T00:59:46.534003+00:00", "delivered_ticket_sha256": "75424d702ee3c891f18295201acc28498a130b2fe6f1eec6c5f860ec7b91eae8", "settled_ticket_sha256": "16c1a92e2347a245a74b98c54d761b53ec2fd61f5afda47ba32c2524808c3071"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 3, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [2, 3, 9], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 35.3, "profit_loss": -1940, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 35.3, "tickets": 30, "payout": 1060} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `d6f293e198d4b1c6`／Learning State `31e4621ab806`</sub>
