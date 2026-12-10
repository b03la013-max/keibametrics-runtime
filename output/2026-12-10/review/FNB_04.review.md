# 2026-12-10 FNB_04 詳細反省（自動・実購入なし）

- 公式着順：8-4-9-2-6（上位3頭 [8, 4, 9]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 2／2着 7／3着 4；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 900／返還 0／払戻 0／損益 -900／PFS 0.0%
- 参照：{"revision": "FNB_04.r2", "ticket_sha256": "11c8b4fadfc969410706d1b4ef43f952e194a2ca39bd5654b3bc8939f680c8aa", "frozen_at": "2026-12-10T15:36:24.545658+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 3／3着 6；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 1860／損益 -1140／PFS 62.0%
- 参照：{"final_receipt_sha256": "b7b1941866310f2d7f5a30d8a91f6d6b80ee25acfc3f4c62d021f7635b5abce0", "result_receipt_sha256": "66cf931164f6df323339db2addb16951ff732c8151bbace9a9cd73b40f86ce8c", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "0566e97c5f247b68e44608174be20e40a23abf4af2420b7599701d5d85978b7d", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 8670, "pfs": 55.6}, "effective_revision": "REVISION_1", "source_at": "2026-12-10T06:37:56.370308+00:00", "source_receipt_sha256": "967e6cb0b5fd675fd5ff614d5f613b9ec7b8c38bb5cdb733cbf85e6f435dd59c", "signed_final_at": "2026-12-10T06:38:09.143073+00:00", "delivered_ticket_sha256": "38363e493e2c7615e5c8e4124d6fa36f555d8947ffcf35fb4466c4fc77b2d1d5", "settled_ticket_sha256": "b7b1941866310f2d7f5a30d8a91f6d6b80ee25acfc3f4c62d021f7635b5abce0"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 3, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [8, 4, 9], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 62.0, "profit_loss": -1140, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 62.0, "tickets": 30, "payout": 1860} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `657d7c371cbdc9e6`／Learning State `c6fa3c99bbc9`</sub>
