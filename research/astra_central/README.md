# KeibaMetrics Astra 6.3　中央版・Family Common 独立監査

2026年12月17日 JST ｜ [Draft #750](https://github.com/b03la013-max/keibametrics-runtime/pull/750) ｜ `astra/20261217-central-independent-audit`

**結論はP0継続、Production変更なし。** R56でローカルの接続を追い、入力・履歴・指数・出力に対する反例と回帰試験を作った。12/19の実戦検収と真正Forward OOSは未実施。調査対象は指定された公開リポジトリの安全なコード・規格・公開の技術的な回答、架空データに限定。Windows、外部KRS、実鍵、非公開リポジトリには接続していない。

## 先に確認する箇所

|優先度|再現した内容|現在の扱い|
|---|---|---|
|P0|[同額W拡張・読戻し #756](https://github.com/b03la013-max/keibametrics-runtime/issues/756)。適用結果が工程合否を上書きし、保存結果の再開が停止する。|引数を分ける研究用の候補で2例を復元。現行は同じ2例で停止。新規生成専用の候補。|
|P0|[OOS除外 #757](https://github.com/b03la013-max/keibametrics-runtime/issues/757)。元要求が明示的に対象外でも旧KRS測定は架空12件をeligibleと判定。|起点を結合すると全件で除外を検出。実コホートへの混入はUNKNOWN。|
|P0|[SOURCE時点・履歴 #749](https://github.com/b03la013-max/keibametrics-runtime/issues/749)。凍結後のAVで対象が変わる。過去走の取得漏れで1番の順位が1位から3位へ、Wが2番へ変わる。|架空入力への独立検査。#747の改訂で同日競合の計数は安定。時点・取消・登録の定義が残る。|
|P0|[調教 #751](https://github.com/b03la013-max/keibametrics-runtime/issues/751)。追加パックによる優先順の逆転と、美浦Wの尺度不一致。|優先順だけの修正は撤回。#754新版で暦を修正、明示したR6で照合の欠損対策を確認。美浦Wの帯と実運用の有効化は保留。|
|P0/P1|[AKI境界 #752](https://github.com/b03la013-max/keibametrics-runtime/issues/752)。厳密10%でも上昇と下落で帯が変わる。|補正解除と合わせると合計差15、同じ9点。現行しきい値・版は維持。|
|P0|[表示 #753](https://github.com/b03la013-max/keibametrics-runtime/issues/753)。比較観測不足のPAPERで外部変動100と表示。|#755の公開コードで正常経路の修正を確認。不一致例は個別券面への代替表示。|
|P0/P2|[STATMODEL #758](https://github.com/b03la013-max/keibametrics-runtime/issues/758)。JRA-VANのO1がPASSでも4方式共通の集計から外れる。|公式扱いを変更せず理由を分離。12/5開始、1分境界、週次学習の年固定も検証。|
|P1|同点の処理でP2の基準が変わり、同じ20指数でも9,400円の実行案と14,000円のPAPERに分岐。|逆転数の上下限を独立検算。規則の決定は保留。|
|P1|DCRを含む14値からほかの6指数を再計算。558件で組ごとの指定を役割表から再構成。|15列への罰則維持付き圧縮は研究用。実効券と順列被覆、条件付きの相互作用は別測定。|
|P1|KRSの三着提案で既存PROTECTを新規ペア由来と表示。着順別の順位が同一でもペアの整合性は異なり得る。|由来を独立照合。整数最大流は明示した架空集計に限定。|
|P2|市場・PL・LightGBMを4生成条件で比較。無信号で見えたPL20の優位は追試で消失。|実戦予測力はUNKNOWN。P0未収束のため、KRSF・KSDFの本格研究と新規採用は行わない。|

## 根拠の読み方

1. [Authority・40工程・17キーの対応](PIPELINE.md) に起点、正式版、Candidate、Shadow、Productionを記載。報告上の38種・正式14種との対応はUNKNOWN。
2. [欠陥・修正候補・12/19の検収](FINDINGS.md) に再現手順、影響、最小候補、反証と引継ぎを記載。
3. [13＋7の数式と圧縮条件](MATH.md) に尺度、係数、欠損、感度、共線性と反例を記載。
4. [KRS・MEC・比較実験・独創性](RESEARCH.md) と [追試前の固定条件](VALIDATION.md) に評価量と限界を記載。
5. [進捗台帳](LEDGER.md) と [照合ファイル台帳](SOURCES.tsv) にSHAと再開手順を記載。`probe_access` はファイルを開いた試験群。`blob_check` は取得とGit照合を示し、全行読解や実行の認定には使わない。

## 再現

監査基点は `0c0e6127ed5c1dc58e43083013fe7392fd095564`。公開の安全な基点ファイルと本ディレクトリの組合せで実行する。`SOURCES.tsv` の `in_kit=1` かつ `source=src` は基点の必要ファイル。PR版の差し替えは専用の一時ディレクトリで実施し、既定版での反例を確認する試験とは分ける。リポジトリの全履歴、保存レース、外部サービスは不要。

```sh
# Python 3.14、必要ライブラリを用意したオフラインの検証用コピーのルートで実行
export PYTHONPATH="$PWD:$PWD/runtime:$PWD/tests:$PWD/research/astra_central"
export PYTHONDONTWRITEBYTECODE=1 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
python -m pytest -q -p no:cacheprovider research/astra_central
python research/astra_central/run_audit.py ../new-synthetic-results
node --permission --allow-fs-read="$PWD" research/astra_central/workout_grid.cjs | python research/astra_central/workout_parity.py --compare-js
node --permission --allow-fs-read="$PWD" research/astra_central/calendar_grid.cjs
```

出力先は毎回新しいディレクトリを指定。`run_audit.py` はネットワーク・サブプロセスを必要とせず、Pythonの監査フックで対象呼出しを拒否。JS比較は別途Node.js 24で実施。`requirements-lock.txt` は検証環境の記録。macOSでLightGBMにOpenMPが必要な場合は既存の互換ライブラリの場所を検証プロセスだけに指定する。署名はプロセス内の一時鍵で、結果ファイルに秘密鍵・署名済みの架空FINAL・元レコードを出力しない。

このディレクトリは研究専用。昇格・反映の権限はない。試験には現行の問題が存在することを確認する負の対照を含む。修正後は従来版の負の対照と新しい版の正の対照を両方残す。
