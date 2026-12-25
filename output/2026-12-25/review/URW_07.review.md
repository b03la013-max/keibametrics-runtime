# 2026-12-25 URW_07 詳細反省（自動・実購入なし）

- 公式着順：1-11-2-7-12（上位3頭 [1, 11, 2]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 6／3着 5；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 240／損益 -460／PFS 34.3%
- 参照：{"revision": "URW_07.r2", "ticket_sha256": "abd932bd635806bc7f56f52f342d9b7fbd980de676ae265011a8dfcbd28de316", "frozen_at": "2026-12-25T14:32:24.177558+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 7；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 470／損益 -2530／PFS 15.7%
- 参照：{"final_receipt_sha256": "2497f1b3df855db057134c750ff5d6e91a8971c88ebfef22632ec00d65cad554", "result_receipt_sha256": "d25c35371e0bc5c1a0da0650f119f8ca2bdaac0e9c654a8c87ed623965b4c761", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "015feab112e3ef3dec1b0e311bdfc6687b8251b1d99bf607fdd562372898245c", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 1200, "effective_invest": 14400, "payout": 9410, "pfs": 65.3}, "effective_revision": "REVISION_1", "source_at": "2026-12-25T05:37:29.168856+00:00", "source_receipt_sha256": "fe655cc1b49df606a9f7e9dfe070d4b70ef64a3df908fd004ed3cfb99b1fa3ab", "signed_final_at": "2026-12-25T05:37:42.792439+00:00", "delivered_ticket_sha256": "2d68ec8837ec1482d5b1b2faf075a34ac998a2fa1cf201469c42f0c4b0e562e3", "settled_ticket_sha256": "2497f1b3df855db057134c750ff5d6e91a8971c88ebfef22632ec00d65cad554", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | ISSUE | "non-starters after freeze [3]" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 2, "SRI-L": 1, "T3I-L": 2, "HPI-L": 3}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [1, 11, 2], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 15.7, "profit_loss": -2530, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 15.7, "tickets": 30, "payout": 470} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `a54a9fbc8b6a14b6`／Learning State `756285b38bb6`</sub>
