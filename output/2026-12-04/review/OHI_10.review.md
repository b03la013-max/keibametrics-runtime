# 2026-12-04 OHI_10 詳細反省（自動・実購入なし）

- 公式着順：10-11-9-1-16（上位3頭 [10, 11, 9]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 3；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 800／返還 0／払戻 1080／損益 280／PFS 135.0%
- 参照：{"revision": "OHI_10.r2", "ticket_sha256": "2804ff442d77d640686cfb08abb55fd60de772b9bd9e88eb97525fd321bafc70", "frozen_at": "2026-12-04T18:45:17.429049+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 7；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 1720／損益 -4280／PFS 28.7%
- 参照：{"final_receipt_sha256": "6c0d6f19e1b8c16d7ada89bde0e40771c7799bca5001e1dd6ec2693bbd75ece4", "result_receipt_sha256": "03c2108e5ba153f696b1351aa4604242f1b94b94ec0c6886a19b2758f5c889ed", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "1d0b4c8d50e59b6cd1b64c374bca2db913b447cb1796d0f263bb709c41285e48", "signed_final_ticket_count": 204, "signed_final_total_investment": 20400, "signed_final_settlement": {"invest": 20400, "refund": 0, "effective_invest": 20400, "payout": 1720, "pfs": 8.4}, "effective_revision": "REVISION_2", "source_at": "2026-12-04T10:21:11.270808+00:00", "source_receipt_sha256": "d9a4cb29a333c46972176c18060c2c08ed2f99677a3cc46b48c2f28d0721f322", "signed_final_at": "2026-12-04T10:21:26.565965+00:00", "delivered_ticket_sha256": "11dce7ad6bf1bd61db02497af9345231f2cdbcde46b860173be736e2ac6ced29", "settled_ticket_sha256": "6c0d6f19e1b8c16d7ada89bde0e40771c7799bca5001e1dd6ec2693bbd75ece4"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 3, "HPI-L": 2}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補5頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [10, 11, 9], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROL |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | ISSUE | {"pfs": 28.7, "profit_loss": -4280, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 28.7, "tickets": 60, "payout": 1720} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `17cb1f166468993a`／Learning State `a12df1a535b3`</sub>
