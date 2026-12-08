# 2026-12-08 KNZ_07 詳細反省（自動・実購入なし）

- 公式着順：6-7-9-8-5（上位3頭 [6, 7, 9]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 3／3着 2；W True・P2 False・P3 False
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 340／損益 -360／PFS 48.6%
- 参照：{"revision": "KNZ_07.r2", "ticket_sha256": "50c04442b6e7455c16c2198416b6aa710210d50631df30df95dce20563a72c61", "frozen_at": "2026-12-08T17:27:55.222097+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 4460／損益 -1540／PFS 74.3%
- 参照：{"final_receipt_sha256": "906e33b9fa73dcf77dc1a6ebaff9a21f6f0439c635499519c10e890211e557cb", "result_receipt_sha256": "17947532fab55ebaddc246c6ea345690856498901dae981035d07d533527c851", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "92e480aa1dd7ecfee9bc55ba6d98345296ac54eadb904d91fb3bc86f6a4f4344", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 4460, "pfs": 37.2}, "effective_revision": "REVISION_1", "source_at": "2026-12-08T08:30:02.075384+00:00", "source_receipt_sha256": "145b9fbf4cfe5c706e308a4d4c9efb930a03145b89de7f966ae79f433db78494", "signed_final_at": "2026-12-08T08:30:13.617326+00:00", "delivered_ticket_sha256": "aff701f31296174a71da423e663dc0d08ce882c0e937e78eb448c5d82f123240", "settled_ticket_sha256": "906e33b9fa73dcf77dc1a6ebaff9a21f6f0439c635499519c10e890211e557cb"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 2, "HPI-L": 1}, "ruled_neutral_share": 0.073} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ダイヒョウカーク）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [6, 7, 9], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | ISSUE | {"pfs": 74.3, "profit_loss": -1540, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 74.3, "tickets": 60, "payout": 4460} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `814c0e43e432e9ee`／Learning State `a159a7bae8fd`</sub>
