# 2026-12-10 NGY_06 詳細反省（自動・実購入なし）

- 公式着順：10-1-11-2-5（上位3頭 [10, 1, 11]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 10／3着 3；W True・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 600／損益 -100／PFS 85.7%
- 参照：{"revision": "NGY_06.r2", "ticket_sha256": "a4bc446c6a94bb7943e97663b4b7a48ac98d13b89cc12d6ef7c4aaab4b7edfb2", "frozen_at": "2026-12-10T16:21:18.061821+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 3；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 1470／損益 -1530／PFS 49.0%
- 参照：{"final_receipt_sha256": "7a68e9bb9e42e5c2950adfbe8f430aa05112d0a3d81033b49f8ef39fd4ab893d", "result_receipt_sha256": "f28f9db16b922626e50a7b34cb52f22f9ff5ef011c851dbc0c3fc6088c33a22b", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "d97c5052863b18c2daaad1ff556b58f5621b521f59169fede7ca5591871ae483", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 1470, "pfs": 10.2}, "effective_revision": "REVISION_1", "source_at": "2026-12-10T07:22:04.122121+00:00", "source_receipt_sha256": "bf898188a906ee8bcf0853d2f71a0baf2b89ad59b7b6216f208de33e05a318cc", "signed_final_at": "2026-12-10T07:22:17.086517+00:00", "delivered_ticket_sha256": "841a971606d1500d15a190412877978a18b62a989e4dc9d345effa6837ee69f2", "settled_ticket_sha256": "7a68e9bb9e42e5c2950adfbe8f430aa05112d0a3d81033b49f8ef39fd4ab893d"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 1, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（グランスプリント）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 3, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 1, 11], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROL |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 49.0, "profit_loss": -1530, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 49.0, "tickets": 30, "payout": 1470} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `55bc116b2a53d28f`／Learning State `df731ff88857`</sub>
