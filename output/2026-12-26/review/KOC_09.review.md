# 2026-12-26 KOC_09 詳細反省（自動・実購入なし）

- 公式着順：3-7-2-1-8（上位3頭 [3, 7, 2]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 6／2着 5／3着 1；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KOC_09.r2", "ticket_sha256": "62db1223231e7d91d4101e4dd69a0679b8dcd07798b9a174d79d5328af1c5bce", "frozen_at": "2026-12-26T18:37:25.788243+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 6／3着 2；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 15050／損益 9050／PFS 250.8%
- 参照：{"final_receipt_sha256": "82bdc96c6edbb087cbab5ef6a188270623c9825218e17dcf160f099c9e02cc20", "result_receipt_sha256": "df012718584a6818a94368d0d96dc113c61138c1d1cc98de7ac602d7ccb68795", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "a05046081d36ed28e5d66b6d9eff78ce3fe9d2a81e7304e7b8f8e379c3ce4a24", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 67690, "pfs": 512.8}, "effective_revision": "REVISION_1", "source_at": "2026-12-26T09:43:34.918693+00:00", "source_receipt_sha256": "0b2ba0dee0f905f2d9d19e0246b60c2f6c285c4840b2b80d130cd978c846cfbe", "signed_final_at": "2026-12-26T09:43:46.297951+00:00", "delivered_ticket_sha256": "6f49f5104bf6f9a6552ef57d4cb3dffaa56c0c7b787b6abff76f12b9405b9766", "settled_ticket_sha256": "82bdc96c6edbb087cbab5ef6a188270623c9825218e17dcf160f099c9e02cc20", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 3, "SRI-L": 3, "T3I-L": 1, "HPI-L": 5}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 6, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [3, 7, 2], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE_CONFIRMED"], |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | OK | {"pfs": 250.8, "profit_loss": 9050, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `7b136fc53f7cf92b`／Learning State `cb383d607d91`</sub>
