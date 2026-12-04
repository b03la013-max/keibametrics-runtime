# 2026-12-04 OHI_02 詳細反省（自動・実購入なし）

- 公式着順：6-8-7-4-3（上位3頭 [6, 8, 7]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 3／2着 1／3着 7；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "OHI_02.r2", "ticket_sha256": "cf7a4f01f0532822638913bf130316b4612d8c9be2adb5ef19812c45846b8557", "frozen_at": "2026-12-04T14:18:10.079744+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 1／3着 5；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 11170／損益 5170／PFS 186.2%
- 参照：{"final_receipt_sha256": "394a3d4b307f158c8ed06b6517356710bb4a71066b064dc0d8c42b20487d9d89", "result_receipt_sha256": "883e487a6f7f1ddc3697a6b5d2cb69eda386ba8f072b383a1e8baa0b64846683", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "017237081b2fba62b140120812a540f6dfe2755b965037fb8752d5c17b9bc67c", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 11170, "pfs": 93.1}, "effective_revision": "REVISION_2", "source_at": "2026-12-04T05:54:37.302597+00:00", "source_receipt_sha256": "d189a6a537cdf6dd81ff2a0be17dd885090750a00eb4ef077279539fc7953aa8", "signed_final_at": "2026-12-04T05:54:48.322604+00:00", "delivered_ticket_sha256": "962d4bcefc90121c305b3bac3f96640f2485109122ac36672a387d7089e65942", "settled_ticket_sha256": "394a3d4b307f158c8ed06b6517356710bb4a71066b064dc0d8c42b20487d9d89"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 2, "HPI-L": 2}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（グリスタン）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 1, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [6, 8, 7], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | OK | {"pfs": 186.2, "profit_loss": 5170, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `b2eebe6df140fcc6`／Learning State `4902003aab64`</sub>
