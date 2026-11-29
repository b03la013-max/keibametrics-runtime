# 2026-11-29 KNZ_07 詳細反省（自動・実購入なし）

- 公式着順：2-9-11-4-6（上位3頭 [2, 9, 11]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 2／2着 1／3着 4；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 1940／損益 1240／PFS 277.1%
- 参照：{"revision": "KNZ_07.r2", "ticket_sha256": "ec20d479456ce6ef307a021a32a4dbe312cba7e21e24aefe59992e5382d1065d", "frozen_at": "2026-11-29T16:30:12.347770+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 4／3着 3；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 6140／損益 140／PFS 102.3%
- 参照：{"final_receipt_sha256": "f208a7c8b5e2de4966af43c1d100411281fff9d6b5aecb7fd14f555ed38e76d1", "result_receipt_sha256": "8828c36f4eee32cba722e57121f42eba8e068efd11df4f2a73b843fb56bff8b1", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "b658aca2614500e19488b5f3e1edccfda7c660272bc1973e8b55f83454632053", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 6140, "pfs": 42.6}, "effective_revision": "REVISION_2", "source_at": "2026-11-29T08:08:28.092125+00:00", "source_receipt_sha256": "a27bb59677c69e244ac3cd2d65456028f69143493f86e34108b8ff4777bcb232", "signed_final_at": "2026-11-29T08:08:40.661056+00:00", "delivered_ticket_sha256": "d0692ede12bd799002517f8a53ffc27c044085c98f5fab11df3c828241497ef0", "settled_ticket_sha256": "f208a7c8b5e2de4966af43c1d100411281fff9d6b5aecb7fd14f555ed38e76d1"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 2, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（エレインアスティ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 4, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [2, 9, 11], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | OK | {"pfs": 102.3, "profit_loss": 140, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `abffc7ddbe448a2b`／Learning State `eb243e9424ba`</sub>
