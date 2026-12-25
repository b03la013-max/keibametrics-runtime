# 2026-12-25 URW_09 詳細反省（自動・実購入なし）

- 公式着順：6-10-13-4-3（上位3頭 [6, 10, 13]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 4／3着 5；W True・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "URW_09.r2", "ticket_sha256": "e4435e76fd1ba6a1f4ae101b027ddc301c9c0674b72c7991e09f9f8c9f200cc0", "frozen_at": "2026-12-25T15:42:07.501845+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 5／3着 6；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 1；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 300／損益 -2700／PFS 10.0%
- 参照：{"final_receipt_sha256": "9a13c3e6e50dbb61f7ac5a773f3d5ac5472fa5068425f369bcc341657f5c43d2", "result_receipt_sha256": "b1ad7d61ba52e03b11cb88f890c4461b78f31782738da58f7aa16f023cdad650", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "5e93aafe663ac7ece9dd00245a015ff6069d0bf6f9f4b285a9d307338615199b", "signed_final_ticket_count": 168, "signed_final_total_investment": 16800, "signed_final_settlement": {"invest": 16800, "refund": 0, "effective_invest": 16800, "payout": 4330, "pfs": 25.8}, "effective_revision": "REVISION_1", "source_at": "2026-12-25T06:46:17.860720+00:00", "source_receipt_sha256": "d8bec1eae0c73b9edbfff940941a8a387c5682178e14dbd255780f9b0037b541", "signed_final_at": "2026-12-25T06:46:32.544318+00:00", "delivered_ticket_sha256": "ea437b7ef443cc00892aac4971d3bb6d2b28e0b61bd358f27eff636e266fb5e6", "settled_ticket_sha256": "9a13c3e6e50dbb61f7ac5a773f3d5ac5472fa5068425f369bcc341657f5c43d2", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 4, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補5頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 5, "third_pre_rank": 6, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [6, 10, 13], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROL |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 10.0, "profit_loss": -2700, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 10.0, "tickets": 30, "payout": 300} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `0313755107053041`／Learning State `f475b7d84aab`</sub>
