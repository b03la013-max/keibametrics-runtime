# 2026-12-17 KSM_04 詳細反省（自動・実購入なし）

- 公式着順：2-5-6-8-4（上位3頭 [2, 5, 6]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**TICKET_SELECTION**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head

## PAPER

- 1着の事前順位 3／2着 6／3着 5；W False・P2 False・P3 False
- Top3捕捉 1／Top4捕捉 1；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KSM_04.r2", "ticket_sha256": "f3eed18568e88112dc424a18a32b2e0a18982d1932e09f9be327ad64d8682be8", "frozen_at": "2026-12-17T11:48:51.708574+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 5／3着 1；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 2；Head-local P2 False；Pair条件付き3着 None
- 投資 3000／返還 0／払戻 0／損益 -3000／PFS 0.0%
- 参照：{"final_receipt_sha256": "c1d989bddb52b582aabd20f00bf1681735244af83aec917960a9385d3e27a4e6", "result_receipt_sha256": "b3da0b61ca9f88669f52ff4c7c683146cecb2f82c6fa79989eec529323d28496", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "c084c9e0271babcb20528800e1637ff3e7810c45b013ee1befe67d8d3b6a5a9a", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 54370, "pfs": 453.1}, "effective_revision": "REVISION_2", "source_at": "2026-12-17T03:25:08.425315+00:00", "source_receipt_sha256": "8fd6e249d517e0213ef164e1d134bbc74e0bf5fe614d967c72974bfeb2e0b357", "signed_final_at": "2026-12-17T03:25:23.344449+00:00", "delivered_ticket_sha256": "edeae2106bb83f477687559bcf5fa4c1495c5509c5c9a3ee42a51bd01556d4cb", "settled_ticket_sha256": "c1d989bddb52b582aabd20f00bf1681735244af83aec917960a9385d3e27a4e6"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 3, "SRI-L": 1, "T3I-L": 6, "HPI-L": 9}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補3頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 5, "third_pre_rank": 1, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-ACTIONABLE-SHADOW-DELTA", "post_result_evaluation": {"actual_top3": [2, 5, 6], "rescues": [], "supports": ["P3_ROLE_CONFIRMED"], "misses": [" |
| TICKET | ISSUE | {"head_local_p2": false, "pair_conditioned_third": null, "trio_set_covered": false, "ordered_pair_ticket_coverage": false, "ordered_pair_coverage_via": null, "exacta_ticket_hit": f |
| CAPITAL | ISSUE | {"pfs": 0.0, "profit_loss": -3000, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | {"status": "PASS", "ordered_pair_ticket_coverage": true, "top3_set_ticket_coverage": true, "ordered_exact_ticket_coverag | >=30 races: MEC ordered-pair coverage already complete when roles hit | audit MEC coverage on frozen FINALs where W/P2 hit | ordered-pair conversion rate |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `159886290146e172`／Learning State `01268a5d2b08`</sub>
