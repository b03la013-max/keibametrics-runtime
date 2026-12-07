# 2026-12-07 NGY_08 詳細反省（自動・実購入なし）

- 公式着順：12-8-4-1-5（上位3頭 [12, 8, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 6／3着 5；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "NGY_08.r2", "ticket_sha256": "836728d76aee5d1ef7275d3e295f65da050151c221bb6117894627829db59fdc", "frozen_at": "2026-12-07T17:25:07.584262+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 6／3着 2；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 360／損益 -5640／PFS 6.0%
- 参照：{"final_receipt_sha256": "c80c7e316e4b58936e5474103c7962c735268f7fbeebdadb2844621bc7f4e9b9", "result_receipt_sha256": "d27cffdb1f12b92d9480b653b6b72fd3173978731504bed618ef838083de1926", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "ed30207ca69c0ed395f7bf94ea975a28c8ef6a95a518c6f9c6644784aa2e8c50", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 1400, "pfs": 9.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-07T08:27:38.800612+00:00", "source_receipt_sha256": "691ee851a24277039887c5a9e1cd811e0a43ebc73eb704f321a4be2ac6204042", "signed_final_at": "2026-12-07T08:27:52.401198+00:00", "delivered_ticket_sha256": "b179eeed9c9f7de7c1b3ac1e868ac59b219ef79ce2d4330c40a0db604b493abc", "settled_ticket_sha256": "c80c7e316e4b58936e5474103c7962c735268f7fbeebdadb2844621bc7f4e9b9"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 4, "SRI-L": 5, "T3I-L": 2, "HPI-L": 9}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 6, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [12, 8, 4], "rescues": [], "supports": ["P3_ROLE_CONFIRMED"], "misses": [ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 6.0, "profit_loss": -5640, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 6.0, "tickets": 60, "payout": 360} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `39ac3ed4a5f80ab6`／Learning State `ddca5fd9f368`</sub>
