# 2026-12-05 KOC_04 詳細反省（自動・実購入なし）

- 公式着順：6-10-9-11-8（上位3頭 [6, 10, 9]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 2／2着 4／3着 1；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 1600／返還 0／払戻 680／損益 -920／PFS 42.5%
- 参照：{"revision": "KOC_04.r2", "ticket_sha256": "6cc8e5dc7123b079aff9bd0f2353c025428625cb67951c9f37812648ff3b5b08", "frozen_at": "2026-12-05T15:55:07.403053+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 3／3着 1；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 24970／損益 18970／PFS 416.2%
- 参照：{"final_receipt_sha256": "c5b9d58f1329d2040f27de0e58e41b7187ac39fdac086f00a5414401b57489bf", "result_receipt_sha256": "2023deff237e9293c610f4f6e6de263da2a5eea694978f31863fb83c687c5975", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "4b8f9503d8f361fec67a37688478bb38121d01ac936ee10e90da3e0f08e8345c", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 24970, "pfs": 173.4}, "effective_revision": "REVISION_1", "source_at": "2026-12-05T06:59:34.699680+00:00", "source_receipt_sha256": "0a64ce9f9df9c2714d90e0276819eda33e250b4b438975299a4d74afddfa1788", "signed_final_at": "2026-12-05T06:59:46.665721+00:00", "delivered_ticket_sha256": "d86f9bddc54d0d12692074d7523a10c76d4124aace457009dfb75a6a911a849e", "settled_ticket_sha256": "c5b9d58f1329d2040f27de0e58e41b7187ac39fdac086f00a5414401b57489bf"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 1, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（トシッキーセカンド）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 3, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [6, 10, 9], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED", |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | OK | {"pfs": 416.2, "profit_loss": 18970, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `ec3ac2813973ac91`／Learning State `22f4da968a4a`</sub>
