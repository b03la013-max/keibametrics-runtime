# 2026-12-28 KSM_08 詳細反省（自動・実購入なし）

- 公式着順：7-2-6-3-4（上位3頭 [7, 2, 6]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 3／3着 4；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 740／損益 40／PFS 105.7%
- 参照：{"revision": "KSM_08.r2", "ticket_sha256": "802973d8d20caa635b9a44ddc2e2ec058a2c7cead634d62daefd949fe9ed2be0", "frozen_at": "2026-12-28T13:27:07.587900+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 6／3着 2；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 4140／損益 -1860／PFS 69.0%
- 参照：{"final_receipt_sha256": "b7ed1ec44230009b15d8bb87a69090f41a62a5ac872e3b6553f8c1565e49d3e2", "result_receipt_sha256": "af5b263ff9657be3af6138672933d3d3f33850ddc2a5d7b3b8f419fcd1d1356b", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "2a45a4ed8d9b59dbad11100d65c75298b4a1512541e3720d41c70b9d259865ad", "signed_final_ticket_count": 90, "signed_final_total_investment": 9000, "signed_final_settlement": {"invest": 9000, "refund": 0, "effective_invest": 9000, "payout": 4140, "pfs": 46.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-28T04:32:22.481026+00:00", "source_receipt_sha256": "97398588a033da7012916c865ec609d4729b0bae64f484927650923022364915", "signed_final_at": "2026-12-28T04:32:34.398517+00:00", "delivered_ticket_sha256": "10f7a632e112a98fe4de3bc63054d2e1b16b4631282df0acfb30623649ed6280", "settled_ticket_sha256": "b7ed1ec44230009b15d8bb87a69090f41a62a5ac872e3b6553f8c1565e49d3e2", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 2, "T3I-L": 3, "HPI-L": 3}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ウィステリアベル）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 6, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [7, 2, 6], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 69.0, "profit_loss": -1860, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 69.0, "tickets": 60, "payout": 4140} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `bcaca527bd1b6cca`／Learning State `ef1a0053a8a9`</sub>
