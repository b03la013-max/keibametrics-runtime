# 2026-12-24 OHI_03 詳細反省（自動・実購入なし）

- 公式着順：3-8-7-4-1（上位3頭 [3, 8, 7]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**TICKET_SELECTION**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head

## PAPER

- 1着の事前順位 1／2着 5／3着 2；W True・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 470／損益 -230／PFS 67.1%
- 参照：{"revision": "OHI_03.r2", "ticket_sha256": "d0c1d01cb7552576a9e4096be3e6dba45962fbb60656a9781711b3d9c83561b8", "frozen_at": "2026-12-24T15:21:19.940022+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 6／3着 2；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 False；Pair条件付き3着 None
- 投資 3000／返還 0／払戻 0／損益 -3000／PFS 0.0%
- 参照：{"final_receipt_sha256": "f2ae41c7bd10dfb1b4ef741a849e46a98aac58157a49b1832839e0b015213d5c", "result_receipt_sha256": "bdb9adebd87cc111ace113b93094ee1217249183a1d01fcef7d2dd47d0065bbd", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "7331bcf8379f12ee0bd33372019ba5caa624c77af7c6f01fa086cd0e908700e8", "signed_final_ticket_count": 105, "signed_final_total_investment": 10500, "signed_final_settlement": {"invest": 10500, "refund": 0, "effective_invest": 10500, "payout": 3000, "pfs": 28.6}, "effective_revision": "REVISION_1", "source_at": "2026-12-24T06:22:28.181081+00:00", "source_receipt_sha256": "6cbc56cbfb318306780f0d0238c2622b15d43294d4ce4021cc2bdfae308a24ac", "signed_final_at": "2026-12-24T06:22:40.183369+00:00", "delivered_ticket_sha256": "f76d9a9b0172d105f6d36340492fac2926a3bdd22779156e8ffbeb63c9ee35f2", "settled_ticket_sha256": "f2ae41c7bd10dfb1b4ef741a849e46a98aac58157a49b1832839e0b015213d5c", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 6, "TPI-L": 5, "SRI-L": 5, "T3I-L": 6, "HPI-L": 6}, "ruled_neutral_share": 0.241} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ウイルジョージ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 6, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [3, 8, 7], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_ |
| TICKET | ISSUE | {"head_local_p2": false, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": f |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -3000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | {"status": "PASS", "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": true, "ordered_exact_ticket_coverag | >=30 races: MEC ordered-pair coverage already complete when roles hit | audit MEC coverage on frozen FINALs where W/P2 hit | ordered-pair conversion rate |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | {"ruled_neutral_share": 0.241} | ruled-neutral share falls below 15% without source changes | per-venue observation rate in forward_summary | CALCULATED share |

<sub>review sha256 `90c8016a3fbfeec6`／Learning State `57da4d1b3439`</sub>
