# 2026-12-27 MIZ_01 詳細反省（自動・実購入なし）

- 公式着順：5-9-4-8-12（上位3頭 [5, 9, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 4／2着 1／3着 9；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "MIZ_01.r2", "ticket_sha256": "1f5a38ba8577bcb7ca7e349d8d649d24ba868df6fc0f5b77a1dd8a1022200cce", "frozen_at": "2026-12-27T09:45:17.941452+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 9；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 870／損益 -5130／PFS 14.5%
- 参照：{"final_receipt_sha256": "6c1751d92a8bb2ba7ba3dba988579ca1b50a350cf52e753527c09f3fda487f50", "result_receipt_sha256": "8777834b49c5fb2c5da35ea0d80074a02abe71b992db3fd1c44d39c5394275ca", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "d1175f1be245cb29612c0160dc63b238595276b5ec8cd2db7e35df03bdb81170", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 77110, "pfs": 494.3}, "effective_revision": "REVISION_1", "source_at": "2026-12-27T00:48:46.706682+00:00", "source_receipt_sha256": "039bb017995833b02165dfe1869fa9136739355406762cc32ce9166c97830938", "signed_final_at": "2026-12-27T00:49:02.280670+00:00", "delivered_ticket_sha256": "98596a0f2d12c63b37718eec5991e10f67ed8aeb84fa7d599e77a6111f719d1c", "settled_ticket_sha256": "6c1751d92a8bb2ba7ba3dba988579ca1b50a350cf52e753527c09f3fda487f50", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 4, "SRI-L": 2, "T3I-L": 1, "HPI-L": 5}, "ruled_neutral_share": 0.138} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ビッグノエルルーフ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 9, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [5, 9, 4], "rescues": [], "supports": ["P2_ROLE_CONFIRMED", "ORDERED_PAIR |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 14.5, "profit_loss": -5130, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 14.5, "tickets": 60, "payout": 870} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `a8e024c3840f0edd`／Learning State `623c062c9a01`</sub>
