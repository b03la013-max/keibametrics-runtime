# 2026-12-24 NGY_03 詳細反省（自動・実購入なし）

- 公式着順：4-3-7-8-9（上位3頭 [4, 3, 7]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 4；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 800／損益 100／PFS 114.3%
- 参照：{"revision": "NGY_03.r2", "ticket_sha256": "3c6db2a8a3f45233dd5a72136de3f430d59cb2ade62b2d2c4317550265bfc3a9", "frozen_at": "2026-12-24T14:40:22.985560+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 6；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 640／損益 -2360／PFS 21.3%
- 参照：{"final_receipt_sha256": "f20208af04c8992f25173ac5208597f846c2aab29f064f1f7d5173f3500a498c", "result_receipt_sha256": "5012fd0aefde8b21bfc837514d0e36e13ee67bc1ed1e22b4f03d9f7ebbb3010c", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "78e568d3aed8c65f8e2f1f5a720902de83d5151b4f0adeaaa5adad74d9678e31", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 2810, "pfs": 19.5}, "effective_revision": "REVISION_1", "source_at": "2026-12-24T05:43:33.227522+00:00", "source_receipt_sha256": "4175ac841f22fb9d7a13024934f6e67fbf5070ba92fad1e039fa0be406141e27", "signed_final_at": "2026-12-24T05:43:46.373677+00:00", "delivered_ticket_sha256": "0e9fb39e8c7cb66c53f6f0528e9a32bc4e9527493dd82b00e7c0b716cde7ca4c", "settled_ticket_sha256": "f20208af04c8992f25173ac5208597f846c2aab29f064f1f7d5173f3500a498c", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 5, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ディープシャロー）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [4, 3, 7], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 21.3, "profit_loss": -2360, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 21.3, "tickets": 30, "payout": 640} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `34f84455263e9bf1`／Learning State `0c28788b3d84`</sub>
