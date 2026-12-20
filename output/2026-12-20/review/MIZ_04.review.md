# 2026-12-20 MIZ_04 詳細反省（自動・実購入なし）

- 公式着順：2-3-6-12-11（上位3頭 [2, 3, 6]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**PREDICTION_ROLE_W**
- 正しく判断できた項目：third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 2／2着 4／3着 7；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "MIZ_04.r2", "ticket_sha256": "0721c30b37a6e77458e9c5a5992f2981d4a2b5e7a4bdc361ec14ce18c9b1e329", "frozen_at": "2026-12-20T11:43:55.704056+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 4／2着 7／3着 1；W False・P2 False・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 8390／損益 2390／PFS 139.8%
- 参照：{"final_receipt_sha256": "ec685732fbedcd458bee33b5c3dccd641fa31f3defafcad7346a83c22e69ee5f", "result_receipt_sha256": "5ec559d22b7564e0ae96330ea890b3e4ffd45ce19ff1b062c0989754e38d706f", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "ce6580e167071990e550477203d2436b63a6c610da0b47f056a923038990bc9d", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 0, "pfs": 0.0}, "effective_revision": "REVISION_2", "source_at": "2026-12-20T03:17:09.241198+00:00", "source_receipt_sha256": "60ad86303574d11de74aa001890c65c7235b5e4e48dfa854dab10a61ed8be7e5", "signed_final_at": "2026-12-20T03:17:23.733075+00:00", "delivered_ticket_sha256": "f647c9443fdaefa48b2c23f8fa7b521ba7a536bd87169ca8983c5234878cd782", "settled_ticket_sha256": "ec685732fbedcd458bee33b5c3dccd641fa31f3defafcad7346a83c22e69ee5f"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 2, "SRI-L": 4, "T3I-L": 11, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | ISSUE | {"winner_pre_rank": 4, "second_pre_rank": 7, "third_pre_rank": 1, "winner_in_W": false, "second_in_P2": false, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [2, 3, 6], "rescues": ["WINNER_ROLE_RESCUE", "P2_ROLE_RESCUE", "ORDERED_P |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "TRIFECTA_ONLY", "exacta_ticket |
| CAPITAL | OK | {"pfs": 139.8, "profit_loss": 2390, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | {"winner_pre_rank": 4, "alternative_signals_that_had_winner_top": ["F3S-L ranked the winner #1", "HPI-L ranked the winne | over >=30 forward races at this venue/band the alternative signal top-1 does not | shadow-score the alternative signal vs current W on every forward race (frozen p | W-capture rate, PFS |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `5ce0e67bb4c9ee6a`／Learning State `afbd8a77759f`</sub>
