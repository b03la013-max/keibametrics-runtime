# 2026-12-02 SON_09 詳細反省（自動・実購入なし）

- 公式着順：1-4-3-9-7（上位3頭 [1, 4, 3]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 2／2着 5／3着 4；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "SON_09.r2", "ticket_sha256": "d08a24c894ba920ca33d32df4a38e3073cca705d8fb3a50e650c8799703634be", "frozen_at": "2026-12-02T14:00:01.876633+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 5／3着 10；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 11750／損益 5750／PFS 195.8%
- 参照：{"final_receipt_sha256": "077486a14e0912810fefe420eaf6645d01f0a344a59c823266c73109cdc8b540", "result_receipt_sha256": "409c3c4d68b0a2109150301709cd86ce8fddaa3c7b8d05b5ac4dac8eabfea507", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "c16b88148ba60b864d2748f15a5e50cb7cdac952fa0ecdcf58da69f8f199f70b", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 40300, "pfs": 305.3}, "effective_revision": "REVISION_1", "source_at": "2026-12-02T05:04:31.600838+00:00", "source_receipt_sha256": "af1188dbeab2b6e781f142d46f55d634a1880809c1f056c6679cbeec3aafab12", "signed_final_at": "2026-12-02T05:04:43.290276+00:00", "delivered_ticket_sha256": "0ec1d94dc8410512add6bb60bb8c71799099b4f057c06410dba45efb0e244701", "settled_ticket_sha256": "077486a14e0912810fefe420eaf6645d01f0a344a59c823266c73109cdc8b540"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 1, "SRI-L": 2, "T3I-L": 3, "HPI-L": 2}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 5, "third_pre_rank": 10, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [1, 4, 3], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | OK | {"pfs": 195.8, "profit_loss": 5750, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `f487db13d55f60f6`／Learning State `299b5bd1bfa8`</sub>
