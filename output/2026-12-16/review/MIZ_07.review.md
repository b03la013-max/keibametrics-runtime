# 2026-12-16 MIZ_07 詳細反省（自動・実購入なし）

- 公式着順：10-3-4-7-9（上位3頭 [10, 3, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 4／2着 2／3着 7；W False・P2 True・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "MIZ_07.r2", "ticket_sha256": "fa02beb08d219178f637253075be920096e42ea1850a056e2ff19f30be12aee2", "frozen_at": "2026-12-16T13:18:23.854171+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 2／3着 7；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 6070／損益 3070／PFS 202.3%
- 参照：{"final_receipt_sha256": "9a7b4eccf53fc6c1837a98340f8f3532cd8703fea2eeff453c2fabce8ae31c07", "result_receipt_sha256": "6dec12c302ca578cf5196643254667c2306f11e5eecf9a2f550d6dd08a66fb26", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "0706aceeb2efa18127a6199972149af06cb49a7127eac88209e5613248800d43", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 42160, "pfs": 319.4}, "effective_revision": "REVISION_1", "source_at": "2026-12-16T04:19:35.340812+00:00", "source_receipt_sha256": "6c698dc799b0d39dfb89c57991e85ebf14d9cb762df213cb240086574fb1c974", "signed_final_at": "2026-12-16T04:19:47.719343+00:00", "delivered_ticket_sha256": "76b41808e77e9de59ac1b32c3f3fb6b49c2709aca5b6aa4788fef83f42a08020", "settled_ticket_sha256": "9a7b4eccf53fc6c1837a98340f8f3532cd8703fea2eeff453c2fabce8ae31c07"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 5, "SRI-L": 5, "T3I-L": 4, "HPI-L": 3}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（チェリーロード）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 2, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 3, 4], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "ORDERED_PAI |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | OK | {"pfs": 202.3, "profit_loss": 3070, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `a1c51431075853a7`／Learning State `b60681a4a437`</sub>
