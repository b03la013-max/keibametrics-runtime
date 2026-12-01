# 2026-12-01 MIZ_08 詳細反省（自動・実購入なし）

- 公式着順：8-6-4-9-5（上位3頭 [8, 6, 4]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 3／2着 1／3着 5；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "MIZ_08.r2", "ticket_sha256": "fb7c15414973e797087599c45f33374e212ddc43e242a746017a7bb52fb89b9c", "frozen_at": "2026-12-01T15:00:14.884247+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 7；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 2230／損益 -3770／PFS 37.2%
- 参照：{"final_receipt_sha256": "ead04e63cf47358021eaac535ef8782a69720a6e4d74f18872c14a3e951398ce", "result_receipt_sha256": "7a654fe087b8f02352eb0b5a74d36f335d8ee362df746689a18801465327e82e", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "21bb91b74ee52a6eb6ac5c6964d8d023303a6aa5f7573d86090e8cb30adc07cc", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 21710, "pfs": 180.9}, "effective_revision": "REVISION_2", "source_at": "2026-12-01T06:37:10.440208+00:00", "source_receipt_sha256": "3ecd7d6d96f7922e181de3a737fe1d5e88104673371e42f9d593b2055941185f", "signed_final_at": "2026-12-01T06:37:21.253838+00:00", "delivered_ticket_sha256": "353f4a96543194cb838d0cdeda3cf52cd4527c613d7f75d146408241cc3ebeee", "settled_ticket_sha256": "ead04e63cf47358021eaac535ef8782a69720a6e4d74f18872c14a3e951398ce"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 3, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ポマイカイ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [8, 6, 4], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 37.2, "profit_loss": -3770, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 37.2, "tickets": 60, "payout": 2230} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `935800f726221243`／Learning State `1edbb5b030c0`</sub>
