# 2026-12-06 SAG_03 詳細反省（自動・実購入なし）

- 公式着順：9-10-2-11-3（上位3頭 [9, 10, 2]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 4；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 1600／返還 0／払戻 1950／損益 350／PFS 121.9%
- 参照：{"revision": "SAG_03.r2", "ticket_sha256": "393be3965c47a6c2104876dc328ae740f5a47ba5f2cd0f3267e8a435954bc679", "frozen_at": "2026-12-06T15:40:12.183701+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 4；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 1370／損益 -4630／PFS 22.8%
- 参照：{"final_receipt_sha256": "bb773522270919d5bef32f5e8c7dbe0805562bbe026f27c68d92c888750a49c0", "result_receipt_sha256": "6b04be4f2125f7d73c3eeb4ffbca16396568349a826953c8cffb73fc7c5706d8", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "afaacd2f224535fdb767cee807024d1001905454eb6d641693e6bbaedf31528a", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 1370, "pfs": 9.5}, "effective_revision": "REVISION_1", "source_at": "2026-12-06T06:43:14.508935+00:00", "source_receipt_sha256": "6cfbdcaf5eeb95bed33885b754fee4cb8fc63d6b98967db988949e578bde94cf", "signed_final_at": "2026-12-06T06:43:29.089072+00:00", "delivered_ticket_sha256": "c2ba27d77ff71066e301b0658dd03a0f52b709870826c65e293f342ade612524", "settled_ticket_sha256": "bb773522270919d5bef32f5e8c7dbe0805562bbe026f27c68d92c888750a49c0"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 2, "T3I-L": 3, "HPI-L": 3}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（イントゥゴールデン）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [9, 10, 2], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED", |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": false, "ordered_exact_ticket_cov |
| CAPITAL | ISSUE | {"pfs": 22.8, "profit_loss": -4630, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 22.8, "tickets": 60, "payout": 1370} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `230534af205792ba`／Learning State `364b6ae8c641`</sub>
