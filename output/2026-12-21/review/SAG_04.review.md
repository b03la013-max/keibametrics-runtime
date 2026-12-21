# 2026-12-21 SAG_04 詳細反省（自動・実購入なし）

- 公式着順：5-8-3-1-6（上位3頭 [5, 8, 3]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 3／2着 2／3着 6；W False・P2 True・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 900／返還 0／払戻 0／損益 -900／PFS 0.0%
- 参照：{"revision": "SAG_04.r2", "ticket_sha256": "fa58d8e1014837191e9f9b6220dabb44e598db2805ab8c609fdeeccb27eb85d5", "frozen_at": "2026-12-21T15:45:44.615515+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 6／3着 4；W True・P2 True・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 True；Pair条件付き3着 True
- 投資 6000／返還 0／払戻 13700／損益 7700／PFS 228.3%
- 参照：{"final_receipt_sha256": "28b15433960454ceac49f85f7b5135a0b375942665181a20bac4f32f06fa552d", "result_receipt_sha256": "a2a0147a1509dbcfd3f442f833dc63129d4841d909fccb82f0e3f7801661a826", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "a7457e5ed159b9d2e6d07f4dd89a008572ccd6f84586ed51331b39b82168b238", "signed_final_ticket_count": 144, "signed_final_total_investment": 14400, "signed_final_settlement": {"invest": 14400, "refund": 0, "effective_invest": 14400, "payout": 13700, "pfs": 95.1}, "effective_revision": "REVISION_2", "source_at": "2026-12-21T07:16:21.811752+00:00", "source_receipt_sha256": "fec54b864f16c416e40834888ee0b9f0ddec5c97d46c3a832664dde52a4e3122", "signed_final_at": "2026-12-21T07:16:34.882619+00:00", "delivered_ticket_sha256": "b20fcfe8161b2d653c26d765cc74c1ee14d556580c024ccc51168ab3a10c9f57", "settled_ticket_sha256": "28b15433960454ceac49f85f7b5135a0b375942665181a20bac4f32f06fa552d"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 2, "TPI-L": 2, "SRI-L": 1, "T3I-L": 2, "HPI-L": 3}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 6, "third_pre_rank": 4, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [5, 8, 3], "rescues": [], "supports": ["P3_ROLE_CONFIRMED"], "misses": [" |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | OK | {"pfs": 228.3, "profit_loss": 7700, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": true, "tickets": 60} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `8defac4ee35a3c4f`／Learning State `c3e73a185d98`</sub>
