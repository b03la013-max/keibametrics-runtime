# P0　現行規格と接続経路

2026-12-17 JST。行番号は主に監査基点 `0c0e6127ed5c1dc58e43083013fe7392fd095564` に対応する。表の実行はすべて架空入力。取得環境、本物の署名・OIDC、実際の送信、的中実績の確認は含まない。

## Authorityの解決

`runtime/family_authority_guard.py:80–99` は `profiles/KM_FAMILY_CURRENT_AUTHORITY_*.json` のうち状態が適格で、指定時刻までに発効済みのものを発効時刻と識別子で選ぶ。公開54件を検査した。12月13日14時20分JSTの1マイクロ秒前はR55、同時点からR56。12月17日も **KM-FAMILY-CURRENT-AUTHORITY-20261213-R56**。旧来の `precedence` のR54記述はそのまま残る。`predecessor`、`effective_at`、`r56_change_declaration`、実際のディスパッチ、日付別採用記録を照合した。

|対象|運用上の扱い|検証結果|
|---|---|---|
|Family Common|Execution R8、Runtime Contracts R28、Lifecycle / Scope / Maturity R1、MEC R3、Capital v1.0|R55からCommon・LOCAL・BANの該当定義に変更なし。契約ID一致。`selftest` はJRA・LOCAL合格、BANは想定どおり遮断。他系列流用とスコープ上書きは拒否。|
|JRA R56|AKI v2.1、初出走馬のPAPER処理|R55との差は `aki_v21_activation`、`newcomer_aki_paper_activation` の2項目。R56の実行・特徴量・振分けの3ファイルに移行。観測提供元をSOURCEに一致させる。旧指紋3件を含む原ファイル9件と正規化JSON3件が一致。|
|基礎指数とStatic|Evidence Rule Registry v1.3、Production Mapping v1.0、13＋7|Static Ownerは `OWNER_AUTHORIZED_UNVALIDATED`。AKIも許可済み・予測能力未検証。Authority中に旧状態の説明が共存するため、稼働可否を一文から決めない。|
|日付別の採用|`profiles/KM_JRA_AUTO_ADOPTION_LEDGER.json` と実行コード|11/15からZAI v1.1。11/30からWINのみv1.2、PLACEはv1.1の重みを継承。R56の `zai_formula` にはv1.1のみ記載。12/8から同額W拡張。KCP-C2表示用変換もACTIVE。採用済みという事実と効果の独立再現は別の判定。|
|Candidate|SOURCE由来の並列ライフサイクル、候補用数値化、候補PFS、MEC R4|`jra_candidate_dispatch_guard.py`、`jra_source_candidate_promotion_gate.py`、`mec_r4_shadow.py`、R56の隔離宣言。候補PFSは別コホート。正式MECの判定はR3。|
|Shadow / 記録のみ|KRSの役割提案、旧W、統計モデル、DRIVE38〜40|`krs_shadow_capital_authority` を許可しない。未採用の比較結果を正式の資金・券面に入れない。KCP-C2をKellyやEVに流用しない。|
|JRA-VAN|`profiles/KM_JRA_PREREG_20261213_JRAVAN_SOURCE_PRODUCTION.json`|R56が供給元を認識しても、正式移行の認定にはC1〜C6の別証拠が要る。Windows・12/19実戦はUNKNOWN。|
|調教候補B|`profiles/KM_JRA_REG_20261213_WORKOUT_JRAVAN_MATCHED_FINAL.json`|識別情報とHC/WCが一意に一致した場合の登録帯。全体時計が提示されない場合の明確化を適用。全体時計があるときの照合を省略扱いしない。|

**参照と昇格**　R56:434の `Central v2.3 AKI-Capital Bridge JRA v1.0` は当該接続の参照名。R56:1346の `Central v2.7-CANDIDATE Rev.2` は `candidate_not_promoted` に記載。候補の版番号だけで全体が新しい仕様に切り替わったと判定しない。R56:717–727の60点・6,000円はLOCALだけの制限。中央の100円単位・総額上限10,000円に混入させない。

**保全上の注意**　解決器は読めないファイルを例外処理で飛ばす。架空の旧版と壊れた新版を渡すと旧版が選ばれた。`authority_audit.strict` は読み取り失敗・想定版の欠落・同時点の複数候補を別途検出する。現在の公開ファイルに破損は見つからない。自動の権限変更は行わない。

**上位原則**　[公開Issue #416](https://github.com/b03la013-max/keibametrics-runtime/issues/416)には三布告v1.1とOwnerの改定権限への言及があり、R56の変更宣言も照合した。公開引継ぎには三布告に基づく既存機能再利用への言及がある。[研究精神憲章「不屈の理性」v1.0](https://github.com/b03la013-max/keibametrics-runtime/blob/0c0e6127ed5c1dc58e43083013fe7392fd095564/governance/KM-RESEARCH-SPIRIT-INDOMITABLE-REASON-v1.0-20261122.md) は11/22制定の原本。初版で未特定とした記述を訂正する。Git blob `8bf6ba4ce34720127926365dbc75856cb9e258e3`、SHA-256 `c20744bc02c6947e1df17454945be52af3a27005c62ccc2ed8645ae0060998ae`。第1条第6項で三布告v1.1の簡潔さ、全体の均整、目標を分けた改善を確認。独立した三布告の全文原本は未特定。憲章を正式計算や権限、情報源の許諾、資金規則の変更根拠にしない。架空検査・事後検査・真正Forwardを分離し、不利な結果と撤回した案も台帳に残した。

## 正式ライフサイクル全40工程

`profiles/family_formal_lifecycle_contract_20260928_R1.json` から順序と所有区分を読み戻した。**実行**は該当関数を架空例で実行、**部分**は境界の片側や限定経路、**UNKNOWN**は実体を検証できない範囲。**要修正**は反例あり。いずれも実戦認定ではない。相対ファイル名は原則 `runtime/` 下。`要求WF` は `.github/workflows/km-formal-request-runner.yml`、`結果WF` は `.github/workflows/km-formal-result-runner.yml` を示す。

|番号|契約上の工程|担当|区分|入出力と検証範囲|
|---|---|---|---|---|
|1|`CANON_RESOLVE`|共通|実行|family_authority_guard.resolve_current_authority → R56。破損時の旧版復帰を別検出。|
|2|`SCOPE_OWNERSHIP_RESOLVE`|共通|実行|validate_contract_bindings とスコープ検査。他系列の数値・権限混入を拒否。|
|3|`RACE_IDENTITY_RESOLVE`|共通|実行|jravan_source.race_key / race_id_of。RAの日・場・競走番号と要求を照合。SEと対象キーを比較。|
|4|`PREDICTION_CUTOFF_FREEZE`|共通|部分|要求WF:243–255,465–480。SOURCE凍結≦締切＜発走。旧static_freeze_timestampと実計算時刻を区別。|
|5|`REQUIRED_SOURCE_MANIFEST`|系列|部分|jra_source_runtime/jra_source_manifest.py と build_artifact の選択表。38種からの公式対応表は未特定。|
|6|`EXTERNAL_SOURCE_ACQUISITION`|系列|UNKNOWN|WindowsのJV-Link取得、取得時刻の由来、再試行、永続化、稼働状況は担当外。公開側の入口はapp.source_acquire_jravan。|
|7|`RAW_SOURCE_SNAPSHOT`|系列|実行|decode_records → _source_entry。架空の入力ハッシュ、長さ列、圧縮スナップショットを照合。実ファイル保存は未実証。|
|8|`SOURCE_VALIDATION`|系列|要修正|build_artifact / verify_artifact_raw。再生成は成功しても未来AV・競合・短縮入力などが通る。|
|9|`NORMALIZED_EVIDENCE`|系列|実行|parse_ra / parse_se / parse_person / parse_training と source_to_evidence。識別子とカテゴリを変更して差分を確認。|
|10|`SOURCE_FREEZE`|系列|部分|collected_atをsource_freeze_atに使用。明示された発表時刻と対象日を一部検査。各レコードが本当にその時点までに到着したかは不明。|
|11|`SIGNED_SOURCE_RECEIPT`|共通|部分|appとverify_source_envelopeで一時鍵の署名・検査。R55以降の外部OIDC、保持、発行者の真正性は未実証。|
|12|`FULL_RUNNER_UNIVERSE`|共通|要修正|R3以降のDECLARED / ACTIVE分離を確認。未来AV、同一馬ID重複、取消時の市場ベースラインは別途反例。|
|13|`EVIDENCE_FEATURE_COMPILATION`|系列|要修正|jra_execution_maturity_bridge → jra_supplemental_evidence_pack → jra_source_to_evidence_features。調教の優先順に反例。|
|14|`EVIDENCE_FEATURE_LEDGER`|系列|実行|evidence_features と source_feature_report を馬別照合。補完理由、証拠参照、生成値と採用値を分離。|
|15|`REQUIRED_INDEX_MANIFEST`|共通|実行|jra_index_provenance_builder.BASE / DERIVED とR56の required_indices は13＋7。AKI側は集合・有限値・出典を検査。|
|16|`ACTUAL_NUMERICAL_MATERIALIZATION`|系列|実行|jra_evidence_to_base_production → materialize_index_provenance。3頭60セルの計算と、3区分1,530頭の独立再計算。|
|17|`INDEX_PROVENANCE`|共通|部分|index_provenance_replay とcomponents。計算済み60セルでも全基礎指数の成分が揃う馬が0/3の反例。|
|18|`VENUE_PREDICTION_CONTEXT`|場別|部分|jra_observed_context / jra_krs_input_builder_production。競馬場・馬場・コース引渡し。WEとRAの要照合例あり。|
|19|`STATIC_PREDICTION_FREEZE`|系列|実行|compile_static_owner → compile_production_auto_handoff。ZAI_WIN順位、旧v2仮幅、正式v2.1登録計算、同額W拡張を区別。|
|20|`PRE_KRS`|共通|部分|要求WF:588–610。3頭60セルの数値・意味・送信用項目集合を検査。/pre-krs → /verify → PRE_KRS_VERIFIED。外部Receiptは未発行。|
|21|`KRS_EXECUTE`|共通|UNKNOWN|production_krs_payload → 要求WF:614–622。5,000 / 20,000の入力は試験済み。外部エンジン、物理、実行ログは未取得。|
|22|`KRS_RECEIPT_VERIFY`|共通|部分|assert_production_krs_receipt と要求WF:622–624の /verify は別検査。一時応答のハッシュ、回数、識別を検査。|
|23|`KRS_UTILITY_CAPTURE`|共通|要修正|jra_krs_measurement / krs_prediction_utility。欠落SSRが番号順提案を生成し得る。仮想提案と正規券を分離。|
|24|`FINAL_ROLE_PAIR_THIRD`|共通|実行|jra_aki_v21_features_r56 → jra_aki_v21_r56.select_columns → jra_w_width_adoption。W/P2/P3、頭別ペア、ペア別三着を凍結。実際の役割生成はPRE_KRS前。|
|25|`PRECOMPRESSION_SEMANTIC_UNIVERSE`|共通|実行|minimum_efficient_coverage.build_mec_plan。ORDERED_PAIR / EXACT_THIRD / TAIL_SETを別単位として構成。|
|26|`MEC`|共通|実行|R3の全体計画とAKI再検算。KRSの提案は非資金化。MEC R4はShadow。|
|27|`TICKET_CONSTRUCTION`|共通|要修正|jra_w_width_adoption.same_budget_plan。全体計画を保管し同額圧縮。実際の保持率と全体の被覆率を分ける必要。|
|28|`CAPITAL_POLICY`|共通|実行|capital_policy.resolve_capital_policy。中央に適用する共通上限1万円、100円単位。9,900 / 10,000 / 10,100円の境界、PAPERを確認。|
|29|`CANONICAL_TICKET`|共通|部分|要求WF:708–728。実行券はticket_plan、見送り時は空配列・0円。独立に券種、組、重複、合計を再計算。|
|30|`MANDATORY_STAGE_MANIFEST_VERIFY`|共通|要修正|要求WF:346–348,676–682,840–849,998–1003。署名前23種類と署名後1種類を部分再構成。W拡張状態が工程合否を置換し、読戻し停止（#756）。FINAL_VERIFIEDは署名前の再計算から除く。|
|31|`FINAL_FREEZE`|共通|部分|要求WF:685–687。実際の凍結は発走前ガード。formal_temporal_audit は予測締切との関係も記録。|
|32|`SIGNED_FINAL`|共通|部分|要求WF:850–881とjra_delivery.signed_payload。架空鍵で署名のローカル検証を実行。正規の発行・保存・読戻しは不明。|
|33|`FINAL_BEFORE_POST_VERIFY`|共通|要修正|verify_signed_final / build_publication。外側時刻と署名済みtemporal_auditの不一致で発走前表示が変わる例。|
|34|`SIGNED_RESULT`|共通|部分|jra_production_postresult → jra_result_submission → 結果WF。架空12条件で結果要求と凍結参照まで実行。結果署名と提出は未実施。|
|35|`SETTLEMENT`|共通|実行|settle_final と official_top3_orders / official_payout_entries。通常、同着、返還、重複と不正対象を検査。実HR接続は未確認。|
|36|`PREDICTION_UTILITY_MEASUREMENT`|共通|実行|jra_krs_measurement.evaluate_against_result。JRAのP3はSSR-T3。独立の役割捕捉と同時成立を分離。|
|37|`PFS_MEASUREMENT`|共通|実行|実効投資額、推奨PFS、的中赤字、全返還時の未定義を検査。実購入PFSは未確認。|
|38|`FIRST_MATERIAL_FAILURE_LOCALIZATION`|共通|部分|post_result_learning / family_pfs_improvement。欠落段階と損失帰属の相違を確認。同着では共同成立条件を併記。|
|39|`LEARNING_STATE_N_PLUS_1`|共通|実行|build_learning_state。reviewハッシュ結合と次走専用・無断変更不可を確認。実際の次走による読込みは未実証。|
|40|`OOS_PROMOTION_TRACKER_UPDATE`|共通|要修正|krs_oos_promotion_gate、jra_static_owner_forward_oos、分析用ローダー。停止フラグ、日付、同着、重複、エンジン判定の差を検出。[#757](https://github.com/b03la013-max/keibametrics-runtime/issues/757) 元要求からの除外指定を確認。実コホートへの混入は未確認。|

**契約表外の確認**　Deliveryは `jra_delivery.build_publication` で表示生成、公開、受信、実購入を区別する。架空例では `published_at=None`、`user_delivery_verified=False`。[表示の反例 #753](https://github.com/b03la013-max/keibametrics-runtime/issues/753) では市場観測不足が数値として表示された。外部送信なし。KMSはR56のLOCAL側にv1.4-KMS Rev.1が見つかったが、中央版RESULT→KMSへの正式計算・保存接続は今回の対象ではUNKNOWN。PFSから代用しない。

## JRA-VANの単位をそろえる

**38種類の取得実績・14種類の正式接続は両方ともUNKNOWN。** 対応する取得定義リストと窓口別の実行証跡が公開範囲にない。`runtime/jra_source_runtime/jravan_source.py:634–635` のSOURCE保存対象は17キー。`PAST_RA / SD_RA` と `PAST_SE / SD_SE` はRA・SEの用途違いなので、レコード先頭2文字で数えると **13識別子**。データ提供区分、固定長レコード識別子、保存キー、計算に使った特徴量の数は別の単位。たとえばHRを仮の14番目として認定したり、38から13を引いて残りの内訳を推定したりはできない。

|監査対象|取得|解析・保存|情報充足|計算利用|
|---|---|---|---|---|
|報告上の38項目（報告順1〜38）|全件UNKNOWN|各項目と下表の対応がUNKNOWN|全件UNKNOWN|全件UNKNOWN|
|報告上の正式14項目（報告順1〜14）|全件UNKNOWN|どの保存キーを数えたかUNKNOWN|全件UNKNOWN|正式経路の実利用は全件UNKNOWN|
|公開コードから抽出した17キー|Windows側は全件UNKNOWN|下表で解析とスナップショット化を架空検証。実DB・保存期間はUNKNOWN|対象集合・必要条件を個別評価|差分試験で実際の関数利用を検出。実戦での利用は未実証|

### 17キー別の証拠

すべて公開アダプタの入口は `decode_records`、格納先は `sources[]`。バイト列の種別とハッシュを確認し、非空キーごとに件数・個別長・圧縮列・原文SHA・時刻を保持し、`verify_artifact_raw` で同版再生成する。`fetched_at` は束の `collected_at` に由来し、個々の実取得の証明にはならない。基準の架空束はAVなし16キー、取消試験はAV追加。以下は1キーを外すか、AVだけ追加した場合の実測。値の不変は他条件での利用を否定しない。

|キー|公開の読取・識別|充足・欠損時の挙動|差分で確認した消費先|
|---|---|---|---|
|RA|`parse_ra`、`race_key`、`race_id_of`|対象1件、発走時刻・頭数。欠落時は拒否|日・場・距離・芝ダ・発走時刻、KRSレース文脈、過去走・AKIの基準|
|SE|`parse_se` 馬番、馬ID、騎手・調教師コード|0件・他レース・結果入りを拒否。異なる馬番の同一IDは通る|DECLARED→ACTIVE、過去走・血統・人物・体重の結合キー、全計算の母集団|
|O1|`parse_o1`、`aki_external_series`|発表済み・同一レース・全ACTIVE。75秒以上前の2点目を探索。欠落で情報ゲートPAPER|市場順位・乖離→VMI/DCR/TPI系。外部変動はUNOBSERVABLE|
|WH|`parse_wh`、発表月日時分・馬番|時刻ゼロは取得時刻依存。1レコード内の同一馬番の後勝ちに注意|体重増減、範囲、身体状態→BWI/HPI/RFI、HSV16項目に差|
|AV|対象キーの取消番号|R3以降はACTIVEから除外。未来の発表でも除外される反例|3頭→2頭、残馬の市場順位・乖離→VMI系。2頭はv2.1の3頭要件外|
|WE|`parse_we`、`going_at`|同日同場で現在と変更前を参照。同時刻競合に弱い|2点の馬場変化による外部変動HIGH→LOW。指数不変、KRS馬場値との整合は別検査|
|PAST_RA|対象外の確定レース文脈をキー辞書化|欠落でも `formal_ready=True` となる。履歴側の距離などが欠ける|PAST_SEと結合、18指数・HSV29項目に差|
|PAST_SE|対象日より前のSE、馬ID結合|同一過去走の重複で通算走数が増える。収集範囲の完全性は不明|出走数・キャリア区分・近走成績等。19指数・HSV30項目に差|
|UM|`parse_um`、馬ID→父・母・母父の名前|欠落をerrorsに記録しても受付可能。父母名だけでは母集団率を作れない|空の母集団では変化なし。架空産駒4頭12走ではUMありBVI86.32、なし50。KGI等にも波及|
|KS|`latest_person_records`、`parse_person`|コードと作成日。未照合で受付不可|騎手評価→JTI/KGIと派生。欠落時の変化は診断用の計算で確認|
|CH|同上、調教師コード|未照合で受付不可。最新同日競合はKSと同じ|調教師評価→CSI/KGIと派生。欠落時は診断のみ|
|HC|`parse_training`、坂路の終い1Fを0.1秒単位から換算|一般の最新観測と一意に識別した最終追い切りを区別|一意照合の1番でworkout_speed→TRI/SSI→派生、HSV10項目に差|
|WC|同上、ウッドの別オフセット|候補Bのコース・トレセン・日・馬名等の一致。同時計複数なら使わない|2番で同じ経路。識別情報なしでは登録済み速度に接続しない|
|JC|最新の騎手変更と負担重量をSEと照合|変更の未反映は停止対象。存在しない馬番を無視する例あり|整合検査・変更記録。整合済みの例から外しても数値差なし|
|TC|最新の発走時刻変更をRAと照合|時刻の未反映を拒否。発表時刻も検査|整合検査・変更記録。整合済みの例で直接の指数差なし|
|SD_RA|`same_day_results`。同日同場・前の競走番号|SD_SEだけ残すと拒否。番号の前後と実際の発走時刻は異なる|SD_SEと当日レースを構成。単独の独立得点は未確認|
|SD_SE|同日の確定区分・馬番・着順|確定前の集合は採用しない。発走前に確定扱いの架空例は通る|当日馬場傾向等→CFI/DCR/GCI/PRIほか、HSV15項目に差|

**RESULT側**　`docs/reviews/JRA_JRAVAN_PRODUCTION_GAP_20261213.md:17` は0B12のSE確定・HR払戻を対応案に挙げる。現在の17キーにHRはない。公開の `jra_production_postresult.py:172–256,312–365` は正規化した払戻・返還を消費し、公式経路の証拠を参照する。JVのHR取得→HR解析→RESULT署名の一貫した実行は未確認。初期ギャップ文書の「アダプタ未実装」という過去記述は現行の判定に流用しない。

### 情報充足の読み方

- `flow.sample` の3頭は60/60セルを計算し、`bridge.run` は受付専用の模擬SOURCEから役割・KRS入力・MEC2点・Capital決定まで到達。外部呼出し前で切り離した試験である。
- 実成分が1件以上あった基礎指数は1・2・3番の順で12/13、12/13、11/13。BVI全馬と3番のTRIは空。`trace_complete_runner_count=0`。実成分1件は必要情報の完全充足を保証しない。産駒母集団を追加すると全指数に成分のある馬は2/3に上がった。
- `bridge` の疎な例も60/60だったが、`AKI_EVIDENCE_SELECTED_COLUMN_EMPTY` で通常の購入経路に進めなかった。`jra_aki_no_bet_terminal.py` の適法な見送り判定は別工程。例外を一律に技術失敗や正式見送りへ振り分けない。
- 確認に必要なのは、データ本体を含まない **報告番号・提供区分・レコード識別子・用途キー・採用版・対象馬数・非欠損数・計算到達数・停止理由** の対応表。架空の対応表を作って既知の合格件数として扱わない。
