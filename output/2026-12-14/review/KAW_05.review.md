# 2026-12-14 KAW_05 詳細反省（自動・実購入なし）

- 公式着順：4-1-11-3-7（上位3頭 [4, 1, 11]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 1／2着 7／3着 3；W True・P2 False・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 1320／損益 620／PFS 188.6%
- 参照：{"revision": "KAW_05.r2", "ticket_sha256": "7bc76c73103115e10c2b24a07272344fe6ce1b240eeef925be45250e05436c3d", "frozen_at": "2026-12-14T16:24:54.375804+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 2；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 7380／損益 4380／PFS 246.0%
- 参照：{"final_receipt_sha256": "c1a3289a583dfed68fefbe1b5ac6da3ca12e41d2bbcb3fc54096b89aeb553e6c", "result_receipt_sha256": "653f51c57303ac5492b53ede48b64ccca244a69f6630874cd15ffda8b2dd612a", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "aaa2ed40be9a76f3cdf74fb8ac6271f0d94d501087bf54be8ebc249ba5f0725b", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 7380, "pfs": 47.3}, "effective_revision": "REVISION_1", "source_at": "2026-12-14T07:34:07.854101+00:00", "source_receipt_sha256": "fcc53d61e2732549f8a4b1317ab0d09badb5a998d73b7fca992c539c0512c6f4", "signed_final_at": "2026-12-14T07:34:21.469217+00:00", "delivered_ticket_sha256": "76efe0f2e7d0de86eb4dcd629679992a035ad1a2419deb592fa91e24b2dc6fa6", "settled_ticket_sha256": "c1a3289a583dfed68fefbe1b5ac6da3ca12e41d2bbcb3fc54096b89aeb553e6c"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 2, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [4, 1, 11], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P3_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 246.0, "profit_loss": 4380, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `698cf721c8000ca0`／Learning State `f568a56ee386`</sub>
