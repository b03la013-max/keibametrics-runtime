# 2026-12-08 MIZ_04 詳細反省（自動・実購入なし）

- 公式着順：10-8-1-2-12（上位3頭 [10, 8, 1]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 380／損益 -320／PFS 54.3%
- 参照：{"revision": "MIZ_04.r2", "ticket_sha256": "51dce8d420b9e77eb06994a777fe5bdb90c6c899c5bb348b934496e36acbe935", "frozen_at": "2026-12-08T11:31:28.844836+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 4／3着 1；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 2040／損益 -3960／PFS 34.0%
- 参照：{"final_receipt_sha256": "62ea3f09658ed29f586e527fa0c4a1fcb175f47109c80ed0a7b7c1a48f65cb76", "result_receipt_sha256": "657608e8b131b4a8b0be64df5b749e42d5816939798f7ab793c473286d4a54cd", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "32e7151fb41b5a08e5157c453392e9c51d852aa56491b3aa24a1875707a5c4ac", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 2040, "pfs": 13.1}, "effective_revision": "REVISION_1", "source_at": "2026-12-08T02:33:44.242211+00:00", "source_receipt_sha256": "26a3de3b38c6df16dbd4980878779599a7b6016b08fef56499e8ce556e02d4c6", "signed_final_at": "2026-12-08T02:33:57.744946+00:00", "delivered_ticket_sha256": "d8d7f88acbc3a440fa92e0aa511d2ca0fd7f9447692546e12fd9ed73b797c0ba", "settled_ticket_sha256": "62ea3f09658ed29f586e527fa0c4a1fcb175f47109c80ed0a7b7c1a48f65cb76"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 6, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 4, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 8, 1], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | ISSUE | {"pfs": 34.0, "profit_loss": -3960, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 34.0, "tickets": 60, "payout": 2040} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `15de7a91f3fc6be5`／Learning State `8755e20a41ad`</sub>
