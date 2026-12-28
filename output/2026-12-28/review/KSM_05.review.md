# 2026-12-28 KSM_05 詳細反省（自動・実購入なし）

- 公式着順：5-4-3-1-6（上位3頭 [5, 4, 3]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 800／返還 0／払戻 940／損益 140／PFS 117.5%
- 参照：{"revision": "KSM_05.r2", "ticket_sha256": "3fc76a8212f1138532749dfa839a617753384e381b3120a02b199e623166557d", "frozen_at": "2026-12-28T11:52:08.139630+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 1460／損益 -4540／PFS 24.3%
- 参照：{"final_receipt_sha256": "aa2f4d8daaf2f73c7290f0b9525a2e92ab0229e47483876d89eff72b2bfda761", "result_receipt_sha256": "ff940f6379e12b2999f9157a6f2ab38aa6a2972cc2892dca73f2ab307fb4229c", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "bacb3aa70516a1ff4a61b63849e5525767ad3ddf34c398821def1919639dc635", "signed_final_ticket_count": 90, "signed_final_total_investment": 9000, "signed_final_settlement": {"invest": 9000, "refund": 0, "effective_invest": 9000, "payout": 1460, "pfs": 16.2}, "effective_revision": "REVISION_1", "source_at": "2026-12-28T02:56:33.782775+00:00", "source_receipt_sha256": "76aa92c12d4fbd8ea4cc5cef9b3caea7b90c7860831cd77910cfc397defa52f1", "signed_final_at": "2026-12-28T02:56:46.708099+00:00", "delivered_ticket_sha256": "2c3d36d27295d75bf0d8cb4f45eb4bc5f44279d56cb6e7ed045811b0353a92d2", "settled_ticket_sha256": "aa2f4d8daaf2f73c7290f0b9525a2e92ab0229e47483876d89eff72b2bfda761", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ギアセカンド）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [5, 4, 3], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 24.3, "profit_loss": -4540, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 24.3, "tickets": 60, "payout": 1460} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `09dc66929d2d3319`／Learning State `babc8364c313`</sub>
