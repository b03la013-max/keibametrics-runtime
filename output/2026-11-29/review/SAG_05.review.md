# 2026-11-29 SAG_05 詳細反省（自動・実購入なし）

- 公式着順：7-10-2-6-1（上位3頭 [7, 10, 2]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 2／2着 5／3着 3；W False・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "SAG_05.r2", "ticket_sha256": "62244426927cd21f047b47fef42d9e07581d412ea054245b82d1ffed20fe57fb", "frozen_at": "2026-11-29T16:56:22.328037+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 5／3着 6；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 1290／損益 -4710／PFS 21.5%
- 参照：{"final_receipt_sha256": "01f705710549a303241cebc08b5ce326d5d399c2262448f1153152240b6c2246", "result_receipt_sha256": "6f01d587dcced88999d03723bbcb632566b7304df2e39faa9357aa4480d9fbeb", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "341efce1221116a8bbeb783cc5af9ca09a264d5d4a2d7589e7ae55bd96733159", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 25600, "pfs": 193.9}, "effective_revision": "REVISION_2", "source_at": "2026-11-29T08:31:03.964104+00:00", "source_receipt_sha256": "967edbd87766c9a946db1e3b180f57712ea095b4a6227127b02e492d672bebf9", "signed_final_at": "2026-11-29T08:31:15.690989+00:00", "delivered_ticket_sha256": "ec535a0d9c2f44f996f0ad49adb68f1599534fd478e36cb4cff12e1f6dead5ef", "settled_ticket_sha256": "01f705710549a303241cebc08b5ce326d5d399c2262448f1153152240b6c2246"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 4, "HPI-L": 1}, "ruled_neutral_share": 0.072} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 5, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [7, 10, 2], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_c |
| CAPITAL | ISSUE | {"pfs": 21.5, "profit_loss": -4710, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 21.5, "tickets": 60, "payout": 1290} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `8b04a79801f14428`／Learning State `5c5cb5171b59`</sub>
