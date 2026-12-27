# 2026-12-27 MIZ_10 詳細反省（自動・実購入なし）

- 公式着順：3-2-12-11-7（上位3頭 [3, 2, 12]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 2／2着 8／3着 1；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 220／損益 -480／PFS 31.4%
- 参照：{"revision": "MIZ_10.r2", "ticket_sha256": "3ed39f10cf3ed396fef88509eae2af5fa14c12168f969c17ea02f56785cd6330", "frozen_at": "2026-12-27T15:12:25.733044+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 6；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 6200／損益 200／PFS 103.3%
- 参照：{"final_receipt_sha256": "db250eec7688f37a00a27f3f0757e7d3c8be4381711b0c0466d65eabdf52c524", "result_receipt_sha256": "ab25a0dcb3c5884a1ccd00d2dbdbe11ca0ec2b6d16956e362cdaeade50d3280d", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "5574a48ee10ea7880a7a671cdf52381822d848fdd55ca37749f19ad1b98de3b4", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 6200, "pfs": 39.7}, "effective_revision": "REVISION_1", "source_at": "2026-12-27T06:14:35.137880+00:00", "source_receipt_sha256": "0d843aa329d8fb024104fe77bd22186aaf78d46822693de3fac47c4563df19b7", "signed_final_at": "2026-12-27T06:14:51.753990+00:00", "delivered_ticket_sha256": "5575003680802df2f505f0b382c77bd3a1c81abdd4a62a599025d587d9df3957", "settled_ticket_sha256": "db250eec7688f37a00a27f3f0757e7d3c8be4381711b0c0466d65eabdf52c524", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 5, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [3, 2, 12], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 103.3, "profit_loss": 200, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `077ddad47c13061a`／Learning State `54e2e71ec703`</sub>
