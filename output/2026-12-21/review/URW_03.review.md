# 2026-12-21 URW_03 詳細反省（自動・実購入なし）

- 公式着順：12-10-11-2-7（上位3頭 [12, 10, 11]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 6；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 2520／損益 1820／PFS 360.0%
- 参照：{"revision": "URW_03.r2", "ticket_sha256": "8f93472905110eb0a8aa195e579340bc06fc5678fcc91623f48a42519cfe17ab", "frozen_at": "2026-12-21T12:36:33.782950+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 4／3着 5；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 5830／損益 -170／PFS 97.2%
- 参照：{"final_receipt_sha256": "030ad9bcdf0389fdbf6198274a045e5f00a974b19601e5faf73f7d14fe33e1b3", "result_receipt_sha256": "6e065f01d681d669b9e4ed6d21f347ef14cf5afe02be7df446218b01e2e578fa", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "eff8bf83bc4de17831c64fc13ccfda47179d8a34f32b2f2d03abc01fed316e1c", "signed_final_ticket_count": 156, "signed_final_total_investment": 15600, "signed_final_settlement": {"invest": 15600, "refund": 0, "effective_invest": 15600, "payout": 5830, "pfs": 37.4}, "effective_revision": "REVISION_1", "source_at": "2026-12-21T03:39:43.889662+00:00", "source_receipt_sha256": "3429019e1b9006d2591adf215e7d012aa95a1a941f4354fae7417848edab0871", "signed_final_at": "2026-12-21T03:39:58.267756+00:00", "delivered_ticket_sha256": "e60cd9e2bafc62f469d88f786934893d1799db7d8454e8a5e4352486afc97f5c", "settled_ticket_sha256": "030ad9bcdf0389fdbf6198274a045e5f00a974b19601e5faf73f7d14fe33e1b3"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 2, "T3I-L": 1, "HPI-L": 1}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補7頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 4, "third_pre_rank": 5, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [12, 10, 11], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "ORDER |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 97.2, "profit_loss": -170, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 97.2, "tickets": 60, "payout": 5830} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `242d152f4556f259`／Learning State `e33cb7dac8f2`</sub>
