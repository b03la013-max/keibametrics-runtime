# 2026-12-16 MIZ_12 詳細反省（自動・実購入なし）

- 公式着順：11-4-7-5-1（上位3頭 [11, 4, 7]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 4／3着 2；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 370／損益 -330／PFS 52.9%
- 参照：{"revision": "MIZ_12.r2", "ticket_sha256": "c1e972bfe0b8dda789582145775d8c5dbabc58d6712f9b18a583d49da4163ded", "frozen_at": "2026-12-16T16:17:23.459493+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 3／3着 1；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 3100／損益 100／PFS 103.3%
- 参照：{"final_receipt_sha256": "464aefc606d76d6409416cbd6704b170ff2a9ce7185bdb749c4a0032741d37da", "result_receipt_sha256": "c2697034c6a5a4ef85e5d691e1ee68f126579c5de754adaa160a7e8faaefad8a", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "57f82fd9aae90c4cfbce41c96678cadeb7231b53cf0f02f36b59c93b4ac1815b", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 3100, "pfs": 19.9}, "effective_revision": "REVISION_1", "source_at": "2026-12-16T07:19:32.322422+00:00", "source_receipt_sha256": "d9378a8a99ba7057574efa72214661341a0d720a22cfbb791bd20e2e6ff9c5c1", "signed_final_at": "2026-12-16T07:19:46.379001+00:00", "delivered_ticket_sha256": "c219e7afd79159383702d13606fec5d59ed69c639e419146b41a3dee33b6ddc8", "settled_ticket_sha256": "464aefc606d76d6409416cbd6704b170ff2a9ce7185bdb749c4a0032741d37da"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 2, "T3I-L": 2, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 3, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [11, 4, 7], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 103.3, "profit_loss": 100, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `789d3666469df71a`／Learning State `7afad8025191`</sub>
