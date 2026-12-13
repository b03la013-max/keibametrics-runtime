# 2026-12-13 KNZ_09 詳細反省（自動・実購入なし）

- 公式着順：4-7-9-2-6（上位3頭 [4, 7, 9]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 3／3着 4；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 1600／返還 0／払戻 1340／損益 -260／PFS 83.8%
- 参照：{"revision": "KNZ_09.r2", "ticket_sha256": "c7d91e40fe4ba98f987235ff21a3b6af6c823b6918e3c436959d20ccac1820d6", "frozen_at": "2026-12-13T18:16:14.999746+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 5／3着 3；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 390／損益 -2610／PFS 13.0%
- 参照：{"final_receipt_sha256": "bb3099d56fb98c41c499c90835c7665cd5b48e7ea3865ed2473a5648fc8c48e6", "result_receipt_sha256": "2022a28c3fcb2413123e879ae00988d213722449145ad9252e19017cc0c24220", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "fb62aa928725cc613deb1fa1c7cc62c1a86fdc3c05385f6eaf52b9c728b7f46d", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 1140, "pfs": 9.5}, "effective_revision": "REVISION_1", "source_at": "2026-12-13T09:33:09.168104+00:00", "source_receipt_sha256": "2f12759cf5764f7b08770f71e567c157a3d504315039da3dfdd8b8e7d1252956", "signed_final_at": "2026-12-13T09:33:18.281377+00:00", "delivered_ticket_sha256": "100c6f21e54cc285224b45ce14d0b482de7bb5161f50c15d8fde2532d8491dc9", "settled_ticket_sha256": "bb3099d56fb98c41c499c90835c7665cd5b48e7ea3865ed2473a5648fc8c48e6"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 4, "HPI-L": 1}, "ruled_neutral_share": 0.073} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 5, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [4, 7, 9], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 13.0, "profit_loss": -2610, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 13.0, "tickets": 30, "payout": 390} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `a51d35909034607f`／Learning State `78d8c07cdd49`</sub>
