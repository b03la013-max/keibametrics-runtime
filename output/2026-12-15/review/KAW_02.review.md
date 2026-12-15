# 2026-12-15 KAW_02 詳細反省（自動・実購入なし）

- 公式着順：4-3-5-1-2（上位3頭 [4, 3, 5]）
- 距離帯：MILE(1301-1700)／第一実質失敗：**NONE**
- 正しく判断できた項目：winner_in_W, second_in_P2, third_in_P3, winner_is_ticket_head, head_local_p2, payout_positive, pfs_at_least_100

## PAPER

- 1着の事前順位 5／2着 4／3着 3；W False・P2 False・P3 True
- Top3捕捉 1／Top4捕捉 2；Head-local P2 None；Pair条件付き3着 None
- 投資 700／返還 0／払戻 0／損益 -700／PFS 0.0%
- 参照：{"revision": "KAW_02.r2", "ticket_sha256": "d28776b5c117acbc219d2f50b7ab6babfbf4a310d934b1422bf742a22eef5cb2", "frozen_at": "2026-12-15T14:52:22.421630+09:00"}

## FORMAL_RECOMMENDATION

- 1着の事前順位 3／2着 4／3着 2；W True・P2 True・P3 True
- Top3捕捉 2／Top4捕捉 3；Head-local P2 True；Pair条件付き3着 False
- 投資 3000／返還 0／払戻 5650／損益 2650／PFS 188.3%
- 参照：{"final_receipt_sha256": "75104cfdc143cf8d150d23da40e71526ba9e62765f29bfad1ef3b7f08f3a9a29", "result_receipt_sha256": "13841ff2c75a5660e1de09a65ab4587833ad8f45cbad6f0d8a4f49679e3df46b", "result_receipt_verified": true, "krs_input_mode": "FORMAL_NUMERICAL", "authority": "KM-FAMILY-CURRENT-AUTHORITY-20261213-R56", "prediction_consumer": "KM-LOCAL-NUMERICAL-PREDICTION-CONSUMER-v1.0-20261116", "local_ticket_cap_sha256": "857450aedbdf589af62bc61d0a0a07c6a6285fd5f58ba5a365683b9881a8830b", "signed_final_ticket_count": 75, "signed_final_total_investment": 7500, "signed_final_settlement": {"invest": 7500, "refund": 0, "effective_invest": 7500, "payout": 26440, "pfs": 352.5}, "effective_revision": "REVISION_1", "source_at": "2026-12-15T05:54:09.348540+00:00", "source_receipt_sha256": "b8a86c30a68033e2e085ffa7d723f4ab84b84cd856de16835ed77a3606d74275", "signed_final_at": "2026-12-15T05:54:18.792298+00:00", "delivered_ticket_sha256": "039f0734d3c0df73241af7060ba531820e8deb6d6b91c2494b754ccfc653c871", "settled_ticket_sha256": "75104cfdc143cf8d150d23da40e71526ba9e62765f29bfad1ef3b7f08f3a9a29"}

## 工程別

| 工程 | 状態 | 根拠 |
|---|---|---|
| SOURCE | OK | "Signed SOURCE frozen before cutoff; runner universe matched" |
| INDEX | OBSERVED | {"winner_rank_by_index": {"F3S-L": 5, "TPI-L": 5, "SRI-L": 4, "T3I-L": 5, "HPI-L": 6}, "ruled_neutral_share": 0.0} |
| DAY_STATE | UNKNOWN | "body weight / paddock / track-bias effect not measured in the frozen artifacts" |
| PACE | UNKNOWN | {"paper_pace_view": "ハイペース想定（逃げ候補4頭）", "note": "actual running positions not in the stored result; cannot confirm"} |
| ROLE | OK | {"winner_pre_rank": 3, "second_pre_rank": 4, "third_pre_rank": 2, "winner_in_W": true, "second_in_P2": true, "third_in_P3": true} |
| KRS | OBSERVED | {"pre_result_utility_class": "MATERIAL-AUDIT-DELTA", "post_result_evaluation": {"actual_top3": [4, 3, 5], "rescues": [], "supports": ["P3_ROLE_CONFIRMED"], "misses": ["WINNER_ROLE_ |
| TICKET | OK | {"head_local_p2": true, "pair_conditioned_third": false, "trio_set_covered": false, "ordered_pair_ticket_coverage": true, "ordered_pair_coverage_via": "EXACTA", "exacta_ticket_hit" |
| CAPITAL | OK | {"pfs": 188.3, "profit_loss": 2650, "hit_but_loss": false, "hit_but_loss_runtime_full_mec": false, "tickets": 30} |

## 改善提案（PROPOSED・自動採用なし）

| ID | 区分 | 根拠 | 反証条件 | 次のForward OOS | 指標 |
|---|---|---|---|---|---|
| P2:CALIBRATION_BACKLOG | P2 | "calibration status UNCALIBRATED" | n/a until >=100 runners and >=20 target events per stratum (較正・検証運用条項 第12条) | accumulate frozen predictions + results per venue/distance band; Brier/ECE once  | Brier score, ECE, capture |

<sub>review sha256 `6f2ac401b2409e4c`／Learning State `ea37e719bad1`</sub>
