# 2026-12-20 SAG_07 詳細反省（自動・実購入なし）

- 公式着順：12-3-1-8-11（上位3頭 [12, 3, 1]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 7／3着 3；W True・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 900／返還 0／払戻 460／損益 -440／PFS 51.1%
- 参照：{"revision": "SAG_07.r2", "ticket_sha256": "65c72673a023f79317789d834c2da00d005ffa6fd8056b5fa323d7f9b64d7b5e", "frozen_at": "2026-12-20T17:59:32.135868+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 1／3着 5；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 12070／損益 6070／PFS 201.2%
- 参照：{"final_receipt_sha256": "3ac60e57c08810b7e00dcc59147fd5a46cd1e5be3c6e3571172a9faa7c478420", "result_receipt_sha256": "333085287fb1ee7253784cb965b12c386b692b9f94b0219ee57c7272e263adca", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "2509b5c82d86176ee18fd143e469c3d45dbf34814582b575bf7db22e797ef006", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 12070, "pfs": 77.4}, "effective_revision": "REVISION_2", "source_at": "2026-12-20T09:31:13.857870+00:00", "source_receipt_sha256": "4f73ea9c1f1e5ce41eaa156bbbf0b193d9db0cd45210cb75b70dcb098654e005", "signed_final_at": "2026-12-20T09:31:30.763341+00:00", "delivered_ticket_sha256": "22c4775ee29e97e8889c0d103ae813de5f98e374c4868e65f33bbb057ba55ef3", "settled_ticket_sha256": "3ac60e57c08810b7e00dcc59147fd5a46cd1e5be3c6e3571172a9faa7c478420"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 4, "TPI-L": 4, "SRI-L": 4, "T3I-L": 6, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 1, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [12, 3, 1], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 201.2, "profit_loss": 6070, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `3d692b16f825c2f9`／Learning State `85c415f86be2`</sub>
