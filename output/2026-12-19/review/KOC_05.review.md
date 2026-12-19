# 2026-12-19 KOC_05 詳細反省（自動・実購入なし）

- 公式着順：9-2-8-10-6（上位3頭 [9, 2, 8]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 2／2着 3／3着 1；W False・P2 False・P3 False
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 830／損益 130／PFS 118.6%
- 参照：{"revision": "KOC_05.r2", "ticket_sha256": "b940bec1629c906a313909763786e7dc6fc3db277b9d0217f43aa15b800d4c65", "frozen_at": "2026-12-19T16:26:06.929495+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 2520／損益 -3480／PFS 42.0%
- 参照：{"final_receipt_sha256": "a973e35791c25e09b2abcbb1187e3cd7ad7ab408a9141fd0feb17e0eed76e78b", "result_receipt_sha256": "ff250088133382b8b8b0b7cbed4c8f4848f2b192dccd46e52a657e04d6cc2006", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "156fd7cf3277cfd431ff20fb601e6ec53879612a98db9b216a039562590f2cf1", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 2520, "pfs": 19.1}, "effective_revision": "REVISION_1", "source_at": "2026-12-19T07:35:58.269582+00:00", "source_receipt_sha256": "80421e5beebdc98aa95b0f5719ee8eb9b0e65fe31e651f4823b60927d18237ec", "signed_final_at": "2026-12-19T07:36:10.792745+00:00", "delivered_ticket_sha256": "18661a43bd8414bd4e83cd60b51c8db6cb5082d118759d0c912c6fbcf9dfd1c4", "settled_ticket_sha256": "a973e35791c25e09b2abcbb1187e3cd7ad7ab408a9141fd0feb17e0eed76e78b"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 2, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [9, 2, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 42.0, "profit_loss": -3480, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 42.0, "tickets": 60, "payout": 2520} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `897cf43521121595`／Learning State `a9d323475371`</sub>
