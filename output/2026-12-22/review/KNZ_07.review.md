# 2026-12-22 KNZ_07 詳細反省（自動・実購入なし）

- 公式着順：6-10-7-3-1（上位3頭 [6, 10, 7]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 2／2着 1／3着 3；W False・P2 False・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 380／損益 -320／PFS 54.3%
- 参照：{"revision": "KNZ_07.r2", "ticket_sha256": "2e972eed4efc571838755b9cddac3fd721d85724147207af385606c4259ba661", "frozen_at": "2026-12-22T15:12:23.206047+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 1830／損益 -4170／PFS 30.5%
- 参照：{"final_receipt_sha256": "9ac0d1f7ad8d0bc6944d264a1cbd3ea6823d937f892b61759c84d2f595837a45", "result_receipt_sha256": "13b743ce8d12a40c9e0c4229edff57fa664376f99fc20de2649677caebb65246", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "b864e3938e712c260a108b89f37dc8d0688fc7c196fe8425a74e2c75f737486c", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 1610, "pfs": 12.2}, "effective_revision": "REVISION_1", "source_at": "2026-12-22T06:14:32.462416+00:00", "source_receipt_sha256": "574a49ba76341ca697d00e187f30302cfbea29455e64fbdb4594a2478734f818", "signed_final_at": "2026-12-22T06:14:45.134314+00:00", "delivered_ticket_sha256": "1dbefc9325ac43ae39e4d06c014bead79a3bfb6a24f468802ea965712f7922e9", "settled_ticket_sha256": "9ac0d1f7ad8d0bc6944d264a1cbd3ea6823d937f892b61759c84d2f595837a45"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 1, "SRI-L": 1, "T3I-L": 3, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [6, 10, 7], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED", |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 30.5, "profit_loss": -4170, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 30.5, "tickets": 60, "payout": 1830} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `7c328439c4b695c1`／Learning State `b09d148d997b`</sub>
