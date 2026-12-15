# 2026-12-15 KSM_08 詳細反省（自動・実購入なし）

- 公式着順：6-7-3-2-5（上位3頭 [6, 7, 3]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 6／3着 4；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 False；Pair条件付き3着 None
- 投資 800／返還 0／払戻 160／損益 -640／PFS 20.0%
- 参照：{"revision": "KSM_08.r2", "ticket_sha256": "8869a7f2615fa0603d07bc320505e7d484f7605015014639c2ac4e5058223f00", "frozen_at": "2026-12-15T14:30:33.351866+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 3／3着 1；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 12070／損益 9070／PFS 402.3%
- 参照：{"final_receipt_sha256": "ec05e27054c5873c21dd0767e8e5d0e60e0d347aa9638f429204581ac4084d11", "result_receipt_sha256": "34ebd5f3a95965f998143a45ca6f9d2583f0decb8e5be5441cfe46ad528ba3d4", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "f89e7747beedf40c038001908932f7de7a4c9671f15c330e4eb65942492e26f6", "signed_final_ticket_count": 90, "signed_final_total_investment": 9000, "signed_final_settlement": {"invest": 9000, "refund": 0, "effective_invest": 9000, "payout": 12070, "pfs": 134.1}, "effective_revision": "REVISION_1", "source_at": "2026-12-15T05:33:47.874491+00:00", "source_receipt_sha256": "c4a8665c2fdbc5e1e5a8ddf9b73ee7493f72fc377be3027fe7f547c7086d0dd5", "signed_final_at": "2026-12-15T05:34:01.116495+00:00", "delivered_ticket_sha256": "8ce92a27e9b7e9a7143a6293e93e21cfc3c73ff92d1fb1abbb49d8323de0df89", "settled_ticket_sha256": "ec05e27054c5873c21dd0767e8e5d0e60e0d347aa9638f429204581ac4084d11"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 3, "SRI-L": 4, "T3I-L": 6, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 3, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [6, 7, 3], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 402.3, "profit_loss": 9070, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `d3b1fc77333cd6f7`／Learning State `dc25ef9337ad`</sub>
