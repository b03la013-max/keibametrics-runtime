# 2026-12-08 NGY_09 詳細反省（自動・実購入なし）

- 公式着順：2-10-3-8-1（上位3頭 [2, 10, 3]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 4／2着 2／3着 7；W False・P2 True・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 800／返還 0／払戻 0／損益 -800／PFS 0.0%
- 参照：{"revision": "NGY_09.r2", "ticket_sha256": "b695b45c85108af080af7a7066ff93e2957a43decd888cb521754d015bd243fb", "frozen_at": "2026-12-08T17:50:05.614855+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 1／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 26110／損益 20110／PFS 435.2%
- 参照：{"final_receipt_sha256": "59f2c3de85a8b447b100a2cd77f6e12ee7f9b97eb0c403269fb2149614d2ad1b", "result_receipt_sha256": "4044bc815acad854492f706e9612d11c5fdf5af1aeac5cb58d112959f6541e03", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "d8cd6440d114b34bda1d892b5de697ad29c199866d82fb1c05f9e2e8738d0c56", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 26110, "pfs": 181.3}, "effective_revision": "REVISION_1", "source_at": "2026-12-08T08:52:37.712492+00:00", "source_receipt_sha256": "3f37a91ebc19546baf210dd00aea4752c39e08c8224bde13d9168622789f0387", "signed_final_at": "2026-12-08T08:52:50.188546+00:00", "delivered_ticket_sha256": "b46e801583e40caed56bfbae3652530d07eba00b231beba895fe354e7970fbb3", "settled_ticket_sha256": "59f2c3de85a8b447b100a2cd77f6e12ee7f9b97eb0c403269fb2149614d2ad1b"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 4, "SRI-L": 4, "T3I-L": 1, "HPI-L": 9}, "ruled_neutral_share": 0.072} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 1, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [2, 10, 3], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CON |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | OK | {"pfs": 435.2, "profit_loss": 20110, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `0d37f7541e10de79`／Learning State `82be43fbc08a`</sub>
