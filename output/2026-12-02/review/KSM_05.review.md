# 2026-12-02 KSM_05 詳細反省（自動・実購入なし）

- 公式着順：9-3-5-6-2（上位3頭 [9, 3, 5]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 4／2着 7／3着 1；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 900／返還 0／払戻 0／損益 -900／PFS 0.0%
- 参照：{"revision": "KSM_05.r2", "ticket_sha256": "ee8d7a9e98382892736387bb62554feb6346847f96096bf97fbaf8dccd1e710b", "frozen_at": "2026-12-02T11:45:10.664572+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 6／3着 7；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 640／損益 -5360／PFS 10.7%
- 参照：{"final_receipt_sha256": "c4b6706c9648cfccd406d801edbaa55a2565b7763452cfd6ac9646aa149ba68c", "result_receipt_sha256": "5e5c97c432c83fd8b331b5981fc8a28fc4b2e1b3a19df7906bd3dd9fb907b202", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "a8c0ffa414f7081685ad85104fbc210179649781b9b03c16485e8c8cb0638db5", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 3620, "pfs": 30.2}, "effective_revision": "REVISION_2", "source_at": "2026-12-02T03:20:06.945413+00:00", "source_receipt_sha256": "75c1bab54f4daaedc4d4a7e9e97c0afe4b5ff23283edd66bd710a1c3ca4fcc2a", "signed_final_at": "2026-12-02T03:20:18.024329+00:00", "delivered_ticket_sha256": "494a99b21069e250d37fca113604922e5cd18e82f38520742de0157d20a77ce4", "settled_ticket_sha256": "c4b6706c9648cfccd406d801edbaa55a2565b7763452cfd6ac9646aa149ba68c"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 3, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 6, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [9, 3, 5], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 10.7, "profit_loss": -5360, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 10.7, "tickets": 60, "payout": 640} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `568ecfe07aaa9f0e`／Learning State `c70ab31c1c39`</sub>
