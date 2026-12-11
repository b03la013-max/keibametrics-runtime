# 2026-12-11 NGY_01 詳細反省（自動・実購入なし）

- 公式着順：3-2-7-9-4（上位3頭 [3, 2, 7]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 3／2着 1／3着 7；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 530／損益 -170／PFS 75.7%
- 参照：{"revision": "NGY_01.r2", "ticket_sha256": "691e9d48a89429176234db9b6c4708133c7ad02c56fa9a3f40fc9108b3cc340e", "frozen_at": "2026-12-11T11:40:01.555734+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 24390／損益 21390／PFS 813.0%
- 参照：{"final_receipt_sha256": "5eece25664766cc7171131cceaeb81b0b07e59c153391664689b231b083a2533", "result_receipt_sha256": "da6b0d5eda09514c179f6cf66137c4d62d2dac8c406fffa9b2a92a56a42ee126", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "750e3a3ebf8d49e8403d3117a9557df36116bff8d855d4fa688c4800c90df24b", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 24390, "pfs": 184.8}, "effective_revision": "REVISION_1", "source_at": "2026-12-11T02:43:16.837653+00:00", "source_receipt_sha256": "8694f66cbd1fbd6b08a4346b9a6e39376368c46d169b51404caac3ca243f26fa", "signed_final_at": "2026-12-11T02:43:28.713446+00:00", "delivered_ticket_sha256": "2f04341ae3706f0d852d86f87455750ca4472accc9e118da6291cc36231fd7dd", "settled_ticket_sha256": "5eece25664766cc7171131cceaeb81b0b07e59c153391664689b231b083a2533"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 2, "SRI-L": 1, "T3I-L": 1, "HPI-L": 6}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [3, 2, 7], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONF |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 813.0, "profit_loss": 21390, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `28dbc7474b472233`／Learning State `0a2589a3455b`</sub>
