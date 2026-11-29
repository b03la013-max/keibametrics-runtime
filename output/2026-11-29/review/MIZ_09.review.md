# 2026-11-29 MIZ_09 詳細反省（自動・実購入なし）

- 公式着順：11-3-1-9-6（上位3頭 [11, 3, 1]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 7／2着 6／3着 2；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "MIZ_09.r2", "ticket_sha256": "bbd3e0156ef2c2e74f7d77ab8e09c01c0e694d3377d52a3da5d4afcc92f74e7a", "frozen_at": "2026-11-29T15:40:15.438346+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 6／3着 4；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 5490／損益 -510／PFS 91.5%
- 参照：{"final_receipt_sha256": "6e572483246bba3a70764f10710b725603294eed4540b703f1e5f81fb3eba660", "result_receipt_sha256": "364417c33a7a46debfc2d1fda375bea2853f49f0d0c479a9b66dc7370acbe09c", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "cafe9f5ad15e336f7c27f686e054d6ff8acccbfdd53045eac86a43c12e966bb6", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 23740, "pfs": 164.9}, "effective_revision": "REVISION_2", "source_at": "2026-11-29T07:16:52.963758+00:00", "source_receipt_sha256": "14e38bcc02cb83d1755cab373187c6aa7be37b98fe81253c8d8deca8b8343cb5", "signed_final_at": "2026-11-29T07:17:06.613316+00:00", "delivered_ticket_sha256": "bb4d6b3539cec1f607d305eb640b5cf20902ea24a6c498398036f85cc425a38f", "settled_ticket_sha256": "6e572483246bba3a70764f10710b725603294eed4540b703f1e5f81fb3eba660"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 6, "TPI-L": 6, "SRI-L": 6, "T3I-L": 6, "HPI-L": 9}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 6, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [11, 3, 1], "rescues": [], "supports": ["P3_ROLE_CONFIRMED"], "misses": [ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 91.5, "profit_loss": -510, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 91.5, "tickets": 60, "payout": 5490} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `f88ab9ca927691d3`／Learning State `1a3086283913`</sub>
