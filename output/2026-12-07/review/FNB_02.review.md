# 2026-12-07 FNB_02 詳細反省（自動・実購入なし）

- 公式着順：2-3-6-9-7（上位3頭 [2, 3, 6]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 4／3着 5；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 False；Pair条件付き3着 None
- 投資 800／返還 0／払戻 190／損益 -610／PFS 23.8%
- 参照：{"revision": "FNB_02.r2", "ticket_sha256": "8a1061353f10c21d9e0e899c079d586750269ff65dac4f34846ed4f06c7a30b5", "frozen_at": "2026-12-07T14:31:45.175576+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 5／3着 4；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 14200／損益 8200／PFS 236.7%
- 参照：{"final_receipt_sha256": "6eb329628531e08b17f5a4e489bf1e296cd4d4f97cf1a2f9be96a18f31c4fe28", "result_receipt_sha256": "43f6da98f66395d3c9e5bfe859be3a7e87bace51103c26be7164ecde2628f3ee", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "53ed4f7079979a5aec6f7cc9d7789964bb0553ea38aa530b90bd6e8486a12302", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 14200, "pfs": 91.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-07T05:34:47.286939+00:00", "source_receipt_sha256": "f8703b002d93e15de7596b5892fe5118445bbddb2b256d667ccfcb294648b54e", "signed_final_at": "2026-12-07T05:35:00.215842+00:00", "delivered_ticket_sha256": "e110d030039496179320f9920c2681131bcdb68c92dbff642e27279b9992473c", "settled_ticket_sha256": "6eb329628531e08b17f5a4e489bf1e296cd4d4f97cf1a2f9be96a18f31c4fe28"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 2, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（コーリングヘニー）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 5, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [2, 3, 6], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | OK | {"pfs": 236.7, "profit_loss": 8200, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `db3969c1f3124893`／Learning State `8359712e7ec2`</sub>
