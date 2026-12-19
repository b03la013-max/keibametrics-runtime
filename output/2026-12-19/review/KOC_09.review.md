# 2026-12-19 KOC_09 詳細反省（自動・実購入なし）

- 公式着順：8-1-10-6-2（上位3頭 [8, 1, 10]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 2／2着 3／3着 1；W False・P2 False・P3 False
- Top3捕捉 3／Top4捕捉 3；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 430／損益 -270／PFS 61.4%
- 参照：{"revision": "KOC_09.r2", "ticket_sha256": "22123605b8bc8085f84e0d7c868ca3c49bc704698e14fbcee3e80d9bf242d830", "frozen_at": "2026-12-19T18:37:32.635445+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 4／3着 1；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 4360／損益 -1640／PFS 72.7%
- 参照：{"final_receipt_sha256": "683699f11318c1f293bcc8e742481267b5da08b7650802c459a69790b2b2e008", "result_receipt_sha256": "a7377b6224e1db63fd47817088e3babc8dd86cdfe382e42ccc30a69304cdb908", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "03f27d7737145be58ec040445d38ad46bb6f6106df1359f1820ddb0d19c17b66", "signed_final_ticket_count": 132, "signed_final_total_investment": 13200, "signed_final_settlement": {"invest": 13200, "refund": 0, "effective_invest": 13200, "payout": 4360, "pfs": 33.0}, "effective_revision": "REVISION_1", "source_at": "2026-12-19T09:50:59.526811+00:00", "source_receipt_sha256": "6424082e3a5890806a1a5edc03b750acfcbb7b138056eccb6ff1e02cf8d19507", "signed_final_at": "2026-12-19T09:51:11.629131+00:00", "delivered_ticket_sha256": "1d565aff9f0dc1e0e81009dc05ebb02e2b1d05d0f55262b544897d9649ab2290", "settled_ticket_sha256": "683699f11318c1f293bcc8e742481267b5da08b7650802c459a69790b2b2e008"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 1, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（レヴロード）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 4, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [8, 1, 10], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED", |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 72.7, "profit_loss": -1640, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 72.7, "tickets": 60, "payout": 4360} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `ee853a265cf274a0`／Learning State `b1d606925b66`</sub>
