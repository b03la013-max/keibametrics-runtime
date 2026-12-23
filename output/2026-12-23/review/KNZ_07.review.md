# 2026-12-23 KNZ_07 詳細反省（自動・実購入なし）

- 公式着順：8-7-4-3-9（上位3頭 [8, 7, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 6；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 3880／損益 3180／PFS 554.3%
- 参照：{"revision": "KNZ_07.r2", "ticket_sha256": "cce33fcec0907129cfe97e533735d19301629090a3dff071ea6cdb793738c33b", "frozen_at": "2026-12-23T15:02:17.851374+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 6；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 2650／損益 -350／PFS 88.3%
- 参照：{"final_receipt_sha256": "ff2858ef5a8e931307161e4884759cb65ec49c77b25b58a56f0fc4a5decfed62", "result_receipt_sha256": "1ceba4d40c76b63129fb438b77f8b68f226d13c3279f2d2bef75442fea5aee90", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "e22143e9b41df7ac1a2c72b035abc51f66c125965ba9ea4fab4a9a47600991d8", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 6320, "pfs": 47.9}, "effective_revision": "REVISION_1", "source_at": "2026-12-23T06:04:21.253144+00:00", "source_receipt_sha256": "c26faed3172ef9823d11226ef21c07ddae0d8f0a5f96d81b57e2abe1200f98df", "signed_final_at": "2026-12-23T06:04:30.928209+00:00", "delivered_ticket_sha256": "d27a5382cef509810de858bd4bdc6594d793acdc6038a3c0c3d31519cc2cde21", "settled_ticket_sha256": "ff2858ef5a8e931307161e4884759cb65ec49c77b25b58a56f0fc4a5decfed62"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 1, "HPI-L": 2}, "ruled_neutral_share": 0.103} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補5頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [8, 7, 4], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 88.3, "profit_loss": -350, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 88.3, "tickets": 30, "payout": 2650} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `285de3f3fe66a443`／Learning State `47a34bd4a3fe`</sub>
