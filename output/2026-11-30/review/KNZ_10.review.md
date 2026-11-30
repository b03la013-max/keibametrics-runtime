# 2026-11-30 KNZ_10 詳細反省（自動・実購入なし）

- 公式着順：10-5-3-7-4（上位3頭 [10, 5, 3]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 2／2着 1／3着 6；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 1600／返還 0／払戻 4530／損益 2930／PFS 283.1%
- 参照：{"revision": "KNZ_10.r2", "ticket_sha256": "0dfd8e8a5f86e0030a014420da42bac06750dd09fcf37849370fca41ee570f7c", "frozen_at": "2026-11-30T17:15:57.819733+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 1／3着 6；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 18360／損益 12360／PFS 306.0%
- 参照：{"final_receipt_sha256": "531d9b992fea193d2d24e11a81148dae43f8378d36d41f6fac0e727060166614", "result_receipt_sha256": "a3f7f94240791d0903dd04c1886e8ab6baa27505dea785282ba456146e9dc997", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "1cd1fb74247ba607ca480ad301350b96a50bd2b55e5a6bd9ed0e47b622e97dc5", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 18360, "pfs": 127.5}, "effective_revision": "REVISION_2", "source_at": "2026-11-30T08:52:19.341548+00:00", "source_receipt_sha256": "8e8ae8914555bb1410ef970ae40c61f8fb734c257bd8575f6495f7a66469ff57", "signed_final_at": "2026-11-30T08:52:31.399785+00:00", "delivered_ticket_sha256": "c111423e30127522180d453ad8bb24c9ab18f148fb39104e5a337f573eb49a0a", "settled_ticket_sha256": "531d9b992fea193d2d24e11a81148dae43f8378d36d41f6fac0e727060166614"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 3, "TPI-L": 4, "SRI-L": 3, "T3I-L": 2, "HPI-L": 4}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 1, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 5, 3], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "P3_ROLE_CON |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | OK | {"pfs": 306.0, "profit_loss": 12360, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `0724b5e1085905ec`／Learning State `a182a1dde9df`</sub>
