# 引き継ぎ：国際版 KMI → 中央版「欠損指数の扱い」（2026-12-07）

出典：KMI INT-C v1.1（Project 文書 `claude/KMI_INT-C_v1.1_換算信頼性条件と中央版欠損処理課題_20261207.md` §5）。Owner 上濵さん 2026-12-07 12:19「国際版からの引き継ぎです」。
状態：DONE（2026-12-07 平日の改善実装。PR #PRNUM、事前登録 `profiles/KM_JRA_FORWARD_OOS_PREREG_20261212_MISSING.json`、記録 `runtime/analysis/jra_missing_index_forward_oos.py` → `runtime/jra_missing_index_forward_oos/`、2026-12-12 の開催から。週報 `docs/reviews/JRA_WEEKDAY_IMPROVEMENT_20261207.md`）

## 確認した事実（コード）
- 情報不足の基礎指数は `value = 50 + (raw − 50) × DCR`（`runtime/jra_evidence_to_base_production.py`、`information_status: INFORMATION_INSUFFICIENT_DCR_ART3`、`adjustments[].raw_value` に縮小前の値が残る）。
- `runtime/jra_index_provenance_builder.py` の弱点ペナルティ `weak = 0.40×max(0, 60−l1) + 0.20×max(0, 65−l2)`（主要指数の低い2つ）が TPI から引かれる。50に縮められた指数もこの「低い値」に入るため、情報不足の馬は能力不足でなくても減点される（例：2つとも50なら 0.4×10＋0.2×15＝7点）。

## 測定（2026-12-07、精算済み 468R・6,445頭、結果既知の参考）
| 区分 | 頭数 | 勝率 | 指数順位の相対位置（0＝最上位） |
|---|---|---|---|
| 主要指数に情報不足なし | 3,773 | 7.4% | 0.51 |
| 情報不足の指数が1つ以上 | 2,672 | 7.0% | 0.57 |
- 勝率はほぼ同じなのに、情報不足の馬は順位が下に置かれている（過小評価の疑い）。全出走馬の41%が該当。
- 情報不足が多い指数：GCI 1,242、CFI 1,013、PRI 978、BWI 893、CSI 839、RFI 836、SSI 611。

## 実装する記録のみの候補（同予算・同点数、本番は変えない）
| 候補 | 欠損指数の扱い | 弱点ペナルティ |
|---|---|---|
| Production | 50へ縮小 | 現行 |
| Missing-A | 出走馬の平均へ縮小 | 現行 |
| Missing-B | 50へ縮小 | 情報不足の指数を l1・l2 から除外 |
| Missing-C | 出走馬の平均へ縮小 | 情報不足の指数を除外 |
- 不確実性は隠さない（情報不足の数・DCR は別の指標として記録に残す）。
- FINAL の `index_provenance_replay.runners.*.base_index_trace` の `raw_value`・`dcr` から、指数→ZAI→Static を再計算できるかを先に確かめる（できなければ jra_rev2_recompute.py と同じ本番経路の再計算）。
- 事前登録：`profiles/KM_JRA_FORWARD_OOS_PREREG_<次の開催日8桁>_MISSING.json`（全体候補の既存基準 30R 以上）。採用は基準を満たしたうえで本番の式の変更になるため、共通手順に加えて上濵さんに事後報告。
- 地方版・ばんえい版の同じ構造の有無は、それぞれの系統の監査課題（中央版のコードからは触らない）。

## 追記（2026-12-07 12:24、国際版の返信）
- 全レースをまとめた勝率比較は、頭数・クラスの偏りが混ざる。情報不足の馬が多頭数・下級条件に偏っていれば、本来の勝率は低いはずなので、過小評価は表より大きい可能性がある。
- 評価はレース内の比較で行う：①レースごとの期待勝率（1/頭数、および市場の確率）に対する実際の勝利数の比（A/E）、②条件付きロジット（runtime/analysis/jra_stat_model_shadow.py と同じレース内 softmax）で「情報不足の指数の数」の係数と区間、③候補（Missing-A/B/C）は同じレース集合で、勝ち馬の対数損失・勝ち馬の順位・同予算の回収率を本番と比べる。
- 欠損処理を本番に採用したら、その版名を profiles/KM_JRA_AUTO_ADOPTION_LEDGER.json に記録する（国際版 INT-A・INT-C が比較相手の中央版の版を凍結記録に残すため）。

## 実装の結果（2026-12-07、平日の改善実装）
- FINAL の `index_provenance_replay` だけで再計算できた（raw = 50 + (value−50)/dcr で逆算、dcr_factor は記録値）。本番の再計算は 12月の FINAL 60R・登録前の精算済み 468R で ZAI_WIN・T3I・TPI が一致。jra_rev2_recompute の本番経路の再計算は不要。
- 注意：Static の順位（W）は ZAI_WIN、P2 は ZAI_PLACE で、どちらも基礎指数だけの式。弱点ペナルティは TPI→T3I（P3）・SRI・F3S にしか入らないため、Missing-B は W を変えない（P3 だけ）。
- レース内の評価（結果既知の参考、468R）：条件付きロジットで情報不足の主要指数の数の係数 +0.42（95% [0.17, 0.67]）。A/E（本番 softmax 基準）0個 0.96・1個 1.16・2個以上 1.04。
- 候補の参考：A・C は W 上位3着平均順位 −0.058（[−0.113, −0.009]）、P3 −0.098、勝ち馬の対数損失 −0.018、同予算の回収率は差なし。B はほぼ効果なし。
- 市場の確率を基準にした A/E は今回は出していない（1/頭数と本番 softmax の2基準のみ）。次の平日の改善で追加する。
- 本番の採用は未（事前登録の条件を満たしたら版名を `KM_JRA_AUTO_ADOPTION_LEDGER.json` に記録する）。
