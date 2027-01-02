# ばんえい版 根拠の一覧（情報 → 点数 → 指数 → 合成 → 役割 → 買い目）

作成 2026-11-21（Owner承認 20:24「進めてください」：ChatGPT提案の P0「実装誤りとモデルの仮説を分ける」）。
規則集は `KM-BAN-v4.0-static-r1`。各段の根拠を次の4区分に分ける。

- **初期設計**：攻略条項・v2.3 等の正本の初期値。正本自身が「要較正」としている
- **仮の基準**：正本に区切りの数字が無いため実装時に置いた値（`derive.CUTS`）。R30で Owner 確認
- **過去検証**：NAR公式データ（2023-01〜）で時間順に分けて確かめたもの（`research/banei_nar/`）
- **未知比較**：本番と同じ未知のレースで、発走前に固定した候補式と比べたもの（`challengers.py` → `output_ban/forward_oos_ban.md`）

現時点で「未知比較」まで進んだものはまだ無い。影の候補式の比較は 2026-11-21 夜から始まる。
（2026-11-21 夜の反省会時点：同日の9Rは候補式の導入前に凍結されたため影の記録は0R。累計の判断材料は次の開催日から積み上がる。R30まであと21R。）
（2026-11-22 夜の反省会時点：影の記録 12R（11/22の全12R）。昇格・戻す・引退なし。本番は `KM-BAN-v4.0-static-r1` のまま。昇格の判断は同じ本番で100R以上から。12R時点で勝ち馬の評価順位が本番より良い方向に出ているのは MKT50（−0.58）・MKT30/PICKS（−0.42）だが、まだ「未知比較」の結論ではない。）

## 改善の仕組み（Owner 2026-11-21 22:43：絶えず改善・自動昇格を承認）

- `registry.py`：本番の設定と影の候補を `output_ban/challenger_registry.json` に持ち、毎日の反省会の後に自動で
  昇格（事前に固定した条件を満たした候補）・戻す（昇格前の本番 PREV が勝ったら）・引退（300Rで昇格しない候補）・
  新候補の自動登録（本番の数値設定の近傍）を行う。状況は `output_ban/improvement_status.md`。
- P1仮説からの候補は、毎晩の作業が `candidates_queue.json` に追加する（PRでmainへ）。
- 事前登録の時刻（2026-12-01、B5・ChatGPT 11/29 帯広反省）：`candidates_queue.json` の各候補に main へ入った commit 時刻 `queued_at`・`queued_commit` を持たせ、registry の取り込み時刻 `registered`（夜の反省会の後になることがある）とは別に記録する。`registry.prereg_times` が最初の影の凍結時刻と前向きの起点を `challenger_registry.json` の `prereg_times` と improvement_status.md に書く。queue の commit より前に凍結された影は前向き比較に数えない（既存データでは各候補の比較レース数は不変）。根拠区分：監査記録（証拠のみ・本番の点数と券面に影響しない）。
- 結果既知の参考値（`challengers.reference`／`replay`）：公開の凍結済み合成値から候補の設定で計算し直す。凍結時の本命禁止（5-2・MOP・POF）は記録の値を戻して使う（2026-12-04 修正、それまでは 81R 中 9R で BASE が本番を再現しなかった）。前向きの比較・昇格には数えない。
- 昇格した設定は版名（例 `KM-BAN-v4.0-static-r1+MKT30@20261205`）として予想記録に残り、過去の予想は書き換えない。
- 影の候補の設定は「本番からの差分」（2026-12-12、#680）：`challengers.effective_config` が本番の設定の上に候補の差分を重ねる（PREV は絶対設定）。MKT50 昇格の直後に、候補が本番の変更を含まずに当たる比較の混線を見つけて修正。本番が {} の間の記録・指紋は不変。

## 反省会の物差し（証拠のみ・本番の点数に影響しない）

| 物差し | 根拠区分 | 出典 |
|---|---|---|
| 3着の別並び補償（`P2:CROSS_PAIR_THIRD`、`exposure.cross_pair_third`） | 過去の反省（ばんえい 2026-09-05 6R・7R、ChatGPT 自己集計・未検証）。v3.7-BAN Rev.2 の起案根拠 | Drive 精読 q-922（2026-11-22） |
| 直前見直しの変更台帳（`check10` の `changes`：各馬の騎手・馬体重・人気・オッズ・出走の有無の before/after と受信時刻。Rev2 判定には使わない） | ばんえい 2026-11-22 全12R反省（ChatGPT）P0-4「出走集合と変更時点」（11R の騎手変更が予測入力に反映されたか未確認） | Drive 精読 q-1050（2026-11-23） |
| 役割の被覆と無作為基準（`role_coverage`：W/P2/P3 の頭数・的中・頭数÷出走頭数、`coverage` に累計）と上位2頭の得点差（`top2_gap`、中央値で上下に分けた◎1着数。閾値なし） | 地方の設計原則（根幹思想 Rev1 §11 Coverage≠Discrimination、Scientific Reset §6、KRS-Engine 運用接続規程 v1.6 Rev.4 の LOW-DISCRIMINATION を読み替え）。データ branch 21R の参考値：P2 的中 66.7% 対 無作為 63.3% | Drive 精読 q111・q117・q129（2026-11-23） |
| 人気薄の好走馬の走路（`longshot_lane`：6番人気以下で3着内の馬の内側1〜5／外側6〜10 の占有を、3着内の全馬と比べる。閾値・補正なし） | 中央の一般論（YouTube「トラックバイアスって何？」：1〜3番人気の決着は偏りの根拠にしない、動画内の主張・未検証）を馬番＝走路番号で読み替え。データ branch 29R の参考値：人気薄 26頭の内側 50% 対 全馬 46% | Drive 精読 q-1056（2026-11-23） |
| 断線の多層記録（`failure_chain`：印→W/P2/P3→三連複→三連単の頭→1-2着の並び→1-2-3着の並び の各層の成否と欠けた層の一覧）と同着の成立着順（`result_orders`：三連単払戻の組番から。成立着順ごとの first_failure） | ばんえい正本の反省（ChatGPT 2026-11-23 全12R反省 P0-2・P0-5：単一の First Failure Layer で原因を決めない、同着の3着を両方残す）。11/23 の12Rで、システムの単一判定と多層記録が食い違う例（12R：PAIR-P3-TERMINAL 対 2着の P2 欠落）を確認 | Drive 精読 q-1066（2026-11-23） |
| 勝ち馬が券面に無いまま買った点数（`exposure.winner_off_ticket`：勝ち馬が三連複・三連単のどの組にも無いレースの点数・投資額、`winner_off_ticket` に累計。閾値なし） | 中央 11/23 全24R反省 P0-05「W 被覆なしの点数拡張」（東京12R、ChatGPT 自己集計・未検証）をばんえいの30点上限の券面に読み替え | Drive 精読 q-1067（2026-11-24） |
| 着順の組の経路（`funnel.path_trio`／`path_exact`：SELECTED／REMOVED:<理由>／NOT_FORMED＝役割の全組合せにあったが列の組み立てで作られず削除記録も無い／OUT_OF_ROLE、`hit_outside_role`＝役割外の馬を含む組での当たり、`drop_path` に累計。券面・点数は不変） | ばんえい 11/30 ChatGPT 全12R反省 P0-2（2R：3着馬 role_p3 なしで三連単的中）・P0-3（6R：Universe にあった 8→3→2 が券面に無く tickets.removed も 0件）を、地方版の「正解経路の内訳（選択・予算削除・予想除外・未生成）」の考えで読み替え（ChatGPT 自己集計、本タスクで 11/30 の12Rに再適用し 6R＝NOT_FORMED・2R/12R＝hit_outside_role・10R 三連単＝REMOVED を確認） | Drive 精読 q-1098（2026-12-01） |
| 役割集合と券面の構造監査（`role_receipt`：凍結時の role_w×role_p2×role_p3 から U・順序なし UT を作り、集合外の三連単・三連複〔ROLE_EXCEPTION_REVIEW、承認済みの例外は排除しない〕と、U にあるのに三連単で買わず tickets.removed にも記録の無い組の数〔UNRESOLVED_SELECTION、全件購入は要求しない〕、status REVIEW/NO_SET_MISMATCH。結果を使わない。`role_receipt` に累計。券面・点数は不変） | ばんえい 12/02 司令部3 研究記録 BAN-ROLE-RECEIPT-AUDIT-r1（ChatGPT、重点4R の JS 集合検査）。本タスクで同じ4R〔11/30 R01 rev2・R02・R06 rev2・11/28 R11〕に再適用し U/UT/三連複集合外/未記録の数が記録と一致（100/34/1/85・100/20/3/88・156/55/1/141・80/20/4/68）。69R 全体では 67R に集合外の券（三連複 264点・三連単 154点）、未記録 5,287組＝穴印・TRIO_FILL の線と圧縮の構造で、誤りの断定ではない | Drive 精読 q-1103（2026-12-02） |
| 回収の頑健性（`robustness`：上位払戻1〜3R を除いた PFS・収支プラスの R 数・最長連敗。閾値なし） | 園田 v2.6-SON 改定要約「単一レース依存」と地方版 forward.robustness（上位払戻除外 PFS）を帯広1場の反省会に読み替え | Drive 精読 q335（2026-11-24） |
| 水分帯別の本番成績（`by_moisture_band`：DRY/WET 等の帯ごとの R 数・◎1着・◎3着内・勝ち馬∈W・PFS。閾値なし） | YouTube（Owner 追加、q-1052）の「同じ馬場状態・別の馬場状態の実績を分けて見る」を水分帯に読み替え（馬ごとの同帯実績は engine が既に分離済み、これは反省会の物差し） | Drive 精読 q-1052（2026-11-24） |
| ◎の人気帯別の本番成績（`by_honmei_pop_band`：1番人気・2-3・4-6・7番人気以下ごとの R 数・◎1着・◎3着内・PFS。閾値なし） | Drive「馬券購入法」（q424 単勝オッズ帯別の回収率）・亀谷「スマート出馬表」（q425 人気で調整して比べる）の読み替え（2026-11-24 地方/ばんえい精読タスク） | 証拠のみ（本番の点数・印・券面に影響しない） |
| 情報充足帯別の本番成績（`info_coverage`：レースの DCR 平均・最小・TPI 欠け頭数／`by_info_coverage`：DCR平均 <70・70-84・85+ ごとの R・◎1着・◎3着内・勝ち馬∈W・PFS。閾値なし） | Drive「Claude_KeibaMetrics_JRA_Complete_Audit_Brief」（q448 Base13 構成充足の集計、欠測を中立で埋めた値を能力と読まない）の読み替え（2026-11-24 地方/ばんえい精読タスク） | 証拠のみ（本番の点数・印・券面・見送りに影響しない） |
| 軸への依存の監査（`axis_dependency`：tickets.axis を含む券の点数・割合、全軸3着内、片軸以上が3着外で軸依存の券が全損した点数、二頭軸が両方とも3着外。日次集計は軸の頭数別。閾値なし） | Drive「JRA_20261107_P0_P2_Verification」（q461 京都2R：三連複の全券が2頭の同時好走に依存して全損、二頭軸の共倒れ監査が無い）の読み替え（2026-11-24 地方/ばんえい精読タスク） | 証拠のみ（本番の点数・印・券面・見送りに影響しない） |
| 直前2時点のオッズの動き（`market_drift`：check10 の変更台帳 changes の odds before/after から、売れた馬・売れなかった馬の頭数と3着内数、勝ち馬・◎の動き。日次集計も。閾値なし） | Drive「next_execution_prompt」（q470 §P1-02：同一レース内2時点の市場は外部観測でしか使われず正式な消費0、差分・騰落の定義を固める）の読み替え（2026-11-24 地方/ばんえい精読タスク） | 証拠のみ（本番の点数・印・券面・見送りに影響しない） |
| W の頭数別の成績（`role_counts`・`by_w_count`：W 1・2・3・4頭以上ごとの R・勝ち馬∈W・2着∈P2・PFS。閾値なし） | Drive「JRA_20261101_改修結果監査」（q489 W単独24R は W捕捉4・払戻0円、W複数9R は W捕捉5）と「改修プロンプト（1101結果反映）」（q481 単独W Shadow）の読み替え（2026-11-25 地方/ばんえい精読タスク） | 証拠のみ（W の頭数の決め方・本番の点数・印・券面に影響しない） |
| 実1〜3着馬の指数順位（`rank_discrimination`：着順ごとに win_rank・place_rank・hole_rank の平均順位・1位・3位内・5位内の数。閾値なし） | Drive「2_ケイバメトリクス_Formal_Post-Race_Review_Prediction_Utility」§5（q491、実1〜3着馬の各指数順位で Mapping Discrimination を測る）の読み替え（2026-11-25 地方/ばんえい精読タスク） | 証拠のみ（指数・役割・本番の点数・印・券面に影響しない） |
| 確信度×W の頭数（`by_gap_wcount`：上位2頭の得点差を期間の中央値で上下に分け、W 1頭／2頭以上との交差で R・勝ち馬∈W・PFS。閾値なし） | Drive「KeibaMetrics_JRA_20261031_Live_Status (5)」（q503：ASI>=75 の堅判定 18R は2的中・ASI<75 の 15R は7的中、事後分割の仮説）の読み替え（2026-11-25 地方/ばんえい精読タスク） | 証拠のみ（W の頭数の決め方・本番の点数・印・券面に影響しない） |
| レース内で全頭同値の成分（`flat_components`：idx・bsi・tpi・dcr ほか16成分のうち分散ゼロのもの、値のある馬が3頭未満は未判定。期間集計 `flat_components_summary`。2026-11-29 から AUC と同じ非公開キャッシュの行（`flat_components_full`）で判定し、idx・bsi・isv が毎回「未判定」と出る食い違いを解消） | Drive「JRA_20261101 11R」（q516：全18頭で TRI=53.92・VMI=50.00 と同値、中立値の定数化を検出する仕組みが無い）の読み替え（2026-11-25 地方/ばんえい精読タスク）。食い違いの指摘は ChatGPT「ばんえい 2026-11-28 帯広全12R反省」P0-5（2026-11-29 同タスク） | 証拠のみ（本番の点数・印・券面に影響しない） |
| 1-2着の組を持っていた券（`funnel.pair_via`：EXACTA 馬単券／TRIFECTA_ONLY 三連単の頭2頭のみ／TRIO_ONLY 三連複に2頭とも入るのみ、`funnel.exacta_ticket_hit`〔馬単券を買ったレースのみ〕、`pair_via` に累計。閾値なし） | 地方 12/08 全47R反省 P0③（水沢6R：順序ペアの被覆が三連単の正順でも true になり馬単券の的中と区別できない）を、ばんえいの `pair_in_tickets`（三連単の頭2頭または三連複を合わせた被覆）に読み替え。LOCAL は 2a4bdb24 | Drive 精読 q-1148 n347（2026-12-09） |

## Owner 決定 2026-12-07（表示・記録・送信の制御・昇格条件の読み替え。本番の点数・券面は不変）

| 項目 | 根拠区分 | 出典 |
|---|---|---|
| 中止レースへの送信停止（`run.calloff_probe`・`CalloffReader`、`source.parse_calloff_ban`：楽天の帯広の場別レース一覧と出馬表の中止告知 → ABANDONED） | Owner 決定（運用の制御。本番の点数・券面は不変） | Owner 2026-12-07 決定3、地方版 e6959ba9e3（12/06 高知・佐賀の取り止め後の送信） |
| 昇格条件の広がり（`registry.PROMOTE_SPREAD`：2開催期間以上かつ水分帯2つ以上。開催期間＝楽天の開催コードの開催回、水分帯＝engine.moisture_band） | Owner 決定（昇格条件「2場以上」の帯広1場への読み替え。PROMOTE の事前登録の数値は不変） | Owner 2026-12-07 決定8 |
| 区分の表示ラベル（`render.FORMALITY_LABEL`：ISSUE-DECLARED-FORMAL／REFERENCE-RENDERED） | Owner 決定（表示のみ。内部の判定値・券面は不変） | Owner 2026-12-07 決定9、11/23 ChatGPT 反省 P0-1（v4.0 の5 Gate の自己表示を v3.7-BAN Rev.2 の84 Gate 認証と読ませない） |
| 役割の組の外の券・未採択の組の理由コード（`tickets.removed_ext`、`review.role_receipt_audit` の outside_reasons・not_selected_reasons） | 監査記録（記録のみ・券面不変。207 券面で SHA 一致を確認） | Owner 2026-12-07 決定10、12/02 司令部3 BAN-ROLE-RECEIPT-AUDIT-r1（PR #578 の構造監査） |
| 厳密な役割の組の境界（`tickets.strict_structure`：P3 の旗が空で券面の組み立てが全馬で代わるとき UNRESOLVED、厳密な組が非空なら PASS-STRUCTURE-ONLY。正式 PASS ではない） | 監査記録（記録のみ。G-FREEZE・券面・30点上限・券面SHA は不変。保存済み 207R では P3 空・厳密な組が空のレースは 0R） | ばんえい司令部3 2026-12-07 非開催日検収 §4（Drive q-1121、合成 fixture で G-FREEZE の誤 PASS を再現）。正式なゲートへの接続は Owner 判断 |
| 集合差と勝ち順位不変の記録（`tickets.strict_structure` の set_mismatch・strict_only・compiler_only、`registry.compare` の winner_rank_invariant と improvement_status の「勝ち順位不変（今の条件では昇格できない構造）」表示） | 監査記録（記録・表示のみ。昇格判定・G-FREEZE・券面・30点上限・券面SHA は不変。目的別の評価区分は OD-BAN-20261208-OBJECTIVE-CLASS で Owner 2026-12-15 に決定、下の行） | ばんえい司令部3 2026-12-08 非開催日検収 §2-2・§3（Drive q-1147） |
| 影の候補の目的別の昇格・引退（`registry.OBJECTIVE_CLASS`・`objective_of`・`objective_eval`：券面〔tpatch だけ〕は純収支の差の開催日ブロック・ブートストラップ、2・3着の捕捉〔SECOND_EVAL・MARKET_W_PLACE だけ〕は3着内捕捉の差を主要評価にし、勝ち順位・回収率の悪化しない条件つき。100R・2開催期間・水分帯2つ・alpha/候補数は従来と同じ。2026-12-15T23:00+09:00 より後に発走したレースだけで数え、引退も目的別の R で判定。勝ち順位の候補は従来の PROMOTE のまま） | 昇格の手続（本番の数値・券面・30点上限は手で変えない。昇格は従来どおり registry の自動昇格の仕組みを通る） | Owner 2026-12-15 22時台「2a」（OD-BAN-20261208-OBJECTIVE-CLASS、ばんえい司令部3 2026-12-08 §3 の提案） |
| 厳密な前向き比較の検収（`registry.strict_forward_reasons`／`strict_forward_summary`：事前登録〔queue の commit 時刻、無ければ registry 登録〕≤ 凍結 < 発走 をオフセット付き日時で、候補・本番の設定の指紋一致も求める。`compare` に strict_forward_n・legacy_forward_n・legacy_reasons、improvement_status に表。counts_forward・昇格判定は不変） | 監査記録（記録のみ。昇格判定・券面・30点上限は不変） | ばんえい司令部3 2026-12-09 非開催日研究 §3（Drive q-1149）。合成12例で現行の厳密期待との相違7例を再現。12/06 までの実記録で AXIS2 96R のうち STRICT 48R・LEGACY 48R（11/30 より前の影に凍結時刻・指紋が無い）。厳密な数え方への切り替えは OD-BAN-20261209-STRICT-FORWARD（Owner 判断） |

## 1. 情報の取り出し

| 情報 | 取り出し方 | 根拠 | 既知の弱点 |
|---|---|---|---|
| 楽天 出馬表 | 重量・騎手・馬体重・近5走（走破タイム・着順・人気・クラス・RACEID） | 実装（テストあり） | 人気上位馬の「人気」が欠ける→オッズ順で補完（11/21修正） |
| 水分ボンバー | 近走・馬場・平均指数、当日のレース別馬場水分 | 実装 | 指数の作り方は非公開（外部の黒箱） |
| キンタロー | 5段階評価、近3走の区間秒数・丸数字・短評・水分、近5走のクラス、各馬の短評、推奨ボックス（COM・記者2名） | 実装 | 丸数字の意味は**仮の読み方**（1つ目=道中位置、2つ目=第2障害位置）。短評はCCI-Bへ、クラスは昇級/降級へ、推奨ボックスは証拠と影の候補式 PICKS |
| 競馬ブック | 短評・厩舎の話・ポイント・TM印 | 実装 | TM印は記録のみ |
| NAR公式 | 2023-01〜前月末の全レース（着順・タイム・重量・水分・馬体重・騎手） | 実装 | 当月分は Owner がZIPを置くまで欠ける |

## 2. 点数への変換と個別指数

| 指数 | 入力 → 点数 | 根拠 |
|---|---|---|
| 自前スピード指数 | タイムを重量・水分・水分²・2歳・月・クラスで回帰補正、80−10×残差/SD | 過去検証（2026年より前で推定、2026年で確認） |
| BSI | 近走0.40／馬場0.35／平均0.25 の加重平均 | 初期設計（Owner 11/19 暫定） |
| 水分ボンバー比率 | 自前指数と 30% で混合 | 初期設計（Owner 11/18） |
| ISV-B・LIS-B | 3指数の幅の段階 | 初期設計 |
| BTA-B | 第2障害区間秒数の段階（15–18 +6 … 35以上 −6） | 初期設計（11月 69R は単調。12月 36R で向きが消え KAP が検知、完全除外の影 KCP_ABLATE_bta_FULL で検証中、12/06） |
| MPA-B・BRS-B | 丸数字の位置変化の段階 | 初期設計＋**仮の読み方** |
| WDA-B・FLA-B | 斤量差の段階、二重計上なし | 初期設計 |
| JBR-B | 障害巧者騎手が前提、1つ+2.5／複数+4.5 | 初期設計（中央値）＋仮の基準（騎乗100回・上位25%） |
| ADF-B | 乾燥前提の5項目、3項目以上で −6 | 初期設計（中央値） |
| BWL-B | ±0.8%中立、好走レンジ外＋悪化根拠2つ以上で減点 | 初期設計＋仮の基準（連敗=近2走4着以下） |
| CPU-B | 昇級初戦で連勝なしは −1.5 | 初期設計 |
| CCI-B | 競馬ブック（短評・厩舎の話・ポイント）＋キンタロー短評のキーワード帯域 | 初期設計（キーワード表は実装時の仮置き） |
| CPU-B | 前走クラス（キンタロー→楽天→NAR）と今回クラスで昇級初戦 | 初期設計 |
| 軽馬場/重馬場評価 | 当日の水分帯に合う方を記録 | 証拠のみ（影の候補式 TRACKFIT） |
| 想定ペース | 逃げ2頭以上かつ先行可能が半数以上でH | 仮の基準 |
| DCR-B | 10項目の充足 | 初期設計 |

## 3. 合成と役割

| 段 | 内容 | 根拠 |
|---|---|---|
| TPI | BSI＋各補正（範囲の中央値） | 初期設計（Owner 11/19 中央値で開始） |
| 1着・3着内・穴の3順位 | win/place/hole score の式 | 初期設計（係数 0.5・+2・+3 は実装時の仮置き） |
| W/P2/P3 | 順位の段で付与 | 初期設計 |
| 5-1/5-2/POF/MOP/PHV/PCH | 本命禁止・最低▲・2列目 | 初期設計（効果は条項どおり、区切りの一部は仮の基準） |
| 本命禁止が出走の半数以上のときの◎（`engine.NO_HONMEI_MAJORITY_IGNORE`、本番 True＝2026-12-05 #606 の P0 修正。影の FD_MAJORITY は本番と同じ券になり閉じた） | 半数以上が禁止なら勝ち順位1位（全頭禁止の従来の扱いに揃えた） | 2026-12-04 11R 反省（結果を使わない構造の点検）で不連続を P0 と裁定。影の比較を経ていない構造の修正で、効果は未検証（12/05：7・11・12R で働き、12R は◎が変わって1着、1例） |

## 4. 買い目

| 段 | 内容 | 根拠 |
|---|---|---|
| 型（精選・標準・波乱保全） | ASI・AKI で選ぶ | 初期設計（BAN-CAP） |
| 30点上限・毎レース購入・三連複/三連単 | | Owner 決定 |
| 直前見直し（Rev2） | 変化があるときだけ修正版 | 地方版と同じ型（Owner 11/21） |

## 5. 弱点の優先順位（P0 → P1 → P2）

1. **キンタロー丸数字の仮の読み方**：MPA/BRS が順位を大きく動かす。候補 `NOPOS` と比べる
2. **合成式の係数（0.5・+2・+3）**：根拠が最も薄い。次の登録で候補を追加する
3. **BSI の重みと水分ボンバー比率**：候補 `BSI_EQ`・`BSI_REC`・`SBO0`・`SBO60`
4. **仮の基準**：候補 `CUTS_ALT`
5. **市場（人気）を使わないこと**：NAR検証では1番人気の勝率35.7%。候補 `MKT30`・`MKT50`
   → **2026-12-12 20:13 に `MKT50`（MARKET_W=0.5、勝ち・複勝の順位に人気を50%混ぜる）が自動昇格**（108R・勝ち馬の評価順位 平均 −0.565・上側 −0.093・3着内の捕捉 +0.139・最高1本除く回収 52.1%→62.0%・2開催期間・MID/WET）。根拠区分は「初期設計」から「前向きの影の比較（自動昇格）」へ。本番の版名 `KM-BAN-v4.0-static-r1+MKT50@20261212`、戻し先 `PREV`（昇格前の本番）が影で比べられる。
6. **人気＋新聞の見立ての重なり**：11/22 に人気1-2番・推奨3名一致の馬が勝ち順位で大きく沈む例（1R・2R・9R）。候補 `MKT30_PICKS`（11/22夜に追加）
7. **丸数字の後退減点（MPA_BACK/BRS_BACK=−2）**：11/23 時点（33R）で BRS 段階別の3着内率がほぼ平ら。候補 `POS_NOBACK`（11/23夜に追加）

検証の進み具合（2026-11-23 夜）：本番 KM-BAN-v4.0-static-r1（BASE）のまま。影の候補は最長 R24（昇格条件 100R に未達）で、昇格・戻す・引退なし。BTA-B の減点（攻略条項 BTA-B）は 33R の段階別3着内率が単調で、方向は結果と整合（根拠区分は「初期設計」のまま、R100 で再確認）。

- 組合せオッズの取得完全性（2026-12-03、B5 n264・Drive 精読「競馬AI開発 #29」）：`run.fetch_odds` が三連複・三連単 HTML のバイト長・sha256・tbody の閉じ・行数を `R<key>.odds.json` の `audit` に保存し、`review.odds_completeness` が C(n,3)/P(n,3) と件数照合（COMPLETE／NO_VOTE／UNVERIFIED／INCOMPLETE）。INCOMPLETE は投資割れ分析（LOW_PAYOUT_STRUCTURE）から外す（PR #591）。根拠区分：監査記録（証拠のみ・本番の点数と券面に影響しない）。
検証の進み具合（2026-11-29 夜）：本番 KM-BAN-v4.0-static-r1（BASE）のまま、formula_sha 3579c269394f。影の候補は最長 48R（昇格条件 100R に未達）で、昇格・戻す・引退なし。勝ち馬の評価順位で本番より良い方向は MKT50（48R で −0.542）・MKT30_PICKS（36R で −0.361）・MKT30／TRACKFIT（−0.271）。`EXACT_UNIV` は合計 20〜30点（同じ30点の比較でない）として KAG-BAN Purple が REJECTED（記録は残す）、狙いどおりの版 `EXACT_UNIV_FILL`（EXACT_PICK=UNIVERSE＋TRIO_FILL）を登録。根拠区分はすべて「仮置き／影で検証中」のまま。

新しい候補は `challengers.PREREG` に新しい登録日で追加し、既存の候補は書き換えない。落とした候補は `REJECTED` として残す。

検証の進み具合（2026-11-30 夜）：本番 KM-BAN-v4.0-static-r1（BASE）のまま、formula_sha 3579c269394f（ticketsの実装 sha は影の候補用の TRIO_FILL・EXACT_PICK 追加で変わったが本番の値は None のまま）。影の候補は最長 60R（昇格条件 100R に未達）で、昇格・戻す・引退なし。勝ち馬の評価順位で本番より良い方向は MKT50（60R で −0.483）・MKT30_PICKS（36R で −0.389）・MKT30（−0.283）。根拠区分はすべて「仮置き／影で検証中」のまま。

2026-12-05（Drive 精読・ばんえい 12/04 司令部3 LEVEL-3 監査 P0-1/P1）：本命禁止（5-2・MOP・POF・ADF）の頭数の境界（0・1・半数未満・ちょうど半数・n-1・全頭）を `tests/test_banei_v4_fd_majority_boundary.py` で固定。本番は「n-1頭禁止→唯一免れた馬が勝ち順位に関係なく◎、全頭禁止→勝ち順位1位」という不連続を残したまま（根拠区分は「v4.0 正本の規則／不連続の扱いは Owner 判断」）。影の FD_MAJORITY はちょうど半数から勝ち順位1位へ戻す。本番の値・券面・30点上限は不変。
2026-12-07（Drive 精読・B8 n336、12/05 司令部3 LEVEL-3 監査）：`challengers.honmei_rule_diff(root)` が #606（engine.NO_HONMEI_MAJORITY_IGNORE）の旧 False／新 True を全開催日の凍結済み合成値で再計算し、◎・券面が変わったレース・半数の1頭手前・規則の外の差を一覧化（PR #633）。11/21〜12/06 の105R：過半数 11R、◎変化 2R（12/04 11R 2→10、12/05 12R 8→6）、規則の外の差 0R。根拠区分：結果既知の参考値（前向きの比較・昇格には数えない、本番不変）。
2026-12-07（Drive 精読・B8 n335、12/04 反省会）：forward_oos_ban.md を registry.step の後の候補の内容・状態で書き直す（`review.forward_oos_md`、run.py が step の後に呼ぶ、PR #632）。根拠区分：監査記録（表示のみ、表の数字・本番・券面は不変）。

検証の進み具合（2026-12-05 夜）：本番 KM-BAN-v4.0-static-r1（BASE）、formula_sha 705d64da8208（#606 の本命禁止の過半数規則による。昇格ではない）。影の候補 26本は最長 84R（昇格条件 100R に未達）で、昇格・戻す・引退なし。勝ち馬の評価順位で本番より良い方向は MKT50（84R で −0.571）・MKT30_PICKS（60R で −0.517）・MKT50_CLOSE（24R で −0.583）、3着内捕捉は MKT_PLACE50（24R で +0.292）。116行目の「本番は不連続を残したまま」は #606 で解消済み（12/05 反省会で訂正）。

検証の進み具合（2026-12-06 夜）：本番 KM-BAN-v4.0-static-r1（BASE）、formula_sha 705d64da8208（変化なし）。影の候補 30本は最長 96R（昇格条件 100R に未達）で、昇格・戻す・引退なし。KCP-BAN が mpa・brs・wda（いずれも 100R 超で 3着内 AUC 0.50 前後）の重みを0にする影を自動登録し、queue に KCP_ABLATE_brs_FULL（#623）・KCP_ABLATE_bta_FULL（#629）を追加。勝ち馬の評価順位で本番より良い方向は MKT50（96R で −0.542）・MKT30_PICKS（72R で −0.472）・MKT50_CLOSE（36R で −0.278）、3着内捕捉は MKT_PLACE50（36R で +0.25）。

2026-12-10（Drive 精読 q-1151、司令部3 非開催日の全105R・30候補 Forward 証跡監査）：`strict_forward_summary` は BASE 行と候補行を別々に検査し、対として同じレース・同じ有効Rev・同じ凍結・同じ算式の版・同じ発走前入力か、重複が無いかを照合しない（司令部の新規 P0）。(1) 影の凍結（`run.freeze_receipt`→R*.shadow.json）に race_id・revision・formula_sha（formula_ledger）・input_sha（そのレースの出馬表・水分・情報の SHA256）を記録し、`review.shadow_metrics` の各行に写す。(2) `registry.pair_receipt_reasons` で対の結びつきを検査し、compare に pair_receipt_n・pair_receipt_reasons、improvement_status に「対の Receipt」の表を出す。根拠区分：監査記録（記録のみ。counts_forward・STRICT・昇格判定・券面・指数は不変。原本・Git 履歴・署名の認証は外部の責務で未実施）。12/10 以前の影には算式・入力の指紋が無いため全件未認証（司令部の「完全対比較 Receipt 認証 0件」と同じ）。tests/test_banei_v4_pair_receipt.py（合成14例）。

2026-12-11（Drive 精読 q-1153、司令部3 非開催日の次開催 SOURCE 準備監査）：Freeze Receipt の指紋の作用域不足（司令部の新規 P0）。(A) `formula_sha` は `formula_ledger.constants()` の列挙分だけを覆い、SECOND_EVAL・SECOND_P3_SAME_COUNT・NEP_RULE・MARKET_W_PLACE・MARKET_W_CLOSE・SINGLE_MODE・SINGLE_BUDGET・FORCE_TRIO_AXIS_STRUCTS 等やコードの変更を見ない → `formula_ledger.build` に `constants_all_sha`（engine・derive・tickets の全大文字定数）・`constants_outside_formula_sha`・`implementation_sha`（engine・derive・tickets・source・challengers のソース）を追加。(B) `input_sha` は card・水分・当該Rの feed だけで NAR 履歴・騎手集計・race_name を見ない → `run.freeze_receipt` に `derived_input_sha`（本番設定で作った `source.build_horses` の出力）と `race_name` を追加。(D) `feeds_present` は日単位 → 当該Rの `feeds_present_race` を R*.json と shadow.json に記録し、`intake` の FEED_ABSENT はそれがある記録ではそちらで判定（古い記録は従来どおり）。いずれも記録のみ：`formula_sha`・`input_sha` の意味、`pair_receipt_reasons`・counts_forward・STRICT・昇格判定・券面・30点上限は不変。旧記録は事後補完しない。テスト tests/test_banei_v4_receipt_scope.py。

2026-12-13（Drive 精読 q-1157、司令部3 2026-12-12 全12R個別反省 §4）：新 Receipt の `constants_all_sha` が同じ `implementation_sha` でもレース・Rev ごとに異なる（司令部は「動的状態・設定の範囲を次回精査」）。原因は `engine.SECOND_SOURCES`（lambda の辞書）を `repr` で指紋にしていたこと（関数のメモリ番地が入り、tick の別プロセスごとに変わる）。`formula_ledger.stable_value` で関数はソース・集合は並べた一覧・その他は番地を除いた repr にして、同じ定数なら同じ指紋にした。記録のみ：`formula_sha`（705d64da8208 のまま）・対の照合・counts_forward・STRICT・昇格判定・券面・30点上限は不変。12/12 以前の `constants_all_sha` はプロセスごとの値なので、定数の同一性の証拠には使わない（事後補完しない）。テスト tests/test_banei_v4_receipt_stable.py。

検証の進み具合（2026-12-13 夜）：本番 KM-BAN-v4.0-static-r1+MKT50@20261212（2開催日目）、formula_sha 705d64da8208（変化なし）。影の候補 34本＋戻し先 PREV は MKT50 のもとで 12R（昇格条件 100R に未達）、昇格・戻す・引退・不採用なし。根拠区分は MKT50 が「前向きの影の比較（自動昇格）」、ほかは「仮置き／影で検証中」のまま。

2026-12-14（Drive 精読 q-1195、司令部3 2026-12-13 全12R個別反省 §1・§5）：(1) 個票の `evaluation.ruleset` はコードの算式名（KM-BAN-v4.0-static-r1）のままで、自動昇格した本番（+MKT50@20261212）を Receipt からは区別できない（`evaluation.ruleset_version` には本番の版名がある）→ `run.production_receipt` で shadow.json に `production_version`・`production_config_sha`（BASE の config_sha と同じ指紋）を記録。(2) 日次の三連複の経路は着順どおり（1着∈W・2着∈P2・3着∈P3）で数えるため、12/13 4R の正解 2-8-10（10 W・2 P2・8 P3 で無順序の集合内、AXIS で未形成）を OUT_OF_ROLE と数えていた → `review.trio_in_unordered_universe` で `path_trio_unordered` を別に記録（12/13 の再計算は OUT_OF_ROLE 4・NOT_FORMED 4・SELECTED 4 で司令部の独立値と一致）。根拠区分：記録のみ（券面・点数・重み・閾値は不変、従来の path_trio の数え方も不変）。

検証の進み具合（2026-12-14 夜）：本番 KM-BAN-v4.0-static-r1+MKT50@20261212（3開催日目）、formula_sha 705d64da8208（変化なし）。影の候補は MKT50 のもとで 24R（昇格条件 100R に未達）、昇格・戻す・引退なし。NEP_TRIM を KAG-BAN Purple で不採用（36R 中 35R が本番と同じ券、影の候補 33本＋PREV に）。発走前 Red の規則は RULES_AT 2026-12-14T23:30 の新版で C1_MULTI_W_SINGLE_HEAD・C3_HUB_ALL_TRIO を不採用（100R 以上で倍率 1.01）。根拠区分は MKT50 が「前向きの影の比較（自動昇格）」、ほかは「仮置き／影で検証中」のまま。

2026-12-15（Drive 精読 q-1201、司令部20 地方 2026-12-14 全35R個別反省 P0-01）：地方の配信 Issue #424 が GitHub の 2,500 コメント上限で 403 になり、19R が締切前に届かなかった。ばんえいの配信 Issue #429（12/15 時点 251件、1開催日 約25〜30件）にも同じ上限がある → `run.post_issue_comment` で実行ごとに1回 Issue の残りを確かめ、2,450件以上・閉鎖・ロックなら同じ題名＋（続きN）の Issue へ移る。上限の 403 でも続きへ移って1回だけ送り直し、他の 403 は従来どおり記録して次の tick で再試行。根拠区分：配信の運用（予想・券面・点数・重み・閾値・30点上限は不変）。テスト tests/test_banei_v4_delivery_issue_rollover.py。

2026-12-18（Owner「２揃ったものだけ」、OD-BAN-20261209-STRICT-FORWARD）：影の候補の昇格・引退を STRICT（事前登録 ≤ 凍結 < 発走、候補・本番の設定の指紋一致）のレースだけで数える（`registry.STRICT_PROMOTE`）。LEGACY は件数を残す。対の Receipt は条件に入れない。PREV へ戻す判定は従来の数え方。根拠区分＝Owner 決定。保存済みの 141R（12/18 時点、現本番のもとの比較は 24R）に当てると、比較中の候補はすべて 24R→24R で判定の変化なし。

検証の進み具合（2026-12-19 夜）：本番 KM-BAN-v4.0-static-r1+MKT50@20261212（4開催日目、初めての水分 MID・開催期間 0419）、formula_sha 705d64da8208（変化なし）。影の候補 32本＋PREV は MKT50 のもとで 36R（全て STRICT・対の Receipt 整合、昇格条件 100R に未達）、昇格・戻す・引退・不採用なし。目的別（券面・2・3着）の判定は 12R から数え始め。根拠区分は MKT50 が「前向きの影の比較（自動昇格）」、ほかは「仮置き／影で検証中」のまま。review の一番の問題（primary）の選び方を直した（記録の分類だけ）。

検証の進み具合（2026-12-20 夜）：本番 KM-BAN-v4.0-static-r1+MKT50@20261212（5開催日目、水分 MID・開催期間 0419）、formula_sha 705d64da8208（変化なし）。影の候補 32本＋PREV は MKT50 のもとで 48R（全て STRICT・対の Receipt 整合、昇格条件 100R に未達）、昇格・戻す・引退・不採用なし。目的別（券面・2・3着）の判定は 24R。根拠区分は MKT50 が「前向きの影の比較（自動昇格）」、ほかは「仮置き／影で検証中」のまま。勝ち馬の評価順位で本番より良い方向は KCP_ABLATE_brs・brs_FULL・bta_FULL（−0.188）・SBO60（−0.167）・NOPOS（−0.146）で、どれも上側は 0 を超える。

2026-12-21（Drive 精読 HQ3_BAN_CP008、Issue #815）：記録専用の KSDF 探索（`ksdf_probe.races`）の入力判定を、結果を見る前に行う形へ直した。全馬の単勝が有限・1.0 以上で馬番が一意のときだけ標本に入れ、1頭でも欠ければ競走ごと保留（欠測馬を消してから上位3頭を確かめると、欠測馬の着順で標本が変わっていた）。第2版を指して rev2 ファイルが無いときは初版へ振り替えず REV2_MISSING で保留。予定・入力適格・保留理由・結果未結合・版の明示なしを数える。根拠区分＝研究（記録のみ）。本番の点数・券面・昇格判定には影響しない。

2026-12-21（Drive 精読 HQ3_BAN_CP009 の B9_HANDOFF＝#816 独立再試験の返却）：`ksdf_probe.races` の数え方を3点直した。(1) CLI の「予定」は結果条件（着順3頭以上・返還なし）を通過したレビュー数だったので、review_files・result_held（NO_ORDER／REFUND／ORDER_LT3）と分けて「結果条件の通過」と表示（予定数は出走予定台帳から別に数える）。(2) 版は整数の 1・2 だけを明示とし、文字列 "2"・小数・真偽値などは初版へ振り替えず REVISION_TYPE_UNKNOWN で保留。(3) 上位3頭が整数・相異・出走集合に属するかを結合前に確かめ、[1,1,3] は ORDER_DUPLICATE、文字列は ORDER_NOT_INT で保留（出走外の馬番は従来どおり結果未結合）。data ブランチ output_ban 167R で新旧とも 167R（差 0）。根拠区分＝研究（記録のみ）。本番の点数・券面・昇格判定には影響しない。

2026-12-21（Drive 精読 HQ3_BAN_CP010、Issue #824・#823）：(1) BAN-MG（spec 第5章「水分差0.8ポイント以上または乾燥帯↔湿った帯の横断」）の差を十進で比べるようにした（`run.ban_mg`）。2.4−1.6 が二進浮動小数で 0.7999… になり、0.0〜6.0 の格子で差がちょうど 0.8 の 106 組中 58 組を取りこぼしていた。正本の定義どおりの実装への修正で、定義・閾値は変えない。根拠区分＝正本（実装の修正）。(2) 記録のみ：直前見直しで Rev2 を有効にした後に配信の受領が無いとき `check10.rev2_delivery_unconfirmed`、判定 KEEP（CHECK_FAILED）と有効版 Rev2 が食い違うとき `effective_conflict`、送信直前に締切を過ぎていたとき `send_after_cutoff(_rev2)` を記録し、有効版 Rev2 が未受領のまま締切を迎えたら REV2_NOT_DELIVERED を警告。精算結果に `rev2_delivery`（CONFIRMED／UNCONFIRMED）を足した。精算・PFS・券面・送信の可否は変えない。根拠区分＝監査（記録のみ）。

2026-12-22（Drive 精読 HQ3_BAN_CP012、B12_PAIRING・B12_HMECH・TRANSITIONS）：(1) 結果既知の参考値 `challengers.reference` に `production` 引数を足し、渡すと BASE＝本番、候補＝本番の上に候補の差分を重ねた実効設定（影の運用 `run_all` と同じ物差し）で比べる。結果に `base_is_code_default`・`base_config_sha`・`cand_config_sha` を残す。HONMEI_NO_BAN の登録時の 177R 参考値は旧既定値（人気混合なし）どうしの比較で、本番 MKT50 の上では回収 393,270→371,490円（−21,480円）だった（candidates_queue.json に `reference_note` として追記、what・config・why・登録時刻は不変）。(2) 反省会の P1:COMPRESSION_LOSS の evidence に段階 `stage`（REMOVED／NOT_FORMED／MIXED／OTHER）を足した（60R の既存ラベル8件は8件とも組み立ての時点で未生成）。id・数え方は不変。根拠区分＝研究・監査（記録のみ）。本番の点数・券面・昇格判定には影響しない。

2026-12-22（Drive 精読 HQ3_BAN_CP013 B13_837・GitHub #837）：影の候補 MKT30 の人気混合 `(1-w)*順位+w*人気` は浮動小数で比べるため、整数比 7r+3p で同点の2頭が 4.5 と 4.4999… に割れて「同点は入力順」と違う順になり、W・P2 の BUY（上位4）が変わることがある（架空8頭で再現、CP013 は既知177R中4件で勝順位、うち1件で組と点数まで変化）。新モジュール `blend_ties.decimal_ties` で浮動小数の順と十進（有理数）の順を作り、食い違いがあるときだけ `run_all` の候補要約に `decimal_tie` を記録する。人気50%・市場なしは浮動小数が正確なので常に空。どちらを定義とするかは決めず（OD-BAN-20261222-MKT-DECIMAL）、本番・候補の順位・券面・昇格判定は変えない。根拠区分＝監査（記録のみ）。

2026-12-22（Drive 精読 HQ3_BAN_CP014 B14_C838・GitHub #838 コメント）：十進同点の計測器 `blend_ties.decimal_ties` が例外を出すと `run_all` は黙って続け「食い違いなし」と区別できなかった。例外のときは候補要約に `decimal_tie_status='CHECK_UNAVAILABLE'`（例外本文は書かない）を残し、要約・券面・他候補の計算は続ける。上位4の集合が同じ（buy_changed=False）でも券面が変わる例があるので、食い違いは buy_changed に関わらず全部記録したまま（試験で固定）。根拠区分＝監査（記録のみ）。本番・候補の順位・券面・点数は変えない。

2026-12-22（Drive 精読 HQ3_BAN_CP015 CLAUDE_HANDOFF 1・2、B15_SELECTION）：(1) 十進同点の計測で「差なし」が無記録のままだと、機能導入前・混合なし・人気の欠け・検査不能と見分けられない。`run_all` は計測が通ったとき `decimal_tie_status`（CHECKED_DIFF／CHECKED_NONE／NO_MARKET／INPUT_MISSING）を必ず書き、古い記録は `blend_ties.record_status`（導入日 2026-12-22 より前は PRE_FEATURE、キーの無い以後の記録は NO_DIFF_LEGACY、候補の失敗は CANDIDATE_ERROR）と `status_counts` で読み分ける。(2) 結果既知の参考値 `challengers.reference` の集計に、当時の券面（BASE）と券種別点数・総額が同じ群 `same_stake` と変わった群 `stake_changed`（件数・投資・払戻・増減）を足し、`keep_rows=True` でレース別の行を返す。`same_stake_bridge(ref_a, ref_b)` が、同額群で比べたときの比較できる件数・片側だけ同額・両側共通（A−B）・どちらも外れた群を分ける（CP015：MKT30 の浮動小数 35R +35,060円／十進 34R −2,730円の逆転は 12/13 2R の 14→13点だけで、共通 34R の差は 0円）。根拠区分：地方・中央以外の外部研究（Astra HQ3_BAN）の引継ぎ → 反省会の物差し・証拠のみ。本番・候補の順位・点数・重み・券面は不変。

2026-12-22（Drive 精読 HQ3_BAN_CP016 B16_ARCHIVES・B16_CANDIDATE.diff・CLAUDE_HANDOFF 1、B5 n445）：影の候補と BASE の券面比較（`_metrics` の `tickets`、`differs`・`tickets_changed`）が三連単の記載順と三連複の組内の順を区別し、当時の影記録 1,104対中52対が同じ券面でも「変更」扱いになっていた。逆に馬単は比較に入っておらず、馬単だけ違う券面を同じと数え得た。`ticket_identity()`（三連複＝組内も昇順の集合、三連単・馬単＝向きを保った集合）に替えた。区分：証拠・影の計測のみ（精算・順位・本番の券面・重み・閾値は不変）。tests/test_banei_v4_ticket_identity.py。

2026-12-22（Drive 精読 HQ3_BAN_CP016 B16_BRIDGE・CLAUDE_HANDOFF 2、B5 n447）：同額群の分解 `same_stake_bridge` は2つの参考値の BASE が同じかを見ておらず、BASE の違う表を入れると両方に残る162Rで差0と出るのに BASE の額が83R・払戻が42Rで違った（架空の誤用例）。BASE の設定指紋（base_config_sha）が違えば `status='CROSS_CONFIG_INVALID'`、同じでもレースごとの BASE の投資・払戻が食い違う対は `base_mismatch` に外して数える。区分：証拠・影の計測のみ。

2026-12-22（Drive 精読 HQ3_BAN_CP017 B17_INTEGRITY・B17_CANDIDATE.diff・CLAUDE_HANDOFF 2、B5 n450）：`same_stake_bridge` は比較元の同じ（開催日, レース）の重複行を後勝ちで上書きして「OK」を返し、架空の2行で差が −500円にも 0円にもなった（既存の帳票での発生は未確認）。入口照合 `_bridge_index` を足し、重複・空の鍵・金額の型や負値・same_stake なのに BASE と候補の投資額が違う行・券種別点数の違う行・ヘッダ件数と行数の不一致があれば `status='INVALID_REFERENCE'`（理由つき）。`reference(keep_rows=True)` の行に券種別の形（shape_base・shape_cand）を残す。None は空として従来どおり。区分：証拠・影の計測のみ（精算・順位・本番の券面・重み・閾値は不変）。tests/test_banei_v4_bridge_integrity.py。

2026-12-22（Drive 精読 HQ3_BAN_CP018 B18_SHAPE・B18_SHAPE.diff、B5 n457）：`same_stake_bridge` の入口照合は形（三連複・三連単・馬単の点数と総額）の有無だけを見て、空の券種配分・真偽値や小数や文字列・負数・要素数違い・形の総額と行の投資額の食い違い・総額≠100円×点数合計を通していた（架空8例）。これらは `SHAPE_INVALID`。左右の参考値で BASE の投資・払戻が同じでも券種別点数が違う対（三連複26・三連単4 と 18・12 の型）は `base_mismatch` に外す。区分：証拠・影の計測のみ。
2026-12-22（Drive 精読 HQ3_BAN_CP018 B18_RECORD・B18_RECORD.diff・#849 の返却、B5 n456）：(n)(3) の開催日ごとの記録 `money_guard_by_day` は安全弁の登録境界を文字列で比べ、同じ瞬間のミリ秒表示を登録後に、UTC 表記の登録後を登録前に数えた（架空例。保存済みの 12/19〜21 の60件は UTC に直しても集計同一）。オフセット付きの時刻として比べ、時刻なし・オフセットなし・'-00:00' は数えずに `money_guard_time_invalid` として別に返す。(n)(4) の `split_record_gaps` は影の券・review の行が片側でも0件なら complete にしない（`has_rows` を併記）。判定（registry.money_guard）は変えていない。区分：証拠・影の計測のみ。tests/test_banei_v4_bridge_shape_record.py。

2026-12-27（Drive 精読 HQ3_BAN_CP020 P0-1、#871）：逐次補正 `_sequential_info` と資金の安全弁 `money_guard` の「登録後に発走」は ISO の文字列比較で、UTC 表記が混ざると数え方が逆転する（CP020 の反例：同時点の UTC 表記で 108→48 件）。`registry._later`・`clock_audit` で文字列と同じ時点としての比較のずれを数えて出力に記録（記録のみ）。判定と `counts_forward` は従来の文字列比較のまま（Owner 2026-12-18「counts_forward は不変」）。現在の記録は +09:00 で揃い mismatch 0。切り替えは Owner 判断（OD-BAN-20261227-CLOCK-INSTANT）。根拠区分：研究資料（HQ3 Checkpoint）由来の証拠計測。
2026-12-27（Drive 精読 HQ3_BAN_CP021 P0、#874）：`_pairs` も `counts_forward` の「凍結 < 発走」を文字列で比べるので、同じ時点でも表記が違う対は比較前に消え、#871 の `clock_audit` からは見えない（CP021 の反例：発走だけ UTC 表記で旧 MKT50 の比較 108→48、直近候補 1,980→0。実記録では 0）。`registry.pair_clock_audit` で両側の順位がある対の数・時刻不明・文字列と同時点比較のずれを数え、`compare` の結果に `pair_clock_audit` として n=0 の早期終了より前に記録（記録のみ）。判定は不変、切り替えは OD-BAN-20261227-CLOCK-INSTANT に含める。根拠区分：研究資料（HQ3 Checkpoint）由来の証拠計測。
2026-12-27（Drive 精読 HQ3_BAN_CP023 P0）：研究用の比較器 `ltr_nar.production_compare` は NAR 側の馬番が保存予想に含まれるかを片方向にしか見ず、予想側だけの馬・重複・同馬番の別馬（馬名・重量違い）が比較を通り得る（CP023 の検査：上位3頭以外を1頭落とした447通りで旧処理の勝ち馬順位の見かけの上昇126通り。実データでの発生は不明）。`pair_audit_reasons` で理由（missing_in_prediction・extra_in_prediction・dup_no_*・name_mismatch〔NFC 正規化後〕・load_mismatch）を数え、結果に `_pair_audit` として記録（記録のみ。比較の対象・順位・推論・昇格は不変）。根拠区分：研究資料由来の証拠（記録のみ）。
2026-12-27（Drive 精読 HQ3_FAMILY_GUARD03 §1）：`registry.pair_clock_audit`（#874）は発走または凍結が空の対で時刻判定を飛ばし、どの欄にも数えていなかった（GUARD03 の再計算：11/22・23・28・29 の MKT50・BASE 両側に凍結なし48件）。空の時刻は既知の時刻ではないので `clock_missing` として対ごとに1件数える（記録のみ。_pairs・counts_forward・strict・昇格は不変、OD-BAN-20261227-CLOCK-INSTANT は Owner 判断のまま）。根拠区分：研究資料由来の証拠（記録のみ）。
2026-12-27（Drive 精読 HQ3_BAN_CP025 P0-1）：研究用比較器の `ltr_nar.pair_audit_reasons`（#876）は重量を `int()` で切り捨てて比べるため 700.5 と 700 が一致扱いになり、数値化できない重量（"700kg" 等）では記録そのものが例外で止まる。片側の馬名空欄・同じ馬名が複数の馬番にある場合も判別できなかった（CP025 の反例：修正前 37 失敗）。`_audit_load`（正の整数と、それと同値な "700"・"700.0"・700.0 だけを有効とし丸めない）・`_audit_name`（NFC）で `invalid_load`・`missing_name`・`ambiguous_name`・`invalid_no` を理由として数える（記録のみ。比較・推論・候補・昇格は不変）。根拠区分：研究資料由来の証拠（記録のみ）。P0-2 の時刻を同じ瞬間として比べる再生器は #871・#874 の記録で足り、判定の切替は OD-BAN-20261227-CLOCK-INSTANT（Owner 判断）のまま。
2026-12-27（Drive 精読 HQ3_BAN_CP026 P0）：研究用比較器 `ltr_nar.production_compare` は保存予想の rows を辞書化してから `pair_audit_reasons` を呼ぶため、壊れた行（None・数値・空の名簿など）で例外になり、両名簿が空でも理由が空になった。また順位0が最良値として比較され得た（CP026 の合成注入：単独正順174件中131件で勝馬が首位に上がり得る。公開由来177件の対照では集計不変）。辞書化の前に名簿構造（`malformed_nar`・`malformed_prediction`・`invalid_no`）と `win_rank`・`place_rank` の全単射（1..頭数の重複なし整数）を検査し、不正な比較だけを `held_malformed` として保留・理由別に記録する。`challengers.reference_races` には任意の読取監査 `read_audit`（queue_error・bad_queue・bad_entry・file_missing・read_error・bad_result・bad_evaluation・revision_conflict・read）を追加（指定しない既定の標本・Rev2 選択・registry は不変）。比較・推論・候補・昇格は不変。根拠区分：研究資料由来の証拠（記録のみ）。
2026-12-27（Drive 精読 HQ3_BAN_CP035）：影の EXACT_COND（本番 None・キュー外）で三連単を圧縮後に選び直すと、外した組が `removed`（圧縮）にも「未形成」にも割り振れず、反省会の経路が誤る（CP035 の再生：175件で再選定で外した1,310組のうち役割内1,128組、外れた正解10件はすべて役割内）。`tickets` で再選定の前後を区別し `compression.exact.conditional_status`（RESELECTED・HELD_INPUT・NO_EXACT）・`universe_reselected_out`・`reselection`（added・dropped・restored）を記録、`review.drop_path` の経路に `RESELECTED_OUT:EXACT_COND`、段階に `RESELECTION` を追加。`exact_cond_scores` は非有限・不正な型・重複馬番・係数欠損で None（入力不成立時に再選定済みと表示しない）。研究用 `exact_cond_study.evaluate` は馬単の分母 `exacta_races`（三連単0点を含む）と `exact_zero_point_races` を記録。本番の券面・点数・EXACT_COND=None・候補登録は不変。根拠区分：研究資料由来の証拠（記録のみ、b35.traceA.patch を適用）。
- 組合せオッズの受信時刻（2026-12-28、n505・Drive HQ3_LOCAL_CP057 l71 の読み替え）：`run.fetch_odds` が券種ごとに要求開始 `requested_at`・受信完了 `received_at` を `audit` に残し、`review.odds_after_post` が受信（旧形式は保存時刻 `fetched_at`）が発走以降なら投資割れ分析から外す（ODDS_AFTER_POST、時刻を確かめられないときは ODDS_TIME_UNVERIFIED）。12/21 の12件はいずれも発走約6分前に保存（該当なし）。根拠区分：監査記録（証拠のみ・本番の点数と券面に影響しない）。
- 三連単の正解3頭の経路（2026-12-28、Drive HQ3_BAN_CP042・043 の経路分類の読み替え）：`review.failure_chain` に `exact_set`（HIT／SET_WRONG_ORDER＝同じ3頭の別の並びだけ買った／NO_SET＝正解の3頭の並びを1点も買っていない／None＝三連単なし）を追加。CP042 の後期60R（R2 基準）は NO_SET 31・3頭あり正順なし 4・配分0 7・順違い 5・正解 13 で、買い目だけで読めるのは NO_SET／順違い／正解の区別（候補内の配分0は候補表が要る）。根拠区分：外部研究（Astra、既知区間の再生）の分類の読み替え。証拠のみ（券面・点数・判定は不変）
- 同着時の三連単の正解3頭の経路（2026-12-28、Drive HQ3_BAN_CP044 b44_all_orders.patch をそのまま適用）：`review.exact_set_all` が払戻表の各成立着順ごとに最終の三連単券面を HIT／SET_WRONG_ORDER／NO_SET に分け、どれかで的中したか（any_hit）を記録する。従来の `exact_set`（表示着順）は残す。払戻表・出走表・券面の矛盾や同着の成立順が欠ける場合は HOLD（理由付き）、三連単0点は NO_EXACT_TICKETS（不的中扱いしない）。CP044 の60R では表示順と全成立順で判定が変わった実例は0件（12/19 10R の架空券面で反例）。`exact_set` の docstring の「NO_SET 31」は候補段階の数で、最終券面では NO_SET 41（R2 基準）なので注記を直した。根拠区分：外部研究（Astra、既知区間の再生）のパッチ。証拠のみ（券面・点数・判定は不変）
- 直前見直し後の公開の遅れ（2026-12-28、Drive HQ3_BAN_CP048 FG5）：`run.check10` は修正版の配信の後、同じ処理の中で証拠用の組合せオッズ（三連複・三連単、楽天の61秒間隔で約116秒）を取り、data ブランチへの公開はワークフローがばんえいの処理を終えてから行う。12/28 帯広5R は CHECK10 終了時点で締切まで111.307秒、オッズ2件の受信完了が締切の5.163秒後で、修正版の公開も締切を越えた（本人への配信 issue は締切内）。`review.check10_publish_lag` が修正版のレースで「オッズの最後の受信が締切以降か」を REV2_PUBLISH_BLOCKED／REV2_IN_TIME／REV2_NO_ODDS に分け、Rev1 のまま（NO_REVISION）と直前見直しの未実行（CHECK10_MISSED）は別に数える（日次の要約に1行）。取得の順番を公開の後へ回す変更（fg5_runner.patch の受領関数を含む）は本番の処理順に触れるため適用せず OWNER_DECISION。根拠区分：外部研究（Astra、当日記録の検算）の観測の読み替え。証拠のみ（券面・点数・配信・取得順は不変）
- 直前見直し後の公開の遅れの判定の厳密化（2026-12-28、Drive HQ3_BAN_CP050 fg7_review.patch をそのまま適用）：`review.check10_publish_lag` は三連複・三連単の両方の要求・受信と取得完了 `fetched_at` の順序を確かめ、片方の受信欠落・型不正・時刻矛盾（CHECK10 の開始＞終了、取得完了＜CHECK10 終了、対象発走時刻の不一致）は None（保留）。判定は取得完了が締切以後なら REV2_PUBLISH_BLOCKED。`left_after_fetch_s`・`basis`（both_receipts／legacy_fetched_at）・`publish_verified: False` を出し、公開・配信の成立の証明には使わない。根拠区分：外部研究（Astra、当日記録の検算と隔離改修）の採用。証拠のみ（券面・点数・配信・取得順は不変）
- 待ちの秒数の切り上げ（2026-12-28 反省会、P0）：`run.due_in` を切り捨てから切り上げ（math.ceil）に変え、`run.pre_window_wait` で窓（予想 T-35・直前見直し T-10）の5秒前以内に始まったばんえいの処理は開くまで待つ（ログ PRE_WINDOW_WAIT）。12/28 は 7・8・9・11・12R の処理が窓の1秒前に始まって何もせず終わり、予想の凍結が T-21〜24 に遅れた（締切超過なし）。本番の算式・券面は不変。算式の版 705d64da8208→4909fc6f4b94 は昇格ではなく、影の候補 HONMEI_NO_BAN の切替 `engine.NO_HONMEI_IGNORE_ALL`（本番 False）が算式の定数の一覧に加わったため（影の BASE は 12/28 の 12R で本番と同じ券）。
- 判定は丸める前の残り時間で（2026-12-29、Drive HQ3_BAN_CP052 b52_clock.patch の run.py 部分を適用、PR #901）：`run.due_in`（待機）は切り上げのまま、`--guard` の判定（補完の秒数・引き継ぎ・夜の再推定）は `guard_state(precise=True)` の未丸めの残り時間を使い、補完の秒数は切り捨てる。`--budget-in`（作業可能秒数・切り捨て）を追加。ワークフローの `--budget-in` への切り替えは未適用（OD-BAN-20261229-WORKFLOW-BUDGET-IN）。根拠区分：研究（Astra 隔離修正の境界試験）→証拠・運転の安全側の修正。
- 最高配当を除く PFS の2定義（2026-12-29、Drive HQ3_BAN_CP052、PR #901）：`review.payout_robustness` に払戻だけ除く `pfs_without_top{n}_payout_only` を併記し、反省会の表示に「レースを投資ごと除く／払戻だけ除く」を明記（12/28 の 33.9% は丸めで両定義に一致）。証拠のみ。
- 同じ点数の無作為選択のヌルモデル（2026-12-29、Drive HQ3_BAN_CP064 の「生成候補から同数を一様に抜く対照」・HQ3_LOCAL_CP099 の全合法券からの同数抽出、地方版 `robustness.random_same_points` の読み替え）：`review.random_same_points` が券種ごとに 点数／全組合せ数（取消・除外を除いた頭数）× 払戻合計 で期待払戻を出し、反省会に期待PFSと実際のPFSを並べる（`random_same_points_summary`）。返還は控除しない概算、払戻表に券種が無いレースは数えない。根拠区分：過去の反省の物差し（証拠のみ、本番の点数・券面に影響しない）。
- 反省会の払戻表の入力保留（2026-12-29、Drive HQ3_BAN_CP065 の B66_REVIEW_HOLD.patch をそのまま適用）：買った券種の払戻表が無い・空・正の整数以外・番号重複・三連複の非昇順なら `review.ReviewInputHold` でその競走の反省を保留し、`review/input_hold.json` に記録、日報・期間集計は確定しない（部分集合で上書きしない）。原本が直れば再実行で `{"held": {}}` に戻る。`random_same_points` は壊れた表で例外を出さず実際額・期待額とも None。12/28 までの実データ 196R×3券種は全件正常で保留は起きない。根拠区分：過去の反省の物差し（証拠のみ、精算・配信状態・券面・点数に影響しない）。
- 配信の前後の時刻記録（2026-12-29、Drive HQ3_FAMILY_PFS_CP023 の f38_clock.patch をそのまま適用）：`run.deliver` が issue への送信の直前・直後のローカル時刻（マイクロ秒）、受信側の作成時刻、版、凍結時刻、券面SHAを `delivery_clock`／`delivery_clock_rev2` に記録する。12/29 帯広10R で凍結と受信側時刻が同じ秒に入り到着順を判断できなかったため。送信・締切判定・再試行・`delivered` の値は不変、時刻の取得に失敗しても None を記録し二度送らない。時計の同期や本人の受取は証明しない。根拠区分：研究（Astra 隔離修正の模擬送信試験）→証拠・記録のみ。
- 役割と同じ頭数の人気順対照（2026-12-30、Drive「ばんえい_20261229_全12R独立反省・改善指令（ChatGPT司令部）」§1 の「同じ候補頭数の人気順対照」、PR #916）：`review.role_set_coverage` に `pop_hit`（W/P2/P3 と同じ頭数を凍結時点の人気順に選んだときの捕捉）、`coverage_summary` に `pop_hit_rate`・`role_hit_on_pop_races`、日次要約に1行。12/29 の data で役割 W 6・P2 8・P3 11／人気順 5・8・10（11R）と文書に一致。根拠区分：外部（司令部の反省）の物差し。証拠のみ（券面・点数・重み・閾値は不変）。
- 世代（生年）の累計列（2027-01-03、Drive「ばんえい_20270102_反省会と全レース券面（Claude自動予想）」⑨・RED-3 の「2歳の事前固定は年が替わると同じ世代が3歳と表記され件数が増えない」）：`review.cohort`（生年＝開催年−レース名の年齢）を足し、累計の `period` が各反省に開催日を付けて（データのファイルは書き換えない）`condition_ledger` に `cohort` 列（世代（生年））を出す。12/29 の2歳と 1/2 の3歳が同じ「2024年生」で数えられる。根拠区分：自前の反省会（LEVEL-1〜2）の未解決事項 → 反省会の物差し・証拠のみ。年齢の列・事前固定（EXACT_2HEAD 2歳 20/30R）の定義・券面・点数・重み・閾値は不変。
