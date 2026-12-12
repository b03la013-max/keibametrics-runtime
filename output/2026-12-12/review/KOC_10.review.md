# 2026-12-12 KOC_10 詳細反省（自動・実購入なし）

- 公式着順：8-9-4-1-3（上位3頭 [8, 9, 4]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 2／2着 1／3着 10；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 540／損益 -160／PFS 77.1%
- 参照：{"revision": "KOC_10.r2", "ticket_sha256": "cd6cdbd12872bdf1b3515bec1dfd255a61f803cd8a969521db53e76a97cf35f7", "frozen_at": "2026-12-12T19:00:08.391507+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 2／2着 1／3着 7；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 5030／損益 2030／PFS 167.7%
- 参照：{"final_receipt_sha256": "8a00881099bd6e3b1c3e1fac782127d004f1e7a00545aee9c43b11f7ec0dfca1", "result_receipt_sha256": "006b0041bb2a27376173cdcbea857bef1dabac15e3c4b43a337dab93d0c40a36", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261124-R55", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "d8fcb58cdaf5915308e6bfae7d70cf17e2c25fedee4773d6601b166be8687908", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 71310, "pfs": 495.2}, "effective_revision": "REVISION_1", "source_at": "2026-12-12T10:02:33.709419+00:00", "source_receipt_sha256": "cb354ff27a208755f05998dead507531ba9a57fd51b63ff4af18a8170ec21114", "signed_final_at": "2026-12-12T10:02:49.090272+00:00", "delivered_ticket_sha256": "e21b1d1693dc86f7cd2cb9ce3775ff9eab0c9b03ed8dd14f38c61f36b32c18d8", "settled_ticket_sha256": "8a00881099bd6e3b1c3e1fac782127d004f1e7a00545aee9c43b11f7ec0dfca1"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 2, "T3I-L": 2, "HPI-L": 8}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補0頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 2, "second_pre_rank": 1, "third_pre_rank": 7, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [8, 9, 4], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | OK | {"pfs": 167.7, "profit_loss": 2030, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `cda0f8f1bd292bde`／Learning State `1cbfaa5398b4`</sub>
