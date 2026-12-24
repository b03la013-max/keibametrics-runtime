# 2026-12-24 NGY_06 詳細反省（自動・実購入なし）

- 公式着順：9-4-5-7-1（上位3頭 [9, 4, 5]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**CAPITAL_EFFICIENCY**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, pair_conditioned_third, trio_set_covered, payout_positive

## PAPER

- 1着の事前順位 2／2着 6／3着 1；W False・P2 False・P3 False
- Top3捕捉 2／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 True
- 投資 700／返還 0／払戻 390／損益 -310／PFS 55.7%
- 参照：{"revision": "NGY_06.r2", "ticket_sha256": "07f17c832603f62c46fd72b5e19973a665e57612aa0a11d91944071a4bcda58b", "frozen_at": "2026-12-24T16:25:07.564689+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 1／2着 3／3着 2；W True・P2 True・P3 True
- Top3捕捉 3／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 True
- 投資 3000／返還 0／払戻 1350／損益 -1650／PFS 45.0%
- 参照：{"final_receipt_sha256": "9f237b9e851356ece23be1f10b9214c101fb59963ded27995f69d5d92c693b6e", "result_receipt_sha256": "dee6e9a87f64a8b1843cdd79a124ad32bc8c428b4c5c0a90ded2af1d53483867", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "6c7065776aad234f352b8069093189d545fe3f7bb39d7b292b156666cbb83be3", "signed_final_ticket_count": 120, "signed_final_total_investment": 12000, "signed_final_settlement": {"invest": 12000, "refund": 0, "effective_invest": 12000, "payout": 1350, "pfs": 11.2}, "effective_revision": "REVISION_1", "source_at": "2026-12-24T07:27:16.268208+00:00", "source_receipt_sha256": "ba2f53a814d0067ec074064ed280cb3d246d1d85960cbbb08c622ec8a58fab96", "signed_final_at": "2026-12-24T07:27:28.156136+00:00", "delivered_ticket_sha256": "cd1683f578fc0eaa529c8c300d9c7407b7edad2529007df4ed42e5e94caebe69", "settled_ticket_sha256": "9f237b9e851356ece23be1f10b9214c101fb59963ded27995f69d5d92c693b6e", "settled_ticket_sha256_scope": "SIGNED_FULL_MEC_RECEIPT"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 1, "TPI-L": 1, "SRI-L": 1, "T3I-L": 1, "HPI-L": 2}, "ruled_neutral_share": 0.069} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "単騎逃げ濃厚（ジーティーネージュ）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 1, "second_pre_rank": 3, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [9, 4, 5], "rescues": [], "supports": ["WINNER_ROLE_CONFIRMED", "P2_ROLE_CONFIRMED",  |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": true, "trio_set_covered": true, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit":  |
| CAPITAL | ISSUE | {"pfs": 45.0, "profit_loss": -1650, "hit_but_loss": true, "hit_but_loss_runtime_full_mec": true, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | {"pfs": 45.0, "tickets": 30, "payout": 1350} | >=30 hit races: ticket-count reduction would also remove the hit | counterfactual MEC compression on frozen settled arms (no reselection) | PFS on hit races |
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `c0cebb9fc160f3b4`／Learning State `ace4344cec3b`</sub>
