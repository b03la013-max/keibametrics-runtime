# 2026-12-13 SAG_01 詳細反省（自動・実購入なし）

- 公式着順：7-11-5-8-4（上位3頭 [7, 11, 5]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**PREDICTION_ROLE_P2**
- 正しく判断できた項目：winner_in_W, third_in_P3, winner_is_ticket_head

## PAPER

- 1着の事前順位 4／2着 6／3着 2；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "SAG_01.r2", "ticket_sha256": "d0b5779c9973805d3f5859a00f8605ead9dbc36f021fd4e4e2fbb78b4b4eefc6", "frozen_at": "2026-12-13T14:34:37.497341+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 8／3着 7；W True・P2 False・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 False；Pair条件付き3着 None
- 投資 3000／返還 0／払戻 0／損益 -3000／PFS 0.0%
- 参照：{"final_receipt_sha256": "0fc557e9d09feb48b4c36d094cad33dec0129d821a0b4a0fb26789d459dae458", "result_receipt_sha256": "51c0ca94a3159548999c9770d18442651b9ded77791b2b20f51e1be398f10a08", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "7840abec1c5b32dc27814198c56423f2cf61830078153a328ce8bbdffd4a9aef", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-13T05:36:43.248568+00:00", "source_receipt_sha256": "eba1193fc9deb8547f24a338f0701b3bcc690f84735394b1d9462a4b70755bf7", "signed_final_at": "2026-12-13T05:36:58.554844+00:00", "delivered_ticket_sha256": "48ff19aca54df045531486e9ee9faeffd27a3633a96eea8017ac7ab14a35d0fc", "settled_ticket_sha256": "0fc557e9d09feb48b4c36d094cad33dec0129d821a0b4a0fb26789d459dae458"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 3, "SRI-L": 3, "T3I-L": 3, "HPI-L": 7}, "ruled_neutral_share": 0.072} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 2, "second_pre_rank": 8, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": false, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [7, 11, 5], "rescues": ["P2_ROLE_RESCUE"], "supports": ["P3_ROLE_CONFIRME |
| TICKET | ISSUE | {"head_local_p2": false, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": f |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -3000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_P2_MISS | P1 | {"second_pre_rank": 8} | >=30 forward races: widening P2 by the next-ranked runner adds < its ticket cost | counterfactual P2+1 on frozen forward races (no reselection) | P2 capture, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `4701d1e253aa69fd`／Learning State `45ebf167562b`</sub>
