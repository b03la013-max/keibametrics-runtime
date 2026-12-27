# 2026-12-27 KNZ_04 詳細反省（自動・実購入なし）

- 公式着順：7-8-1-6-5（上位3頭 [7, 8, 1]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 2／2着 3／3着 4；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 1160／損益 460／PFS 165.7%
- 参照：{"revision": "KNZ_04.r2", "ticket_sha256": "3d387472677ed6e39ab1c7538debe34b06282b56f535a5b80fc22e86e35fd634", "frozen_at": "2026-12-27T13:42:40.455752+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 5；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 10190／損益 4190／PFS 169.8%
- 参照：{"final_receipt_sha256": "d2f63326b77137dbf9ef9ec332165b66487cc7afe3a9d00f3a7abc1317806639", "result_receipt_sha256": "738f788743c2a1c3ce53852e761ead4dfdfff8e3d2365ea9f4d358c99eda7411", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "083fd2b333b961ee764e9d2a0f75745c92d1c749d1d23be000ed8c8c2cf5e131", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 9030, "pfs": 86.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-27T04:44:28.733576+00:00", "source_receipt_sha256": "0acbf0a45e64d303f8bce3dd06e6e703f8a5ddb468214d18b184261b33686b69", "signed_final_at": "2026-12-27T04:44:42.192891+00:00", "delivered_ticket_sha256": "7fb77116482d0bdc7faaaa3c5527b4aebb1a3ddc7d947f81d5fef576e428cd2b", "settled_ticket_sha256": "d2f63326b77137dbf9ef9ec332165b66487cc7afe3a9d00f3a7abc1317806639", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 4, "SRI-L": 3, "T3I-L": 2, "HPI-L": 5}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [7, 8, 1], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CONFIRMED", "ORD |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 169.8, "profit_loss": 4190, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `0c94123a5eedb626`／Learning State `60fcb85a369f`</sub>
