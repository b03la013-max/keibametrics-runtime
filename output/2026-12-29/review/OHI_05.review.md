# 2026-12-29 OHI_05 詳細反省（自動・実購入なし）

- 公式着順：6-10-5-1-2（上位3頭 [6, 10, 5]）
- 距離帯：SPRINT(<=1300)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive

## PAPER

- 1着の事前順位 1／2着 2／3着 8；W True・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 160／損益 -540／PFS 22.9%
- 参照：{"revision": "OHI_05.r2", "ticket_sha256": "fb13f5ec63bed044957936bfe0c7b8a6e16b5ab0a9b458eca7ecdd8b6f43fbb3", "frozen_at": "2026-12-29T12:28:09.076073+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 2／3着 10；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 False
- 投資 6000／返還 0／払戻 640／損益 -5360／PFS 10.7%
- 参照：{"final_receipt_sha256": "ae552cd1de60bc8782a9481f16a1cb8a3b55ea11c338181763fd00a7128a9fc5", "result_receipt_sha256": "251154a2584598671f324ccb9774e384e76e9235ee72190151e1a3a9f4efea6c", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "fecefb7798b84f36bd5271761983782489f5fc6646675ea882c0c7ddc3a8467a", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 3190, "pfs": 22.2}, "effective_revision": "REVISION_1", "source_at": "2026-12-29T03:34:13.577105+00:00", "source_receipt_sha256": "da5f462ad7a4fc9f8c05581a005205d2fa60f65e91925309b18de4da1657f2bd", "signed_final_at": "2026-12-29T03:34:24.357469+00:00", "delivered_ticket_sha256": "37945c492b2e4265a99045b482e5ecfe80f2831f6a173be184d67e8f064d2e8c", "settled_ticket_sha256": "ae552cd1de60bc8782a9481f16a1cb8a3b55ea11c338181763fd00a7128a9fc5", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 2, "HPI-L": 1}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "逃げ候補2頭・平均ペース", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 2, "third_pre_rank": 10, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [6, 10, 5], "rescues": ["PAIR_THIRD_RESCUE"], "supports": ["WINNER_ROLE_C |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | ISSUE | {"pfs": 10.7, "profit_loss": -5360, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 10.7, "tickets": 60, "payout": 640} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `e4f025f1d313c431`／Learning State `7ac45f6d95e1`</sub>
