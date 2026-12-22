# 2026-12-22 NGY_05 詳細反省（自動・実購入なし）

- 公式着順：6-3-4-10-9（上位3頭 [6, 3, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 5／3着 3；W True・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "NGY_05.r2", "ticket_sha256": "0db64053874566f18e6ed9202d8fb84cd155f2cad793b9aa61a7c4323c27379b", "frozen_at": "2026-12-22T16:12:24.471625+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 4／3着 1；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 40330／損益 34330／PFS 672.2%
- 参照：{"final_receipt_sha256": "ee6e3a1b728deef3ef79f9b5f9f9e3cb515c3539f1d8245ce96642adab78f7f7", "result_receipt_sha256": "17fab2f7ec0efe8cade9960cca241b5259040a52025b9c5e854bb91abbac0d7f", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "652381f3a14ca7adc7365d2091488921f218ec6fc889b3e5f32146ca97ddaa78", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 40330, "pfs": 280.1}, "effective_revision": "REVISION_1", "source_at": "2026-12-22T07:14:33.381487+00:00", "source_receipt_sha256": "3cd86c3b84464292075ceaa6ebc3bff00144fd01ea6c9edeb8293c7edb6e6199", "signed_final_at": "2026-12-22T07:14:46.281155+00:00", "delivered_ticket_sha256": "8965b30e9997655d9c864222a05ae02ea0fcf626b800c1e267a364200cbdc22f", "settled_ticket_sha256": "ee6e3a1b728deef3ef79f9b5f9f9e3cb515c3539f1d8245ce96642adab78f7f7"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 6, "TPI-L": 4, "SRI-L": 6, "T3I-L": 7, "HPI-L": 4}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（シュトルムカイザー）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 4, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [6, 3, 4], "rescues": [], "supports": ["P3_ROLE_CONFIRMED"], "misses": [" |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 672.2, "profit_loss": 34330, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `fc3c34fc93f79e86`／Learning State `5930c792f1e1`</sub>
