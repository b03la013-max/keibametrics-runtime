# 2026-12-17 KAW_11 詳細反省（自動・実購入なし）

- 公式着順：4-3-5-1-6（上位3頭 [4, 3, 5]）
- 距離帯：MIDDLE(1701-2100)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 3／2着 2／3着 1；W False・P2 True・P3 False
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 800／返還 0／払戻 1490／損益 690／PFS 186.2%
- 参照：{"revision": "KAW_11.r2", "ticket_sha256": "2cf5885444c9f12956ee18d1e1af1d78490b9bfcc5b4806ea3f6b01a3738d460", "frozen_at": "2026-12-17T19:28:36.671162+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 1／3着 2；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 22740／損益 19740／PFS 758.0%
- 参照：{"final_receipt_sha256": "bac67c868884aa31d2c9490e0b2da3cd3e93dc1f72c4a35623733d3bcf602ba9", "result_receipt_sha256": "07c7d073f1597dd989122c690b548e62a6034771acede5dd8e757e79be925214", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "2ff55f0e67cd4deff1319a7b67e64e52863b9c5e5df1c1113a7b2954350f006f", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 22740, "pfs": 189.5}, "effective_revision": "REVISION_2", "source_at": "2026-12-17T11:02:09.968609+00:00", "source_receipt_sha256": "361654c86f0c70a7ce0f54eac6b5b05301b7b4cf1c67f2020864a4fe920b6fb5", "signed_final_at": "2026-12-17T11:02:23.995724+00:00", "delivered_ticket_sha256": "9db3c20cf9f0935d3d4d78bb0fc7198ca1abea3d7a8cf26d0dbac7b7f44022a6", "settled_ticket_sha256": "bac67c868884aa31d2c9490e0b2da3cd3e93dc1f72c4a35623733d3bcf602ba9"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 4, "SRI-L": 4, "T3I-L": 2, "HPI-L": 2}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 1, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [4, 3, 5], "rescues": [], "supports": ["P3_ROLE_CONFIRMED", "ORDERED_PAIR |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 758.0, "profit_loss": 19740, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `e225f36075587502`／Learning State `358e47c528bc`</sub>
