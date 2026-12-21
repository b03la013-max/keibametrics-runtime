# 2026-12-21 MIZ_01 詳細反省（自動・実購入なし）

- 公式着順：6-1-8-7-9（上位3頭 [6, 1, 8]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 10／3着 4；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 110／損益 -590／PFS 15.7%
- 参照：{"revision": "MIZ_01.r2", "ticket_sha256": "0f3eb893b96142689ca7d935d7b81238d736c133005182a86ff2e5ef0e4cf293", "frozen_at": "2026-12-21T09:45:30.450589+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 3；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 570／損益 -5430／PFS 9.5%
- 参照：{"final_receipt_sha256": "fb23abb05cd1d46a2e420fe1ce2a8f2179eed14a75ad4c4b6c4f49a5c197f70a", "result_receipt_sha256": "1b064ceba228cee32f26fa9f3c92173e4a3b7fc956d845631118fb0c9b2900eb", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "5d4e4550e52b7fd4644064fa5b5e5de7ad2370042462ab9d3690083bbff5db9c", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 570, "pfs": 4.3}, "effective_revision": "REVISION_2", "source_at": "2026-12-21T01:23:08.620028+00:00", "source_receipt_sha256": "e506fd1fa9423d3ce3912d3f4b5b30113cc6427f17567b647c679992d0274bb0", "signed_final_at": "2026-12-21T01:23:22.445319+00:00", "delivered_ticket_sha256": "8efc9529e7f47c984350f693de61f7c123f3465ce697da0263abeef0fbe58613", "settled_ticket_sha256": "fb23abb05cd1d46a2e420fe1ce2a8f2179eed14a75ad4c4b6c4f49a5c197f70a"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（シンギュラーレディ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [6, 1, 8], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 9.5, "profit_loss": -5430, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 9.5, "tickets": 60, "payout": 570} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `503f85bcafce6a7c`／Learning State `4fbb50808d19`</sub>
