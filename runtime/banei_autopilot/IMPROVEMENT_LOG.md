# ばんえい版 改善記録（仮説 → 比較 → 未知のレースで検証 → 採用／不採用）

毎晩の反省・改善の作業が追記する。数値の変更は単日では行わない。候補は `challengers.PREREG` に登録して影で比べる。

| 日付 | レース | 区分 | 仮説 | 検証方法 | 状態 |
|---|---|---|---|---|---|
| 2026-11-21 | 全体 | P2 | キンタロー丸数字の仮の読み方（MPA/BRS）が順位を歪めている可能性 | NOPOS と BASE の勝ち馬評価順位をR30で比較 | 影で計測中 |
| 2026-11-21 | 全体 | P2 | 人気を使わないことで勝ち馬を取りこぼしている可能性（NARで1番人気勝率35.7%） | MKT30/MKT50 と BASE をR30（順位）・R100（PFS）で比較 | 影で計測中 |
| 2026-11-21 | 1,6,7,9R | P2 | 三連複は的中するが三連単で外す（EXACT断線4件） | 券種別PFSをR100で比較し、三連単の配分を Owner 判断 | 影で計測中 |
| 2026-11-21 | 2,7,8,9,12R | P1 | 役割の断線（勝ち馬W外1・2着P2外3＋9R 2着 win順位9位）の5頭中5頭が BTA-B 負側（−3が4頭、−6が1頭）。9Rの集計では BTA −3 の3着内率 4/11（36%）が BTA 0（5/26・19%）を上回り、第2障害区間秒数の減点が強すぎるか、区間秒数の読み取り（障害前後の境目）がずれている可能性 | R30到達時に BTA 段階別の3着内率・勝率を集計（BASEの記録だけで可能）。負側が0側を下回らなければ「BTA負側0」の候補式を Owner 承認後に新しい登録日で PREREG へ | 不支持（11/23・33R集計: 3着内率 −6 18%・−3 17%・0 29%・+3 34%・+6 43% と単調。減点の向きは結果と合う） |
| 2026-11-21 | 8R | P1 | 1番人気7番は TPI 2位なのに 1着順位8位・3着内順位8位（UNSTABLE と BTA −6 が勝ち順位で重なって減点）→2着でP2外。TPI上位馬が勝ち順位で大きく沈むと役割から抜ける | TPI順位と勝ち順位の差が5以上の馬の3着内率をR30で集計。MKT30/MKT50（人気を混ぜる）で同種の取りこぼしが減るかを影で比較 | 仮説・集計待ち |
| 2026-11-21 | 1,2R | C0-INFO | 1・2Rで人気の欠け（pop なし）が複数頭。2R勝ち馬5番（単勝4.0倍）も pop なし・TPI 6位で W外 | #447 のオッズ順補完で解消済みかを次開催日の R*.json の pop 欠けで確認 | 修正済み（確認待ち） |
| 2026-11-21 | 3〜5R | P0 | 14:07〜16:25 にランナーの記録が途切れ、3〜5Rが締切超過（コードではなくランナー停止＝Mac のスリープ等の疑い）。12Rの精算（20:13）は旧版コードで行われ result.json の first_failure_layer が全て ROLE（反省会は新しい判定で再計算済み） | 次開催日の autopilot_log の時刻の連続性を確認 | ランナー側（報告のみ） |
| 2026-11-22 | 1,2,9R | P1 | 人気1-2番かつキンタロー推奨3名一致の馬が勝ち順位で大きく沈む（1R 1着馬=人気2・勝ち順位9位でW外、9R 3着馬=人気1・9位でP3外、2R 3着馬=人気1・6位）。11/22の勝ち馬12頭中9頭が3番人気以内。市場と新聞の見立てが本番の順位に入っていないことが ROLE/P3 断線の一因 | 候補 `MKT30_PICKS`（人気30%＋推奨×1.5）を candidates_queue に追加し、MKT30・PICKS 単独と勝ち馬の評価順位・3着内捕捉を registry の昇格条件（100R）で比較 | 影で計測（候補追加） |
| 2026-11-22 | 4,5,7,9,11R | P1 | PAIR-P3-TERMINAL 5R：1-2着の組は券面にあるが3着馬が P3 外（3着馬の勝ち順位 6〜9位、4頭が人気5番以内）。3列目の幅が人気の中位馬を拾えていない | 既存の MKT30/MKT50・AXIS2 と新候補 MKT30_PICKS の3着内捕捉差を R30 で確認。改善がなければ3列目の頭数規則の候補を検討 | 仮説・集計待ち |
| 2026-11-22 | 10-12R | P1 | 5-2 強制降格が11Rで全10頭に付いた（展開H・先行多数などレース単位の条件が全馬に同時に当たる）。全馬に付くと◎は1着順位1位に戻るため本番の券面への影響はないが、区別の情報としては無意味 | 次の開催日以降、全馬 force_down のレースの頻度を集計。頻発すればレース単位の条件を数えない候補（名前付き定数を追加）を検討 | 仮説・集計待ち |
| 2026-11-23 | 1,7,8,10,12R | P1 | 3着内なのに W/P2/P3 のどれにも入らなかった馬7頭中6頭が BRS −2（障害後の順位後退の減点）。11/21〜23の33Rで BRS 段階別の3着内率は −2 31%・0 29%・+2 33%・+4 34% とほぼ平らで、後退の減点（と +4 までの幅）が区別の情報になっていない。MPA は −2 31%・0 37%・+1.5 26%・+3 23% | 候補 `POS_NOBACK`（MPA_BACK=0・BRS_BACK=0）を candidates_queue に追加し、registry の昇格条件（100R・勝ち馬順位・3着内捕捉）で BASE と比較。全廃の NOPOS（R24で勝ち馬順位 +0.04・捕捉 −0.125）との差も見る | 影で計測（候補追加） |
| 2026-11-23 | 5,6,8,11R | P1 | 勝ち馬W外4R（11R は1番人気が勝ち順位5位・8R は10番人気・6R は6番人気）。1番人気の取りこぼしは MKT 系で拾えるか | 既存の MKT30/MKT50/MKT30_PICKS の勝ち馬評価順位差（R24で −0.25〜−0.625）を R100 まで継続 | 影で計測中 |
| 2026-11-22 | 10-12R | P1 | （追記）全馬 force_down のレースは 11/21〜23 の33R中1R | 頻度が低いため候補化は見送り | 見送り |

## 2026-11-25 圧縮で消えた勝ち筋（ChatGPT 11/25 監査 P1-2 への対応）
- 区分: P1（Semantic→Capital の変換）
- 事実（11/21〜23 の33R、結果を知った上の集計＝参考値）: 着順の組が役割の全組合せ（W×P2×P3）にあったのは10R。そのうち30点への圧縮で三連単から外れたのが7R、三連複から外れたのが2R。三連単の的中は3R。
- 仮説: 取りこぼしの主因は「馬を見つけられない」ではなく「三連単の頭・並びの圧縮」。三連単の形（1-3-5）が勝ち筋を落としている。
- 検証方法: 影の候補 EXACT_BY_W・EXACT_2HEAD・AXIS2_EXACT_BY_W（11/22 登録）の compressed_out_exact と回収率を、registry の事前登録条件（100R）で本番と比べる。日次の要約に「圧縮で消えた勝ち筋」を毎日出す。
- 状態: 記録開始（本番の券面は変えない）

## 2026-11-25 理想化ギャップ分析の適用（ChatGPT 11/25）から影の候補を2つ追加
- NOMKT（予想ファースト・オッズセカンド）: 第1段階で人気・オッズを一切使わない。本番は MARKET_W=0 でも、人気・オッズが穴の加点・POF/MOP/PHV（本命禁止など）・AKI に入っている。検証: 勝ち馬の勝ち順位・役割捕捉を本番と100Rで比較。状態: 影の比較を開始
- EXACT_UNIV（Semantic→Capital）: 三連単の点数は本番と同じまま、W×P2×P3 の全組合せから強い順に選ぶ。保存済みの評価で 11/21〜23 を券面だけ組み直すと三連単的中 3R→4R・払戻 48,460→60,080円（結果を知った上の参考値、判断には使わない）。検証: registry の事前登録条件（100R）。状態: 影の比較を開始
- 採らないもの: 旧正本の84 Gate・実KRSへの接続と、それを満たさない予想の REFERENCE 降格（Owner 2026-11-24 判断 A：v4.0-BAN が正本）。見送り・予算変更（Owner 方針：毎レース購入。影の比較のみ）

## 2026-11-26 KCP-BAN（ChatGPT「KRS 較正計画 KCP v1.0」のばんえい分）P0 監査
- 前提: ばんえい v4.0 には KRS（展開シミュレーション）が無い（正本でも KRS-BAN は Engine NOT-RUN）。較正の対象は「指数の成分 → 1着/2着/3着の順位 → 役割 → 券面」の変換そのもの。CAL-02（係数）は registry の影の候補（SCORE・BANDS・BSI_W・SBO_SHARE・CUTS の近傍）で既に自動比較中。CAL-05（確率較正）は Owner 方針（確率・EV を出さない）のため研究も保留。
- B項目と現在の成分: B-01 重量＝wda・load／B-02 馬体重＝bwl・body_delta_pct／B-03 水分＝SBO・moisture・ADF（DRYのみ）／B-05・B-08 障害＝bta（キンタロー障害区間秒）／B-06・B-10 障害前後＝fades_after_barrier・front_type（キンタロー区間秒）／B-12 騎手＝jbr・jockey_changed_from（11/23〜）。B-04 発走後の位置・B-09 障害失敗・B-11 停止回数は取得元が無い（UNKNOWN、推定で埋めない）。
- CAL-01 の基準値（Baseline Error Report、11/21〜23 の33R、結果を知った上の集計＝参考値）: 3着内 AUC／1着 AUC は place_score 0.646/0.691、win_score 0.639/0.705、tpi 0.637/0.692、bta 0.598/0.621、cci 0.544/0.537、jbr 0.533/0.504、brs 0.521/0.564、mpa 0.483/0.491、front_bonus 0.481/0.552、wda 0.475/0.545。人気（市場）は 0.660/0.726 で、合成の指数より少し高い。bsi・idx・isv は公開記録から外しているため、Mac の非公開キャッシュを読む次の開催日の反省から測る。
- 仮説: 斤量（wda）・先行（front_bonus）・位置（mpa）は単独では識別力が無い（0.5 前後）。合成で効いているのは TPI の土台（BSI と思われる）と障害（bta）。検証方法: 成分の AUC を毎日の要約に出し、100R で 0.55 未満の成分は影の候補（その成分の重みを0にする）で比べる。状態: 記録開始

## 2026-11-26 KCP-BAN を永続運用に（Owner 21:25「KCP は永続的に実施」）
- 毎レース：review.component_auc で成分ごとの識別力（3着内/1着 AUC、人気の基準線つき）を記録（PR #501）
- 毎晩：registry.step が全期間の AUC を集計して improvement_status.md の「KCP-BAN」表を更新。100R 以上で 3着内 AUC が 0.55 未満の成分は「重みを0」の影の候補 KCP_ABLATE_* を自動登録（同時に最大3本、engine.COMP_W、本番はすべて1.0で TPI 不変）。比較・昇格・戻す・引退はほかの候補と同じ PROMOTE 条件
- 毎晩の反省タスク：KCP の表の動き（成分の AUC と人気との差）を報告し、この記録に月ごとの要約を残す

## 2026-11-26 KIEP-BAN（ChatGPT「指数進化計画 KIEP v1.0」のばんえい分）を永続運用に（Owner 21:43「永続的に実施」）
- P0 Formula Ledger: formula_ledger.py が engine・derive・tickets の定数から全成分の算式・係数・閾値・欠損時の扱い・接続先を組み立て、毎晩 output_ban/formula_ledger.json に書く。算式の SHA が変わった日を registry の formula_history に残す
- KIEP-03 成分の健康診断: 毎レース、成分ごとに 単調性（レース内で上位・中位・下位の3群の3着内率）・欠損率・成分どうしの順位相関（重複）・情報源の取得率を記録し、毎晩 improvement_status.md の「KIEP-BAN」表に出す
- 既存の仕組みとの対応: KIEP-02/04（変換・閾値・係数）＝registry の近傍候補（BANDS・SCORE・BSI_W・SBO_SHARE・CUTS）と候補キュー、KIEP-03/04（成分の除去）＝KCP_ABLATE_*、KIEP-06（総合）＝SCORE・MARKET_FREE・EXACT_* の影、KIEP-08（採否）＝registry.PROMOTE（自動昇格・戻す・引退）。KRS は v4.0 に無いので KCP×KIEP の4系列比較は指数のみ（B0＝本番、C1＝影の候補）
- 11/21〜23 の33R（参考値）: 単調なのは tpi・win_score・place_score・bta・cci・人気。単調でないのは mpa・brs・wda・front_bonus・lis。重複（|0.6| 以上）はなし（bsi は公開記録に無く、次の開催日から Mac の非公開キャッシュで測る）。情報源の取得率はキンタロー・水分ボンバー・競馬ブックとも 100%
- 取得元の無いもの（発走後の位置・障害失敗・停止回数）は UNKNOWN。平地の係数は使わない。確率・EV は出さない

## 2026-11-26 KDP・KSP・KAP（ChatGPT「五大知能計画」のばんえい分）を永続運用に（Owner 22:03「永続的に実施」、対象はばんえい版と確認）
- 既存で足りているもの: KDP-01 不確実性＝DCR・info_coverage（情報量別の成績）・C0-INFO・top2_gap、KDP-03 市場＝NOMKT/MKT30/MKT50 の影・market_drift・人気の AUC、KDP-04 条件付き役割＝failure_chain（HEAD-P2/PAIR-P3）・EXACT_BY_W/2HEAD/UNIV の影、KDP-05 変換＝funnel・compression_loss・axis_dependency、KSP-03 方式比較＝同じレース・同じ30点の影の候補、KAP-01 反実仮想＝層ごとの影（patch＝指数、tpatch＝券面、cuts＝変換、nopos）を発走前に凍結して比較、KAP-04 知識→実装＝drive_reading/ban_connect.md、KAP-05 研究の管理＝registry（重複は登録しない・引退も保存）、KAP-06 独立監査＝Drive の全レース記録 JSON（ChatGPT が再計算できる）
- 新しく足したもの（intel.py、毎晩 improvement_status.md に表）: KDP-02 レースの型（1着の点の上位差 4 以上で一強・二強・三強・混戦、事前固定）、KSP 仮想精算のリスク（最大ドローダウン・期間・連続不的中・的中赤字率・最高1本/3本を除く回収率・開催日単位のブロック・ブートストラップによる VaR/CVaR と仮想資金10万円の枯渇率、30開催日・種固定）、KAP-03 環境変化の検知（直近36R とそれ以前で成分の識別力 ±0.08・欠損率/情報源の取得率 ±0.15、72R から開始）
- 11/21〜23 の33R（参考値）: 一強13R は回収率170.2%・三連複8的中、混戦8R 61.8%、二強6R 60.2%、三強6R 0%。回収率92.4%（最高1本除く53.5%）、最大ドローダウン30,840円、連続不的中 最長8R、的中赤字 6/12R。3開催日しかないので仮想の枯渇率（54%）は目安にもならない
- 変えないもの: 毎レース購入・30点・三連複/三連単・確率/EV を出さない。KRS は v4.0 に無いので KRS 依存の比較は行わない。取得元の無い障害失敗・停止回数は UNKNOWN

## 2026-11-27 KAG-BAN（Blue・Red・Purple 三チーム統治、ChatGPT「KAG v1.0」のばんえい分）を永続運用に（Owner 22:49「永続的に実施」）
- 継承: Adversarial Governance BLUE / RED / PURPLE v1.0-CANDIDATE（2026-09、RED-1〜5 の五層・Purple の6裁定）。旧規程は CANDIDATE のまま正本へ昇格させない
- Blue＝既存の本番予想（engine・tickets）と結果後の反省（review）。作り直さない
- Red（発走前、LEVEL-1 機械検査）: governance.py の13規則（RED-1 情報6・RED-2 予測2・RED-3 役割2・RED-4 券面3、11/27 事前固定）を凍結記録だけで判定し R*.gov.json に保存。Blue の応答と Purple の裁定は規則ごとに事前固定。本番を変える裁定はしない（直前見直し Rev2・取消の反映は既存の仕組み）
- Red（結果後）: 発走前の指摘が実際の最初の断線と同じ層だったか（当たり）を数え、基準率との倍率を毎晩 improvement_status.md の「KAG-BAN」表に出す。100R 以上で倍率が1前後の規則は RED-5 で不採用の候補（規則を変えるときは新しい版）
- RED-5 Meta（毎晩）: 30R 以上本番と同じ券面しか出していない影の候補・同じ設定の重複・候補の数
- 独立性: ここは LEVEL-1 だけ。LEVEL-3（ChatGPT の独立反証）は Drive の全レース記録で行い、その指摘への応答（ACCEPT/REBUT/PARTIAL/EXISTING/UNKNOWN/OUT-OF-SCOPE）と Owner の判断をこの記録に残す。同じAIが三役を演じたものを独立監査と呼ばない
- 11/21〜23 の33R に当てはめた参考値（結果を知った後の再計算）: 騎手が空欄の馬がいる（E3）は7R で倍率2.36（11/23 11R の騎手変更のほか、1レース1頭ずつ騎手が空欄の例がある → 11/28 以降のデータで PR #470 の効果確認と合わせて調べる）。1着候補2頭以上なのに三連単の頭が1頭（C1）は全33R で倍率1.0＝今の券面の型そのもので見分ける力なし。人気上位3頭が役割外（R2）は11R で1.09

## 2026-11-28 馬単・三連単主戦／三連複保険（Owner 21:46「実装してください」、ChatGPT 指示書）を影の候補に
- tickets.SINGLE_MODE（本番 None）。予想（印・役割・順位）は本番と同じで、同じ30点の券面だけを組み替える。1着候補は W 全頭（◎固定にしない）、三連単の組は三連複で保護、余りは三連複へ
- 候補: SINGLE_A 馬単重点（馬単12・三連単8・三連複10）、SINGLE_B 三連単重点（6・16・8）、SINGLE_C レースの型で配分（一強→B、二強・三強→A、混戦→保護 8・8・14）。配分は 11/28 事前固定の研究用
- 精算: 馬単は楽天の確定払戻（EXACTA）で、券種別の投資・払戻を review の shadow に記録
- 購入方針（券種）の変更なので自動昇格しない（registry.OWNER_GATED）。100R の昇格条件を満たしたら OWNER_REVIEW として Owner の判断へ
- 保存済みの評価で 11/21〜28 の45R を券面だけ組み直した参考値（結果を知った上の再計算、判断には使わない）: 本番 77.1%（最高1本除く 48.4%）、A 73.6%（64.1%）、B 113.8%（81.5%）、C 101.2%（68.8%）。三連単の的中は本番3R→B 8R、馬単は B 11R
- 未実装（本番に入れる前に必要）: 馬単の発走前オッズの取得、配信の買い目ツリー（馬単の表示）、本番精算の馬単対応

## 2026-11-28 反省会（Blue・Red・Purple、Claude による LEVEL-1〜2、ChatGPT の独立反証 LEVEL-3 待ち）
- 実績: 12R すべて FORMAL・締切超過 0・警告 0（11R が直前見直しで Rev2、1R は変更なし）。投資 33,600円・払戻 11,560円・PFS 34.4%（最高1本除き 12.5%）。三連複 4的中（1・4・9・10R）・三連単 0。◎ 1着 2・3着内 8。最初の断線 EXACT 4・ROLE 4・HEAD-P2 1・PAIR-P3 3
- 集計の時刻差（コード欠陥ではない）: improvement_status.md（20:12）は 11/21〜23 の反省記録への診断欄の付け直し（21:37）より前に書かれたため、KCP・KIEP・KDP の表が 12R、情報源の取得率が 0.267 と出た。手元で同じ関数を 45R に当てると取得率は 3源とも 1.0。次の開催日の registry.step で自動で直る

| 日付 | レース | 区分 | 仮説 | 検証方法 | 状態 |
|---|---|---|---|---|---|
| 2026-11-28 | 1,4,9,10R | P1 | 三連複は当たり三連単を外した4Rはすべて券面の断線。1・4・10R は◎が2着で勝ち馬はW内（勝ち順位2〜3位）だが三連単の頭が◎1頭、9R は◎1着でも2着馬（P2）が三連単2列目の外。発走前 Red の C1_MULTI_W_SINGLE_HEAD が4Rとも当たり | 既存の EXACT_2HEAD・EXACT_UNIV・SINGLE_A/B/C と新しい EXACT_BY_W_FILL を registry の昇格条件（100R）で比較。新しい仮説の候補は作らない（研究の重複） | 影で計測中 |
| 2026-11-28 | 2,5,8,11R | P1 | ◎が3着外の4Rは三連複が全滅（軸依存の券 113点）。11R は1-2-8 の3頭とも役割内なのに◎抜きの組が無い | 既存の AXIS2（36R で回収率 29.5% 対 本番 50.8%、悪い）と SINGLE_* で比較中。1日の結果から◎抜きの線を足す候補は作らない（後知恵） | 影で計測中（既存） |
| 2026-11-28 | 2,3,5,8R | P1 | 勝ち馬W外4R。うち3Rは4番人気の勝ち馬が勝ち順位5〜9位、8R は1〜3着が全頭役割外で◎は9番人気（三強型） | 既存の MKT30・MKT50・MKT30_PICKS・PICKS（45R で勝ち馬の評価順位 −0.17〜−0.5）を 100R まで継続 | 影で計測中（既存） |
| 2026-11-28 | 全体 | KDP | 三強型が 8R で三連複 0・回収 0%（一強 19R は 136.0%） | 型ごとの配分は既存の SINGLE_C で比較。標本が少ないので型の定義は変えない | 影で計測中（既存） |
| 2026-11-28 | 全体 | KIEP | 45R で単調でない成分は brs・mpa・wda・lis・isv。lis は上位群の3着内率 0.279 が下位群 0.5 より低い（逆向き、26R）。wda（AUC 0.502）と front_bonus（0.505）は識別力がほぼ無く、両者の順位相関 0.604 で重複 | 100R で 3着内 AUC 0.55 未満なら registry が KCP_ABLATE_* を自動登録する（同時3本）。mpa・brs は NOPOS・POS_NOBACK で比較中。同じ狙いの候補は作らない | KCP の自動登録待ち |
| 2026-11-28 | 全体 | KAP | bsi・isv の欠損率 0.734 は 11/21〜23 の公開記録に非公開の値を入れていないためで、実際の欠損ではない。72R で KAP の窓がたまると欠損率の変化として FLAGGED になる見込み | FLAGGED が出たらこの理由かどうかを最初に確かめて報告する（intel.DRIFT の条件は変えない） | 監視 |
| 2026-11-28 | 全体 | 影の候補 | EXACT_BY_W は W3頭以上で三連単を外したあと三連複を足さず、11/23・11/28 の24R中22Rで 2〜7点しか買っていない（本番 27〜30点）。AXIS2_EXACT_BY_W も 11〜24点。説明文の「30点は三連複へ」を同じ点数で測れていない | 狙いどおりの版 EXACT_BY_W_FILL（tickets.TRIO_FILL、本番 None）を新しい登録日で追加。既存の2本は書き換えず、Purple が REJECT-WITH-REASON の候補として Owner に報告 | 候補追加 |

## 修復の効果確認

3開催日続けて再発なしなら確認済み。再発したら P0 として直す。

| 直した日 | PR | 何を直したか | 確かめ方 | その後の開催日での結果 | 状態 |
|---|---|---|---|---|---|
| 2026-11-23 | #470 | 出走取消を non_starters に、騎手変更を jockey_changed_from に | 全馬の jockey が空欄でない（発走前 Red の E3_JOCKEY_MISSING が出ない）、騎手変更の馬に jockey_changed_from、取消馬が non_starters | 11/28：114頭すべて jockey あり・E3/E4 0件・競走中止3頭は did_not_finish＝再発なし。11/29：115頭すべて jockey あり・E3/E4 0件、取消・騎手変更なし、競走中止3頭（5R 4番・6R 6番・8R 1番）は did_not_finish で返還なし（正しい）＝再発なし。11/30：220頭すべて jockey あり・E3/E4 0件、10R の出走取消2頭（3番・10番）は予想の時点で除かれ non_starters に入り返還 0（券面に無いので正しい）、1R の競走中止1頭は did_not_finish、騎手変更なし＝再発なし。12/04：234頭すべて jockey あり・E3/E4 0件、8R の出走取消（2番）は凍結前に除かれ non_starters・返還 0（正しい）、1R・5R の競走中止は did_not_finish、騎手変更なし＝再発なし。12/05：232行（初版・Rev2）すべて jockey あり・E3/E4 0件、9R の出走取消（1番）は non_starters・券面に無く返還 0（正しい）、騎手変更なし＝再発なし。12/06：218行（初版・Rev2）すべて jockey あり・E3/E4 0件、4R の出走取消（2番）は凍結前に除かれ non_starters・券面に無く返還 0（正しい）、3R の競走中止（3番、▲・券面にあり）は did_not_finish で返還なし（正しい）、騎手変更なし＝再発なし（2026-12-07 精読で訂正：当初「競走中止なし」と記載したが、全レース記録.json の R3 result.did_not_finish=[3]・着順8頭）。12/12：232行（初版・Rev2）すべて jockey あり・E3/E4 0件・騎手変更なし・取消なし＝再発なし。12/13：241行（初版・Rev2）すべて jockey あり・E3/E4 0件・騎手変更なし。6R の出走取消9番は凍結前に評価から外れ result.non_starters=[9]・券に無く返還 0、1R の競走中止6番（○）は did_not_finish で返還なし（正しい）＝再発なし。12/14：226行（初版・Rev2）すべて jockey あり・E3/E4 0件・騎手変更なし・取消なし。2R の競走中止7番（▲・券にあり）は did_not_finish で返還なし（正しい）＝再発なし。12/19：234行（初版・Rev2）すべて jockey あり・E3/E4 0件・騎手変更なし・取消なし。3R の競走中止9番、6R の競走中止4・5番は did_not_finish で返還なし（正しい）＝再発なし。12/20：223行（初版・Rev2、5R は初版だけ）すべて jockey あり・E3/E4 0件・騎手変更なし・取消なし。10R の競走中止8番（穴・券にあり）は did_not_finish で返還なし（正しい）＝再発なし。12/21：226行（初版・Rev2）すべて jockey あり・E3/E4 0件・騎手変更なし・取消なし。11R の競走中止5番（▲・券にあり）は did_not_finish で返還なし（正しい）＝再発なし。12/28：234行（初版・Rev2）すべて jockey あり・E3/E4 0件・騎手変更なし・取消なし・競走中止なし＝再発なし。12/29：198行（初版・Rev2）すべて jockey あり・E3/E4 0件・騎手変更なし。11R の出走取消7番は凍結前に評価から外れ non_starters=[7]・券に無く返還 0（正しい）、1R の競走中止3番（◎・券にあり）・3R の6番・4R の6番は did_not_finish で返還なし（正しい）＝再発なし。12/30：116頭すべて jockey あり・E3/E4 0件・取消/競走中止なし＝再発なし。1/2：230行（初版・Rev2）すべて jockey あり・E3/E4 0件・騎手変更なし・取消なし。競走中止 4R 7番・5R 10番・7R 3番（券にあり）・6R 5番・11R 5番は did_not_finish で返還なし（正しい）＝再発なし | 確認済み（8/3） |
| 2026-11-24 | #481 | レース別の未完了監視と警告（alerts） | 警告が実際の異常のときだけ出る | 11/28：alerts 0・異常 0。11/29：alerts 0、締切超過・配信遅れ・GOV_FAIL・ERROR・ban tick exit も 0＝再発なし。11/30：alerts 0、締切超過・配信遅れ・GOV_FAIL・ERROR・REVIEW_FAIL・IMPROVE_FAIL・ban tick exit も 0＝再発なし。12/04：alerts 0、締切超過・配信遅れ・GOV_FAIL・ERROR・REVIEW_FAIL・IMPROVE_FAIL・ban tick exit も 0＝再発なし。12/05：alerts 0、締切超過・配信遅れ・GOV_FAIL・ERROR・REVIEW_FAIL・IMPROVE_FAIL・ban tick exit も 0＝再発なし。12/06：alerts 0、締切超過・配信遅れ・GOV_FAIL・ERROR・REVIEW_FAIL・IMPROVE_FAIL・ban tick exit も 0。ただし 9R の直前見直しが実行の空白で黙って飛ばされ、警告の対象外だった（誤った警告ではなく、監視の穴）＝#628 で CHECK10_MISSED を警告に追加。12/12：alerts 0。13:34 の取消確認（calloff）で楽天への接続タイムアウト1件（SOURCE_HOLD、次の確認で回復・全レース FORMAL）は警告の対象外で正しい。締切超過・配信遅れ・GOV_FAIL・REVIEW_FAIL・IMPROVE_FAIL・ban tick exit 0＝再発なし。12/13：alerts 11件はすべて CHECK10_MISSED（1〜9・11・12R）。ログの実行の空白（13:34→13:50 など 5分超の空白が 13〜21時に約35回）が直前見直しの窓を覆った実際の異常で、誤報なし。締切超過・配信遅れ・GOV_FAIL・REVIEW_FAIL・IMPROVE_FAIL・ban tick exit 0＝警告は正しく働いた。12/14：alerts 0件。12R すべて直前見直し REVISION_2（CHECK10_MISSED 0）、締切超過・配信遅れ・GOV_FAIL・REVIEW_FAIL・IMPROVE_FAIL・ban tick exit 0＝異常が無い日に警告なし（誤報なし）。12/19：alerts 0件。12R すべて直前見直し実施、締切超過・配信遅れ・GOV_FAIL・REVIEW_FAIL・IMPROVE_FAIL・ban tick exit 0＝誤報なし。12/20：CHECK10_MISSED:05 の1件だけ（実際の異常、誤報ではない）。締切超過・配信遅れ・GOV_FAIL・REVIEW_FAIL・IMPROVE_FAIL・ban tick exit 0＝狙いどおり。12/21：alerts 0、締切超過・配信遅れ・GOV_FAIL・REVIEW_FAIL・IMPROVE_FAIL・CHECK10_MISSED・ban tick exit 0＝誤報なし。12/28：alerts 0、締切超過・配信遅れ・GOV_FAIL・REVIEW_FAIL・IMPROVE_FAIL・CHECK10_MISSED・ban tick exit 0＝誤報なし。12/29：alerts 2（CHECK10_MISSED:07・MISSED_DEADLINE:08）。どちらも実際の異常（Mac のランナーが 16:57〜18:03 止まった）で誤報なし。ただし 9〜12R の情報源の欠落（GitHub のランナーで収集ファイルと NAR 台帳が無い）は警告の種類に無く、発走前に知らせられなかった→本日の反省会PRで FEED_MISSING の警告を追加。12/30：警告は FEED_MISSING（1日1回、Mac 以外のランナーで収集ファイル・NAR 台帳なし）と CHECK10_MISSED:09（GitHub のランナーの実行の空き 18:10〜18:32）の2件で、どちらも実際の異常＝誤報なし。1/2：queue に alerts なし（実際の異常なし）＝再発なし | 確認済み（7/3）・監視の穴を #628 と 12/29 反省会PR で補修 |
| 2026-11-26 | #501・#507 | KCP-BAN（成分の識別力・外す候補の自動登録） | review の component_auc に bsi がある、improvement_status.md に KCP-BAN の表 | 11/28・11/29：12R すべて component_auc に bsi、表あり（11/29 は 57R）＝再発なし。11/30：12R すべて component_auc に bsi、表あり（69R）＝再発なし。12/04：12R すべて component_auc に bsi、表あり（81R）＝再発なし。12/05：12R すべて component_auc に bsi、表あり（93R）＝再発なし。12/06：12R すべて component_auc に bsi、表あり（105R）。mpa・brs・wda が 100R に達し KCP_ABLATE_mpa・brs・wda を自動登録（同時3本）＝狙いどおり。12/12：12R すべて component_auc に bsi、表あり（117R）＝再発なし。12/13：12R すべて component_auc に bsi、表あり（129R）＝再発なし。12/14：12R すべて component_auc に bsi、表あり（141R）＝再発なし。12/19：12R すべて component_auc に bsi、表あり（153R、bsi は 120R）＝再発なし。12/20：12R すべて component_auc に bsi、表あり（165R、bsi は 132R）＝再発なし。12/21：12R すべて component_auc に bsi、表あり（177R、bsi は 144R）＝再発なし。12/28：12R すべて component_auc に bsi、表あり（189R、bsi は 156R）＝再発なし。12/29：11R すべて component_auc に bsi、表あり（200R、bsi は 160R）＝再発なし。12/30：12R すべて component_auc に bsi、表あり（212R、bsi は 161R）＝再発なし。1/2：component_auc に bsi（12R）、KCP-BAN の表あり＝再発なし | 確認済み（7/3） |
| 2026-11-26 | #509 | KIEP-BAN（Formula Ledger・健康診断） | formula_ledger.json が毎晩更新、KIEP-BAN の表、component_health に bsi | 11/29：formula_ledger.json 20:27 更新（formula_sha 3579c269394f、変化なし）、表あり、12R すべて bsi の欠損 0＝再発なし。11/30：formula_ledger.json 20:28 に書き直し（内容は同じ、formula_sha 3579c269394f）、表あり（69R）、12R すべて component_health の bsi 欠損 0＝再発なし（11/28 の記録と合わせ3開催日）。12/04：formula_sha 3579c269394f（変化なし）、表あり（81R）、12R すべて component_health の bsi 欠損 0＝再発なし。12/05：formula_ledger.json 20:15 更新、formula_sha 3579c269394f→705d64da8208 に変化（#606 の P0 修正 engine.NO_HONMEI_MAJORITY_IGNORE=True による。昇格ではない＝下の #606 行で確認）、表あり（93R）、12R すべて component_health の bsi 欠損 0＝仕組みは再発なし。12/06：formula_ledger.json 20:13 更新（formula_sha 705d64da8208、変化なし）、表あり（105R）、12R すべて component_health の bsi＝再発なし。12/12：formula_ledger.json 20:13 更新（formula_sha 705d64da8208、変化なし。MKT50 の昇格は本番の設定〔registry の production.config・版名〕で、コードの定数は変わらないので formula_sha は動かない）、表あり（117R）、12R すべて component_health の bsi＝再発なし。12/13：formula_ledger.json 20:17 更新（formula_sha 705d64da8208 のまま、昇格なし）、表あり（129R）、12R すべて component_health の bsi＝再発なし。12/14：KIEP 20:10 更新、formula_ledger.json は内容が同じで差分なし（formula_sha 705d64da8208 のまま、昇格なし）、表あり（141R）、12R すべて component_health の bsi＝再発なし。12/19：formula_sha 705d64da8208 のまま（昇格なし）、表あり（153R）、12R すべて component_health の bsi＝再発なし。12/20：formula_sha 705d64da8208 のまま（昇格なし）、表あり（165R）、12R すべて component_health の bsi＝再発なし。12/21：formula_sha 705d64da8208 のまま（昇格なし）、表あり（177R）、12R すべて component_health の bsi＝再発なし。12/28：formula_ledger.json 20:12 更新、formula_sha 705d64da8208→4909fc6f4b94。昇格ではなく、影の候補 HONMEI_NO_BAN の切替 engine.NO_HONMEI_IGNORE_ALL（本番 False、12/21 b91d1ed）が算式の定数に加わったため。影の BASE は 12/12R で本番と同じ券（differs 0）＝本番の挙動は不変。表あり（189R）、12R すべて component_health の bsi＝再発なし。12/29：formula_ledger.json 20:43 更新、formula_sha 4909fc6f4b94 のまま（昇格なし）、表あり（200R）、11R すべて component_health の bsi＝再発なし。情報源の取得率 kintaro・keibabook 1.0→0.98（9〜12R の欠落）。12/30：formula_ledger.json 20:28 更新、formula_sha 4909fc6f4b94 のまま（昇格なし）、表あり（212R）、12R すべて component_health の bsi＝再発なし。取得率 kintaro・keibabook 0.98→0.925（今日の 12R 全欠落）。1/2：formula_ledger.json 20:02 更新・KIEP-BAN の表・component_health に bsi＝再発なし | 確認済み（7/3） |
| 2026-11-26 | #511 | KDP・KSP・KAP | review に structure、表あり | 11/29：12R すべて structure、表あり＝再発なし。11/30：12R すべて structure、表あり（69R）＝再発なし（11/28 と合わせ3開催日）。12/04：12R すべて structure、表あり（81R）＝再発なし。12/05：12R すべて structure、表あり（93R）＝再発なし。12/06：12R すべて structure、表あり（105R）＝再発なし。12/12：12R すべて structure、表あり（117R）＝再発なし。12/13：12R すべて structure、表あり（129R）＝再発なし。12/14：12R すべて structure、表あり（141R）＝再発なし。12/19：12R すべて structure、表あり（153R）＝再発なし。12/20：12R すべて structure、表あり（165R）＝再発なし。12/21：12R すべて structure、表あり（177R）＝再発なし。12/28：12R すべて structure、表あり（189R）＝再発なし。12/29：11R すべて structure、表あり（200R）＝再発なし。12/30：12R すべて structure、表あり（212R）＝再発なし。1/2：review に structure、KDP・KSP・KAP の表あり＝再発なし | 確認済み（7/3） |
| 2026-11-27 | #514 | KAG-BAN（発走前の機械反証） | 全予想レースに R*.gov.json、review に governance、KAG-BAN の表、締切・配信に遅れなし | 11/29：R*.gov.json 12/12・.rev2.gov.json 12/12、governance 12/12、表あり、凍結は発走の約31〜34分前（Rev2 は約9〜10分前）・配信は凍結の3秒以内、締切超過 0＝再発なし。11/30：R*.gov.json 12/12・.rev2.gov.json 12/12、governance 12/12、表あり、凍結は発走の 31.8〜34.7分前（Rev2 は約9分前）・配信は凍結の数秒以内、締切超過 0＝再発なし（11/28 と合わせ3開催日）。12/04：R*.gov.json 12/12・.rev2.gov.json 12/12、governance 12/12、表あり、凍結は発走の 31.7〜34.9分前（Rev2 は 8.2〜9.9分前）・配信は凍結の約3秒後、締切超過 0＝再発なし。12/05：R*.gov.json 12/12・.rev2.gov.json 12/12、governance 12/12、表あり、凍結は発走の 30.2〜33.9分前（Rev2 は約10分前）・配信は凍結の 2.0〜3.9秒後、締切超過 0＝再発なし。12/06：R*.gov.json 12/12・.rev2.gov.json 11/12（9R は直前見直しが実行されず Rev2 なし＝#628）、governance 12/12、表あり、凍結は発走の 31.4〜34.8分前・配信は凍結の数秒以内、締切超過 0＝再発なし。12/12：R*.gov.json 12/12・.rev2.gov.json 12/12、governance 12/12、表あり、凍結は発走の約32〜33分前（Rev2 は約9分前）、締切超過 0＝再発なし。12/13：R*.gov.json 12/12・.rev2.gov.json 1/1、governance 12/12、表あり、凍結は発走の約22〜34分前（実行の空白で遅れた回あり、5・12R は約22分前）、締切超過 0＝再発なし。12/14：R*.gov.json 12/12・.rev2.gov.json 12/12、governance 12/12、表あり、凍結は発走の 30.0〜35.0分前（Rev2 は 6.9〜9.9分前）、配信は凍結の数秒以内、締切超過 0＝再発なし。今夜 RULES_AT を 2026-12-14T23:30 の新版に（C1・C3 を不採用）。12/19：R*.gov.json 12/12・.rev2.gov.json 12/12、governance 12/12、表あり、凍結は発走の 31.7〜34.9分前（Rev2 は 7.3〜9.6分前）、締切超過 0＝再発なし。12/20：R*.gov.json 12/12・.rev2.gov.json 11/11、governance 12/12、表あり、凍結は発走の 32.2〜34.8分前（Rev2 は 6.9〜10.0分前）、締切超過 0＝再発なし。12/21：R*.gov.json 12/12・.rev2.gov.json 12/12、governance 12/12、表あり、凍結は発走の 25.7〜33.9分前（10〜12R はランナーの起動間隔で 25.7〜27.7分前、窓の中）・Rev2 は 7.3〜9.0分前、締切超過 0＝再発なし。12/28：R*.gov.json 12/12・.rev2.gov.json 12/12、governance 12/12、表あり。凍結は発走の 21.3〜34.9分前（7・8・9・11・12R は 21.3〜24.1分前：ばんえいの処理が窓の開く1秒前に始まって何もせず終わり次の実行まで約10分空いた。原因は run.due_in の切り捨てで、本日の反省会PRで修正）、Rev2 は 6.9〜10.0分前、締切超過 0＝狙いどおり（遅れは別の行で確認）。12/29：R*.gov.json 11/11・.rev2.gov.json 10/10、governance 11/11、表あり。凍結は発走の 31.0〜34.9分前（9R だけ 19.0分前：ランナーの再開が窓の途中）、Rev2 は 8.9〜10.0分前。締切超過 1（8R）は Mac のランナーの停止で、発走前の機械反証による遅れではない＝再発なし。12/30：R*.gov.json 12/12・.rev2.gov.json 11/11、governance 12/12、表あり。凍結は発走の 32.3〜34.8分前（9R 28.1・10R 26.2分前は GitHub のランナーの実行の空き）、Rev2 は 8.8〜9.9分前、締切超過 0＝再発なし。1/2：全12R に gov.json（初版・Rev2）、review に governance、KAG-BAN の表あり、予想・配信の遅れなし＝再発なし | 確認済み（7/3） |
| 2026-11-28 | 11/28 反省会PR（main では dcfcfdd に含まれる） | 影の候補 EXACT_BY_W が同じ30点で測れていない（TRIO_FILL を追加し EXACT_BY_W_FILL を登録） | R*.shadow.json で EXACT_BY_W_FILL の点数が 20〜30点（役割馬の組が尽きたらそこまで）、本番の券面 SHA・formula_sha が不変 | 11/29：24券面で 21〜30点（役割馬が6〜7頭で組が尽きたため）、本番 SHA・formula_sha 不変＝狙いどおり。11/30：12券面で 21〜30点（平均 26.1点、役割馬の組が尽きたため）、本番 SHA・formula_sha 不変＝狙いどおり。12/02 に EXACT_BY_W_FILL を Purple 自動裁定で不採用（#582）、以後の比較なし | 終了（不採用） |
| 2026-11-28 | #529 | 承認なしの改善（OWNER_GATED → PRODUCTION_SUPPORT、Purple の不採用を自分で実行） | registry に OWNER_REVIEW が出ない、条件を満たした候補が自動で昇格・引退 | 11/29：history に OWNER_REVIEW なし。100R に達した候補がまだ無く昇格・引退は該当なし（最長 48R）。11/30：history に OWNER_REVIEW なし。最長 60R で 100R の候補なく昇格・引退は該当なし。12/04：history に OWNER_REVIEW なし。最長 72R で 100R の候補なく昇格・引退は該当なし＝再発なし（3開催日）。12/05：history に OWNER_REVIEW なし。最長 84R で 100R の候補なく昇格・引退は該当なし＝再発なし。12/06：history に OWNER_REVIEW なし。最長 96R で 100R の候補なく昇格・引退は該当なし＝再発なし。12/12：history に OWNER_REVIEW なし。20:13 に MKT50 が承認なしで自動昇格（108R）＝昇格の実例を確認。ただし昇格直後の影の比較に混線（候補が本番の変更を含まない）を発見し #680 で修正。12/13：history に OWNER_REVIEW なし。MKT50 のもとで最長 12R、昇格・戻す・引退は該当なし＝再発なし。12/14：history に OWNER_REVIEW なし。MKT50 のもとで最長 24R、昇格・戻す・引退は該当なし＝再発なし。12/19：history に OWNER_REVIEW なし。MKT50 のもとで最長 36R、昇格・戻す・引退は該当なし＝再発なし。12/20：history に OWNER_REVIEW なし。MKT50 のもとで最長 48R、昇格・戻す・引退は該当なし＝再発なし。12/21：history に OWNER_REVIEW なし。MKT50 のもとで最長 60R、昇格・戻す・引退は該当なし＝再発なし。12/28：history に OWNER_REVIEW なし。MKT50 のもとで最長 72R、昇格・戻す・引退は該当なし＝再発なし。12/29：history に OWNER_REVIEW なし。MKT50 のもとで最長 83R、昇格・戻す・引退は該当なし＝再発なし。12/30：history に OWNER_REVIEW なし。MKT50 のもとで最長 95R、昇格・戻す・引退は該当なし（不採用は Purple の HONMEI_NO_BAN）＝再発なし。1/2：OWNER_REVIEW なし。MKT50 のもと 107R で昇格条件を満たす候補なし（昇格・引退なし）＝再発なし | 確認済み（7/3、昇格の実例 1） |
| 2026-11-29 | #535 | 全レース1つずつの反省（primary・condition・card.md・個別条件の成績） | 全レースに card.md・analysis.md、review に primary と condition、review_period_summary.md に「個別条件の成績」 | 11/29：**未適用**。#535 のマージ（19:01）より前にランナーのジョブが main を取り出しており、20:27 の反省は旧コードで動いた（card.md 0/12、primary・condition なし、個別条件の成績なし）。反省会が新しいコードで手元に作り直し（card.md 12/12・analysis.md 12/12 をデータへ）。新しいコードの tick で自分でやり直す review_stale を本PRで追加。11/30：**適用**。ランナーが 20:28 に card.md 12/12、review に primary・condition 12/12、review_period_summary.md に「個別条件の成績」。ただし 11/29 の review.json は旧コードのまま（反省会が card.md だけ作ったため review_stale が働かず）、個別条件の成績から 11/29 の 12R が抜けて 57R になっていた→本日の PR で再修正。12/04：ランナーが card.md 12/12、review に primary・condition 12/12、review_period_summary.md の個別条件の成績が 81R（69R＋12R）、反省会が analysis.md 12/12＝再発なし。12/05：ランナーが card.md 12/12、review に primary・condition 12/12、個別条件の成績が 93R、反省会が analysis.md 12/12＝再発なし。12/06：card.md 12/12、review に primary・condition 12/12、個別条件の成績が 105R、反省会が analysis.md 12/12＝再発なし。12/12：card.md 12/12、review に primary・condition 12/12、個別条件の成績が 117R、反省会が analysis.md 12/12＝再発なし。12/13：card.md 12/12、review に primary・condition 12/12、個別条件の成績が 129R、反省会が analysis.md 12/12＝再発なし。12/14：card.md 12/12、review に primary・condition 12/12、個別条件の成績が 141R、反省会が analysis.md 12/12＝再発なし。12/19：card.md 12/12、review に primary・condition 12/12、個別条件の成績が 153R、反省会が analysis.md 12/12＝再発なし。12/20：card.md 12/12、review に primary・condition 12/12、個別条件の成績が 165R、反省会が analysis.md 12/12＝再発なし。12/21：card.md 12/12、review に primary・condition 12/12、個別条件の成績が 177R、反省会が analysis.md 12/12＝再発なし。12/28：card.md 12/12、review に primary・condition 12/12、個別条件の成績が 189R、反省会が analysis.md 12/12＝再発なし。12/29：card.md 11/11（8R は予想なしで作られない）、review に primary・condition 11/11、個別条件の成績が 200R、反省会が analysis.md 12/12（8R を含む）＝再発なし。12/30：card.md 12/12、review に primary・condition 12/12、個別条件の成績が 212R、反省会が analysis.md 12/12＝再発なし。1/2：12R すべて card.md・analysis.md、review に primary・condition、個別条件の成績あり＝再発なし | 確認済み（5/3） |
| 2026-11-29 | #537 | レースの条件の読み取り（2歳の A-1〜D-8・産地限定・名前の中の「23歳」） | review の condition が正しい | 11/29：手元の作り直しで 12R すべて正しく読めた（R11 の重賞だけ誤り→本PRで修正）。ランナーは旧コード。11/30：ランナーの反省で 12R とも正しい（2歳 D-7→D、A1-1→A、レース名が「B2-4」だけでも B）。12/04：2歳 D-4→D・C-6→C・B-5→B、C1-10混合→C、「4歳以上牝馬選抜別定」はクラス表記が無く OTHER（誤読ではない）。12/05：C2-3→C・2歳 D-2→D・2歳 C-7→C・C1-1→C・B4-2→B・2歳 B-4→B・B3-7→B・2歳 A-4→A・B3-3→B・B2-2→B・A1-1→A・「B1-2」だけ→B と 12R すべて正しい。12/06：2歳 D-8→D・2歳 D-1→D・2歳 C-2→C・C1-3→C・2歳 B-3→B・B4-5→B・2歳 A-1→A・B3-6→B・B3-1→B・「オープン─2」→オープン・B1-5→B と 12R すべて正しい。12/12：C2-1→C・2歳 D-6→D・2歳 C-4→C・C1-7→C・C1-5→C・2歳 B-1→B・B4-4→B・2歳 A-3→A・B3-5→B・B2-3→B・B1-1→B・A1-2混合→A と 12R すべて正しい。12/13：C2-5→C・2歳 D-5→D・2歳 C-5→C・2歳 C-3→C・2歳 B-2→B・C1-9→C・C1-4混合→C・B4-1→B・B3-8→B・B1-3→B・「オープン─1」→オープン・B3-2→B と 12R すべて正しい。12/14：C2-6→C・2歳 D-7→D・2歳 D-3→D・C2-4→C・C1-6→C・2歳 B-6→B・2歳 A-2→A・B4-6混合→B・B3-9混合→B・B1-6混合→B・A2→A・B2-4→B と 12R すべて正しい。12/19：C2-4→C・2歳 D-2→D・2歳 C-2→C・2歳 B-5→B・2歳 B-3→B・C2-1→C・C1-9→C・C1-5→C・B4-2→B・B3-4→B・A2→A・「オープン-1」→オープン と 12R すべて正しい。12/20：C1-2→C・2歳 D-5→D・2歳 B-6→B・B4-5→B・B3-8→B・B3-2→B・2歳 B-1→B・2歳 A-1→A・B2-2→B・B1-3混合→B・A1-1→A・「オープン-2」→オープン と 12R すべて正しい。12/21：C2-3→C・2歳 D-6→D・2歳 D-1→D・2歳 C-4→C・C1-7→C・C1-1→C・B4-6→B・2歳 A-3→A・B3-9→B・B3-7→B・A1-2→A・B1-1→B と 12R すべて正しい。12/28：C1-6→C・2歳 D-4→D・2歳 C-1→C・C1-4→C・B4-1→B・2歳 B-4→B・B3-6→B・2歳 A-2→A・B3-3→B・B2-5混合→B・地吹雪賞 3歳以上選抜定量→OTHER・B1-4→B と 12R すべて読めた。12/29：C2-2→C・2歳 D-3→D・2歳 C-6→C・C1-10→C・2歳 B-2→B・C1-3→C・B4-3→B・B3-5→B・B2-1→B・ヤングチャンピオンシップ(BG2)→GRADED・B1-2→B と 11R すべて読めた。12/30：C2-6→C・2歳 D-8→D・2歳 D-7→D・2歳 C-5→C・2歳 C-3→C・C2-5→C・C1-8→C・B2-4→B・B4-4→B・B2-3→B・ばんえいダービー(BG1)→GRADED・B3-1→B と 12R すべて読めた。1/2：3歳戦（2・3・4・6R）は世代 3歳、重賞の 8R は GRADED＝再発なし | 確認済み（5/3） |
| 2026-11-29 | #541 | 影の候補の厳格な前向き比較（発走前凍結と設定の指紋） | R*.shadow.json の各候補に config_sha、review の shadow に frozen_at・differs | 11/29：マージ（21:47）が全レース後のため該当なし（ランナーの影の記録に config_sha なし）。次の開催日から。11/30：R*.shadow.json の 26候補すべてに config_sha（候補ごとに1種）、review の shadow に frozen_at・differs＝狙いどおり。12/04：R*.shadow.json の 26候補すべてに config_sha、review の shadow に frozen_at・differs＝狙いどおり。12/05：R*.shadow.json の 27（BASE＋26候補）すべてに config_sha、review の shadow に frozen_at・differs＝狙いどおり。12/06：review の shadow の全候補に config_sha・frozen_at・differs＝狙いどおり。12/12：review の shadow の全候補（35）に config_sha・frozen_at・differs・formula_sha・input_sha＝狙いどおり。12/13：review の shadow の全候補に config_sha・frozen_at・differs・formula_sha・input_sha＝狙いどおり。12/14：review の shadow の全候補（36）に config_sha・frozen_at・differs・formula_sha・input_sha＝狙いどおり。12/19：review の shadow の全候補（35）に config_sha・frozen_at・differs・formula_sha・input_sha＝狙いどおり。12/20：review の shadow の全候補（35）に config_sha・frozen_at・differs・formula_sha・input_sha＝狙いどおり。12/21：review の shadow の全候補（35）に config_sha・frozen_at・differs・formula_sha・input_sha＝狙いどおり。12/28：review の shadow の全候補（38＋BASE）に config_sha・frozen_at・differs・formula_sha・input_sha＝狙いどおり。12/29：review の shadow の全候補（38＋BASE）に config_sha・frozen_at・differs・formula_sha・input_sha＝狙いどおり。12/30：review の shadow の全候補（38＋BASE）に config_sha・frozen_at・differs・formula_sha・input_sha＝狙いどおり。1/2：STRICT 107R・対の Receipt 107＝再発なし | 確認済み（5/3） |
| 2026-11-29 | 11/29 反省会PR | ランナーが旧コードのまま反省した日を自分で直す（run.review_stale）・重賞の名前に「オープン」が付くとオープンと数えた | 次の開催日以降：精算済みの全レースに card.md、11/29 も次のジョブで card.md・primary・condition が付く。重賞（BG1〜3）は class GRADED | 該当なし（次の開催日から）。11/30：重賞なし（GRADED は該当なし）。review_stale は今日のレースでは不要だった（新しいコードで反省）。11/29 は card.md があったため働かず、review.json の primary・condition が無い場合もやり直す・累計で補う修正を 11/30 の PR で追加。12/04：重賞なし、review_stale は不要（新しいコードで反省）＝該当なし。12/05：重賞なし・review_stale は不要＝該当なし。12/06：重賞なし・review_stale は不要＝該当なし。12/12：重賞なし・review_stale は不要＝該当なし。12/13：重賞なし・review_stale は不要＝該当なし。12/14：重賞なし・review_stale は不要＝該当なし。12/19：重賞なし・review_stale は不要＝該当なし。12/20：重賞なし・review_stale は不要＝該当なし。12/21：重賞なし・review_stale は不要＝該当なし。12/28：重賞なし・review_stale は不要＝該当なし。12/29：11R の重賞 ヤングチャンピオンシップ(BG2) は class GRADED（オープンと数えない）、review_stale は不要＝狙いどおり（1/3）。12/30：11R の重賞 ばんえいダービー(BG1) は class GRADED、review_stale は不要＝狙いどおり（2/3）。1/2：8R の重賞 帯広記念(BG1) は class GRADED、review_stale は不要＝狙いどおり（3/3） | 確認済み（3/3） |
| 2026-11-30 | 本PR | 11/29 のように反省会が card.md だけ作り直した日は review_stale が働かず、review.json に primary・condition が無いまま累計（condition_ledger）から抜けた | review_stale が review.json の primary・condition も見る／累計の集計（review.period）で旧い反省の条件を R*.json の見出しから補う（データは書き換えない）。次の開催日の review_period_summary.md の個別条件の成績が全R数（69R＋その日）になる | 該当なし（次の開催日から）。12/04：review_period_summary.md の個別条件の成績が 81R（11/29 の 12R を含む）＝狙いどおり。12/05：review_period_summary.md の個別条件の成績が 93R＝狙いどおり。12/06：review_period_summary.md の個別条件の成績が 105R（クラスの合計 105）＝狙いどおり。12/12：review_period_summary.md の個別条件の成績が 117R＝狙いどおり。12/13：個別条件の成績が 129R＝狙いどおり。12/14：141R＝狙いどおり。12/19：個別条件の成績が 153R（クラスの合計 153）＝狙いどおり。12/20：個別条件の成績が 165R（クラスの合計 165）＝狙いどおり。12/21：個別条件の成績が 177R（クラスの合計 177）＝狙いどおり。12/28：個別条件の成績が 189R（クラスの合計 189）＝狙いどおり。12/29：個別条件の成績が 200R（クラスの合計 200）＝狙いどおり。1/2：12R すべて card.md＝再発なし | 確認済み（4/3） |
| 2026-12-04 | #605 | 結果既知の参考値の再計算（challengers.replay）が凍結時の本命禁止（5-2・MOP・POF）を落とし、81R 中 9R で本番の券面を再現できなかった | 開催の無い日の参考値で、BASE の再計算が凍結券面と全レースで一致する（12/04 時点 160券面で一致を確認） | 該当なし（次の開催日・開催の無い日の作業から）。12/05：開催日の夜は参考値の再計算を使わず該当なし。12/06：開催日の夜は参考値の再計算を使わず該当なし。12/12：開催日の夜は参考値の再計算を使わず該当なし。12/13：開催日の夜は参考値の再計算を使わず該当なし。12/14：開催日の夜は参考値の再計算を使わず該当なし。12/19：開催日の夜は参考値の再計算を使わず該当なし。12/20：開催日の夜は参考値の再計算を使わず該当なし。12/21：開催日の夜は参考値の再計算を使わず該当なし。12/28：開催日の夜は参考値の再計算を使わず該当なし。12/29：開催日の夜は参考値の再計算を使わず該当なし。12/30：開催日の夜は参考値の再計算を使わず該当なし。1/2：開催日の夜は参考値の再計算を使わず該当なし | 確認待ち（0/3、該当なし） |
| 2026-12-05 | #606 | 本命禁止（5-2・MOP・POF・ADF）が出走の半数以上なら◎は勝ち順位1位（12/04 11R の不連続、本番の算式が変わる P0） | 半数以上が禁止のレースで◎が勝ち順位1位、formula_ledger の版の変更が #606 だけで説明できる | 12/05：7R 初版（5/10）・11R（9/9）・12R（7/10）で◎は勝ち順位1位。12R は従来なら◎が 8番（勝ち順位2位・4着）のところ 6番（1着）になり三連複 1-4-6 的中（1例で効果の判断はしない）。formula_sha 705d64da8208（engine の実装 sha の変化は #606）。12/06：9R（5/10 が禁止）・11R（10/10、初版・Rev2）で◎は勝ち順位1位。formula_sha 705d64da8208 のまま（変化なし）＝狙いどおり。12/12：11R（9/10 が禁止）・12R（8/8）で◎は勝ち順位1位、formula_sha 705d64da8208 のまま＝狙いどおり。12/13：10R（Rev2、9/10 が禁止）・11R（9/9）で◎は勝ち順位1位、formula_sha 705d64da8208 のまま＝狙いどおり。12/14：11R（10/10 が禁止、初版・Rev2）で◎は勝ち順位1位、formula_sha 705d64da8208 のまま＝狙いどおり。12/19：11R・12R（どちらも 10/10 が禁止）で◎は勝ち順位1位、formula_sha 705d64da8208 のまま＝狙いどおり。12/20：10R（Rev2、6/10 が禁止）・11R（10/10）で◎は勝ち順位1位、formula_sha 705d64da8208 のまま＝狙いどおり。12/21：11R（8/8 が禁止）・12R（初版・Rev2 とも 8/10）で◎は勝ち順位1位、formula_sha 705d64da8208 のまま＝狙いどおり。12/28：10R（初版・Rev2 とも強制降格 9/10）で◎は勝ち順位1位の10、formula_sha の変化は #606 ではなく HONMEI_NO_BAN の定数の追加（#509 の行）＝狙いどおり。1/2：本命禁止が出走の半数以上のレース 3R（8R 7/7・10R 5/9・11R 10/10）で◎は勝ち順位1位（8R 5番・10R 1番・11R 2番）、算式の版は 4909fc6f4b94 のまま＝再発なし | 確認済み（4/3） |
| 2026-12-05 | 12/05 反省会PR | P1:COMPRESSION_LOSS の説明が、着順の組が組み立てで作られなかった（NOT_FORMED）ときも「30点への圧縮で外れた」と表示（12/05 11R は圧縮で外した券 0） | 次の開催日以降の card.md の P1:COMPRESSION_LOSS の説明が経路（NOT_FORMED／REMOVED）と一致、id と件数は不変 | 該当なし（次の開催日から）。12/06：4R・6R の P1:COMPRESSION_LOSS の説明が「組み立てで作られず（圧縮で外した券ではない）、三連複 NOT_FORMED・三連単 NOT_FORMED」と経路に一致、id・件数は不変＝狙いどおり。12/12：9R・12R の P1:COMPRESSION_LOSS の説明が「組み立てで作られず（圧縮で外した券ではない）」と経路 NOT_FORMED に一致、id・件数は不変＝狙いどおり。12/13：2R・11R の P1:COMPRESSION_LOSS の説明が「組み立てで作られず（圧縮で外した券ではない）」と経路 NOT_FORMED に一致＝狙いどおり。12/14：6R・9R の P1:COMPRESSION_LOSS の説明が「組み立てで作られず（圧縮で外した券ではない）」と経路 NOT_FORMED に一致＝狙いどおり。12/19：5R・12R の説明が「組み立てで作られず（圧縮で外した券ではない）」と経路 NOT_FORMED に一致＝狙いどおり。12/20：3R・11R の説明が「組み立てで作られず（圧縮で外した券ではない）」と経路 NOT_FORMED に一致＝狙いどおり。12/21：2R の説明が「組み立てで作られず（圧縮で外した券ではない）」と経路 NOT_FORMED に一致＝狙いどおり。12/28：5・6R の説明が「組み立てで作られず（圧縮で外した券ではない）」と経路 NOT_FORMED に一致＝狙いどおり。12/29：COMPRESSION_LOSS のレースなし＝該当なし。1/2：2・3・7R の COMPRESSION_LOSS は「組み立てで作られず（圧縮で外した券ではない）」と出た＝再発なし | 確認済み（4/3） |
| 2026-12-06 | #628 | 直前見直し（発走10分前〜6分前）の時間帯を実行の空白で逃すと、CHECK10 もオッズの取得も黙って飛ばされた（12/06 9R） | 次の開催日以降：全レースの queue の check10 に decision があり、逃した場合は MISSED_WINDOW・ログ CHECK10_MISSED・警告 CHECK10_MISSED が出て、発走前なら R*.odds.json がある | 12/12：12R すべて check10 に decision（REVISION_2 10・KEEP_REVISION_1 2）、MISSED_WINDOW・CHECK10_MISSED 0、全レースに R*.odds.json＝再発なし。12/13：12R すべて check10 に decision（REVISION_2 1・MISSED_WINDOW 11）。逃した11R はログ CHECK10_MISSED・警告 CHECK10_MISSED が出て、発走前に気づいた 2・3・5R は R*.odds.json を取得、発走後の 1・4・6〜9・11・12R は取得なし（正しい）＝記録・警告は狙いどおり。空白そのものはランナー側（同じワーカーの中央版の日曜処理と重なる疑い、コードでは直さない）。12/14：12R すべて check10 に decision（REVISION_2 12、MISSED_WINDOW 0）、全レースに R*.odds.json（発走の約7〜10分前の凍結）、CHECK10_MISSED 0＝再発なし（12/13 のランナーの空白は今日は出ず）。12/19：12R すべて check10 に decision（REVISION_2 11・KEEP_REVISION_1 1）、全レースに R*.odds.json、CHECK10_MISSED 0＝再発なし。5分超の実行の空白は 13〜21時に約34回あったが、#776（締切の保護）で窓の中の実行は保たれた。12/20：11R は check10 が REVISION_2、5R は窓 16:00〜16:04 を逃して MISSED_WINDOW・ログ CHECK10_MISSED・警告が出て、発走 3.6分前に R05.odds.json も取得＝記録・警告は狙いどおり（空白の原因は #776 の行）。12/21：12R すべて check10 に decision（REVISION_2 12）、MISSED_WINDOW・CHECK10_MISSED 0、全レースに R*.odds.json＝再発なし。12/28：12R すべて check10 に decision（REVISION_2 11・KEEP_REVISION_1 1）、MISSED_WINDOW・CHECK10_MISSED 0、全レースに R*.odds.json＝再発なし。12/29：7R が MISSED_WINDOW（17:15〜17:19 にランナー停止）→ check10 に decision MISSED_WINDOW・警告 CHECK10_MISSED:07・Rev1 が有効。見つけたのは発走後（18:04）でオッズは取らない（仕様どおり）。ほか 10R は check10 に decision（REVISION_2 9・KEEP_REVISION_1 1）＝狙いどおり。1/2：直前見直し 12/12R が窓の中（Rev2 T-8.9〜10.0、1R は変更なし）＝再発なし | 確認済み（4/3） |
| 2026-12-12 | #680 | MKT50 の自動昇格の直後、影の候補の設定がコード既定値からの絶対設定として当たり、人気を混ぜない候補（KCP_ABLATE_*・SINGLE_*・NEP_TRIM・AXIS2 等）が「候補の狙い＋MKT50 を外す」の比較になっていた（昇格すると MKT50 が黙って消える） | 次の開催日以降：R*.shadow.json の BASE の config_sha が sha({patch:{MARKET_W:0.5}})、候補の config_sha が本番＋差分の指紋、PREV だけが昇格前の本番（{}）。KCP_ABLATE_bta_FULL 等の影で人気が混ざっている（MKT50 と同じ向き） | 12/13：R*.shadow.json の BASE の config_sha c2ac18994ce9（{patch:{MARKET_W:0.5}}）、KCP_ABLATE_bta_FULL・SINGLE_A・NOMKT・MKT50_CLOSE は本番＋差分の指紋（MARKET_W 0.5 を含む）で effective_config の再計算と一致、PREV だけが昇格前の本番（44136fa355b3）＝狙いどおり。12/14：R*.shadow.json の BASE の config_sha c2ac18994ce9（MARKET_W 0.5 を含む本番）、PREV だけが昇格前の本番（44136fa355b3）で 12R すべて同じ＝狙いどおり。12/19：BASE の config_sha c2ac18994ce9、PREV だけが昇格前の本番（44136fa355b3）で初版・Rev2 の24件すべて同じ＝狙いどおり（3開催日）。12/20：BASE の config_sha c2ac18994ce9、PREV だけが昇格前の本番（44136fa355b3）で 23件すべて同じ＝狙いどおり。12/21：BASE の config_sha c2ac18994ce9、PREV だけが昇格前の本番（44136fa355b3）で 12R すべて同じ＝狙いどおり。12/28：BASE の config_sha c2ac18994ce9、PREV だけが昇格前の本番（44136fa355b3）で 12R すべて同じ＝狙いどおり。12/29：BASE の config_sha c2ac18994ce9、PREV だけが昇格前の本番（44136fa355b3）で 11R すべて同じ＝狙いどおり。1/2：昇格なし＝該当なし | 確認済み（4/3） |
| 2026-12-14 | #724 | 発走前 Red の規則 C1・C3 と影の候補 NEP_TRIM の不採用（governance.RULES_AT 2026-12-14T23:30、registry.OWNER_DECISIONS） | 次の開催日以降：R*.gov.json に C1・C3 が出ない、影の券に NEP_TRIM が無い、KAG-BAN 表に過去の記録が「不採用」で残る | 12/19：初版・Rev2 の 24件に C1・C3 なし（P2 8・C2 4・R2 2・P1 1）、影の候補 35（BASE・MKT50 を含む）に NEP_TRIM なし、表に不採用の2行が残る＝狙いどおり。12/20：23件に C1・C3 なし（C2 4・P2 2・R2 1・P1 1）、影の候補 35 に NEP_TRIM なし＝狙いどおり。12/21：初版・Rev2 の 24件に C1・C3 なし（C2 4・P2 2・R2 1）、影の候補 35 に NEP_TRIM なし、表に不採用の2行が残る＝狙いどおり。12/28：初版・Rev2 の 24件に C1・C3 なし（P2 8・C2 4）、影の候補 38 に NEP_TRIM なし、表に不採用の2行が残る＝狙いどおり。12/29：初版・Rev2 の 21件に C1・C3 なし（E1/E5/E6 各8・C2 6・P2 4）、影の候補 38 に NEP_TRIM なし、表に不採用の2行が残る＝狙いどおり。1/2：発走前 Red に C1・C3 の指摘なし＝再発なし | 確認済み（3/3） |
| 2026-12-18 | #776 | ばんえいの締切（予想 T-35・直前見直し T-10）を補完・再推定・ワークフローの引き継ぎでも見る（12/13 は直前見直しを 11/12R 逃した） | 全レースの check10 に decision、MISSED_WINDOW・CHECK10_MISSED 0、予想の締切超過 0 | 12/19：直前見直し 12/12R・予想 12/12R とも窓の中、MISSED_WINDOW 0＝狙いどおり。12/20：**再発あり**。予想 12/12R は窓の中だが、直前見直しは 5R を逃した（11/12R）。地方版の証拠の集計（約6分、15:58:31〜16:04:20）は締切の保護の対象外で、ばんえいの窓 16:00〜16:04 に重なった。地方側の a461eb7204（18:25 main、集計はばんえいの窓が22分以内なら待つ）で対応済み。その後の 10〜12R は窓の中。12/21：予想 12/12R・直前見直し 12/12R とも窓の中、MISSED_WINDOW 0＝再発なし（a461eb7204 の後の1開催日目）。12/28：直前見直し 12/12R とも窓の中・予想 12/12R とも窓の中だが、7・8・9・11・12R は窓の開く1秒前の起動で約10分遅れて T-21〜24 で凍結（12/21 の 10〜12R も同じ型）。原因は due_in の切り捨て→本日の反省会PRで再修正。12/29：Mac で動いた 1〜7R は予想 T-32.8〜34.9・直前見直し T-8.9〜10.0 で窓の中。7R の直前見直しと 8R の予想はランナーの停止で逃した（コードではない）、再開後の 9R は T-19.0、10〜12R は窓の中 | 再修正（a461eb7204、次の行で確認） |
| 2026-12-19 | #792 | 三連単の一覧に無い組を UNLISTED に分ける・2着同着の PLACE の物差しを成立した着順の平均に | 次の開催日以降：HTML が完全な欠けが UNLISTED、同着のレースの review の shadow に dead_heat_orders 2 | 12/19：ランナーの反省（20:18）は旧コード。反省会が 10R の PLACE の保存値だけを新しい式で測り直し（原本 R10.review.orig.json）。PLACE の候補 MKT_PLACE50・SECOND_SPLIT と本番の差は測り直しの前後で同じ（0.0・−0.1）＝今夜の判定への影響なし。12/20：一覧に無い三連単の組は 5R（2・3・4・5・8R、計28組）すべて UNLISTED・PARTIAL_OK、INCOMPLETE 0＝狙いどおり。同着は0R で該当なし。12/21：一覧に無い三連単の組は 4R（2・4・7・10R、計12組）すべて UNLISTED・PARTIAL_OK、INCOMPLETE 0＝狙いどおり。同着は0R で該当なし。12/28：一覧に無い三連単の組 0（12R すべて COMPLETE）・同着 0R で該当なし。12/29：組合せオッズ 10R すべて COMPLETE（7R はランナー停止で未取得）・同着 0R で該当なし。12/30：組合せオッズ 11R すべて COMPLETE（9R は直前見直しを逃して未取得）・同着 0R＝一覧に無い組の分け方は3開催日で狙いどおり。1/2：3R の三連単 719/720 は UNLISTED（取得の欠けではない、#928 で確認）＝再発なし | 確認済み（3/3、同着は該当なし） |
| 2026-12-19 | #793 | 一番の問題（primary）が、同着の記録（P0:DEAD_HEAT）や xdi（P1:XDI_FINISHER）を本当の断線・的中より先に選ぶ（12/13 3・5・10R、12/14 3R、12/19 5・9・10R） | 次の開催日以降：的中したレースと別の断線があるレースの primary が DEAD_HEAT・XDI_FINISHER にならない | 該当なし（次の開催日から。過去の review.json の primary は書き換えない）。12/20：xdi の記録がある 5R の一番の問題は P2:HIT_BUT_LOSS（XDI_FINISHER にならない）、DEAD_HEAT は該当なし＝狙いどおり。12/21：xdi の記録がある 8・9R の一番の問題は P1:ROLE_P2_MISS・P1:ROLE_W_MISS（XDI_FINISHER にならない）、DEAD_HEAT は該当なし＝狙いどおり。12/28：xdi の記録がある 1・3・4・5・8R の一番の問題は ROLE_W_MISS・ROLE_P2_MISS・COMPRESSION_LOSS（XDI_FINISHER にならない）＝狙いどおり。12/29：xdi の記録がある 6・7R の一番の問題は P1:ROLE_W_MISS（XDI_FINISHER にならない）＝狙いどおり。1/2：同着なし＝該当なし | 確認済み（3/3） |
| 2026-12-20 | a461eb7204（地方版側、main） | 地方版の証拠の集計が、同じランナーのばんえいの直前見直しの窓（発走10〜6分前）を塞ぐ | 次の開催日以降：全レースの check10 が窓の中で実行され CHECK10_MISSED 0、地方のログに窓の手前で EVIDENCE_DEFERRED | 12/20 は修正（18:25）の後の 10〜12R が窓の中（3R だけなので1開催日に数えない）。12/21：12R すべて check10 が窓の中（発走 7.3〜9.0分前に Rev2）、CHECK10_MISSED 0＝再発なし。12/28：12R すべて check10 が窓の中（Rev2 は発走 6.9〜10.0分前）、CHECK10_MISSED 0＝再発なし。12/29：Mac で動いた時間帯（1〜6R）は check10 が窓の中、7R の逃しは地方版の集計ではなくランナー全体の停止（地方版もばんえいも 16:57〜18:03 の記録なし）、再開後 9〜12R は窓の中＝再発なし（7R は別原因）。12/30：GitHub のランナーで 11R は check10 が窓の中、9R の逃しはランナーの実行の空き（18:10〜18:32、地方版の集計の記録なし）で別原因＝判断を保留。1/2：12R すべて check10 が窓の中（Rev2 は発走 8.9〜10.0分前）、CHECK10_MISSED 0＝再発なし（3/3） | 確認済み（3/3） |
| 2026-12-20 | #801 | 直前見直しの時間帯を逃したレースが、反省（review の proposals・反省カード）で「P0: なし」と出る（12/20 5R） | 次に MISSED_WINDOW が出たレースの card.md に P0:CHECK10_MISSED が出て、一番の問題は断線の原因のまま | 該当なし（次の開催日から。12/20 の review.json は書き換えず、analysis.md に P0 を書いた）。12/21：MISSED_WINDOW のレースなし＝該当なし。12/28：MISSED_WINDOW のレースなし＝該当なし。12/29：7R が MISSED_WINDOW。card.md の P0 に P0:CHECK10_MISSED が出て、一番の問題は断線の原因の P1:ROLE_W_MISS のまま＝狙いどおり（1/3）。12/30：9R が MISSED_WINDOW。card.md の P0 に P0:CHECK10_MISSED が出て、一番の問題は CHECK10_MISSED にならない（情報源の欠落 P0:FEED_MISSING が先）＝狙いどおり（2/3）。1/2：MISSED_WINDOW のレースなし＝該当なし | 確認待ち（2/3） |
| 2026-12-28 | 12/28 反省会PR | 待ちの秒数（run.due_in）を切り捨てていたため、ワークフローの待ちが窓（予想 T-35・直前見直し T-10）の開く1秒前に終わり、ばんえいの処理が何もせず終わって次の実行まで約10分空いた（12/28 7・8・9・11・12R が T-21〜24 で凍結、12/21 10〜12R も同じ型） | 次の開催日以降：凍結が発走の 30分前より前（窓が開いてから数分以内）、ログに PRE_WINDOW_WAIT が出たら窓の直前の起動を待って拾えている、締切超過 0 | 該当なし（次の開催日から）。12/29：Mac で動いたレースは予想の凍結が T-31.0〜34.9（窓が開いてから約4分以内）、直前見直しは T-8.9〜10.0。PRE_WINDOW_WAIT は0回（ワークフローの BAN_WAIT で窓に間に合った）。締切超過 1（8R）はランナーの停止で別原因＝狙いどおり（1/3）。12/30：予想の凍結は T-32.3〜34.8（9R T-28.1・10R T-26.2 は GitHub のランナーの 18:10〜18:32 の空きで別原因）、直前見直しは T-8.8〜9.9、PRE_WINDOW_WAIT 0 回＝狙いどおり（2/3）。1/2：予想の凍結 T-32.3〜34.9（窓が開いて約3分以内）、直前見直し T-8.9〜10.0、PRE_WINDOW_WAIT 0回、締切超過 0＝狙いどおり（3/3） | 確認済み（3/3） |
| 2026-12-29 | #915 | 情報源（キンタロー・競馬ブック・水分ボンバー）や NAR の過去成績が欠けたまま予想したとき、その場で記録・警告が無かった（12/29 9〜12R：Mac のランナーが止まり、再開が GitHub のランナーで動いて収集ファイルと NAR 台帳が無かった。参考扱いで配信されたが原因はログから追えなかった） | 次に欠落が出たレースの R*.json に feed_missing・feed_files（収集ファイルの有無とバイト数・NAR 台帳のフォルダの有無・ランナー名）、ログに FEED_MISSING、配信 Issue に警告 FEED_MISSING が1日1回。欠落の無い日は何も出ない（誤報なし） | 該当なし（次の開催日から）。12/30：全12R（初版12・Rev2 11）で R*.json に feed_missing・feed_files（dir_exists false・nar_dir_exists false・ランナー GitHub Actions）、ログに FEED_MISSING 23行、警告 FEED_MISSING:kintaro+keibabook+nar_history が 13:25 に1回だけ＝狙いどおり（1/3）。ただし警告から終日 Mac のランナーは戻らず、欠落は続いた（Owner 側の対応待ち）。1/2：12R すべて情報源がそろい、FEED_MISSING の記録・警告なし（誤った警告なし）＝該当なし | 確認待ち（1/3） |
| 2027-01-02 | #928 | Rev2 の研究（rev2_study.collect）が `2026-*` の日付だけを読み、年が替わった 1/2 の開催が黙って抜けていた | 次の開催日以降：rev2_study の集計に 2027 年の開催日が入り、日付の型に年を書き込まない回帰テスト（test_banei_v4_year_rollover.py）が通る | 1/2：修正の当日（1/2 の開催は #928 の集計に含まれた） | 確認待ち（0/3） |

## KAG-BAN 裁定台帳

Blue の応答＝ACCEPT／REBUT／PARTIAL／EXISTING／UNKNOWN／OUT-OF-SCOPE。Purple の裁定＝ADOPT-BEFORE-FREEZE／REJECT-WITH-REASON／SHADOW／EXISTING-RULE-ABSORBED／REGRESSION-ONLY／NO-CHANGE。同じAI（Claude）による LEVEL-1〜2 で、独立監査ではない。Purple の裁定は Owner の承認の代わりにならず、本番の数値・算式・券面・購入方針は変えない。

| 日付 | レース | 指摘 | 層 | Blueの応答 | 裁定 | 理由 | 行動 |
|---|---|---|---|---|---|---|---|
| 2026-11-28 | 全12R | 精算の点検（投資＝点数×100−返還、払戻、取消・中止・同着） | RED-1 | ACCEPT（誤りなし：投資は点数×100・返還 0、払戻は確定三連複、競走中止3頭は did_not_finish、取消・同着 0） | NO-CHANGE | 再精算は不要 | なし |
| 2026-11-28 | 全12R | 都合の悪い結果の省略：PFS 34.4% の 67% が 9R の1本、最高1本除き 12.5%、的中4Rのうち3Rが投資割れ | RED-5 | ACCEPT | NO-CHANGE | daily_summary・KSP に併記済み。購入方針は変えない | なし |
| 2026-11-28 | 1,4,9,10R | 因果：EXACT の断線は予想ではなく券面（勝ち馬W内・2着P2内で三連単の頭が◎1頭） | RED-4 | ACCEPT | SHADOW | EXACT_2HEAD・EXACT_UNIV・SINGLE_*・EXACT_BY_W_FILL で同じ30点比較 | EXACT_BY_W_FILL（本PR） |
| 2026-11-28 | 2,5,8,11R | 後知恵：◎3着外の全滅4Rから◎抜きの線を足す案 | RED-4 | PARTIAL（一極集中は事実だが、1日の結果で作る候補は後知恵。AXIS2 は 36R で悪い） | EXISTING-RULE-ABSORBED | AXIS2・SINGLE_* が同じ狙い | なし |
| 2026-11-28 | 2,3,5,8R | 研究の重複：勝ち馬W外（中位人気の勝ち馬が勝ち順位で沈む）に新候補を作るか | RED-3 | EXISTING | EXISTING-RULE-ABSORBED | MKT30・MKT50・PICKS・MKT30_PICKS が比較中 | なし |
| 2026-11-28 | 全体 | 影の候補の欠陥：EXACT_BY_W・AXIS2_EXACT_BY_W は W3頭以上で 2〜24点しか買わず同じ30点の比較になっていない（24R中22R） | RED-5 | ACCEPT | REJECT-WITH-REASON（候補、Owner 判断） | 方式の比較は同じレース・同じ30点で行う（KSP-03）。既存の記録は書き換えず、引退は registry の規則に任せる | EXACT_BY_W_FILL を追加（本PR） |
| 2026-11-28 | 全体 | 発走前 Red の C1_MULTI_W_SINGLE_HEAD・C3_HUB_ALL_TRIO が 12/12R で発火、倍率 1.0、指摘の無いレース 0R | RED-5 | EXISTING（今の券面の型そのもので見分ける力が無い） | SHADOW | まだ 12R。100R で倍率が1前後なら REJECT-WITH-REASON の候補（規則を変えるときは RULES_AT の新版） | なし |
| 2026-11-28 | 全体 | 集計の時刻差：improvement_status.md が 12R・取得率 0.267 と表示 | RED-1 | ACCEPT（20:12 の集計が 21:37 の付け直しより前。45R では取得率 1.0） | NO-CHANGE | 次の registry.step で自動で直る。コード欠陥ではない | なし |
| 2026-11-28 | 全体 | KAP の誤検知の見込み（bsi・isv の欠損率 0.734 は非公開値を公開記録に入れていないため） | RED-1 | ACCEPT | NO-CHANGE | intel.DRIFT は変えない。FLAGGED のとき原因として報告する | なし |
| 2026-11-28 | 全体 | 最高1本を除いた回収率が 累計要約 49.5% と KSP 48.4% で違う | RED-5 | UNKNOWN（除き方の定義の違いと思われるが未確認） | NO-CHANGE | 両方を併記して報告。定義の確認は次回 | なし |
| 2026-11-28 | 全体 | 影の候補 EXACT_BY_W・AXIS2_EXACT_BY_W が同じ30点で比べられていない | RED-5 | ACCEPT | REJECT-WITH-REASON → Owner 承認（2026-11-28「不採用とします」） | Owner の判断。registry.OWNER_DECISIONS で status を REJECTED に（記録は残す、本番は不変） | 本PR |
| 2026-11-29 | 全12R | 精算の点検（投資＝点数×100−返還、払戻、取消・中止・同着） | RED-1 | ACCEPT（誤りなし：12R とも投資＝点数×100・返還 0、払戻は確定三連複／三連単と一致、競走中止3頭は did_not_finish、取消・同着 0） | NO-CHANGE | 再精算は不要 | なし |
| 2026-11-29 | 全12R | 都合の悪い結果の省略：PFS 92.8% の 47.5% が 11R の1本（14,860円）、最高1本除き 48.7%（その投資も除くと 53.1%）、的中6Rのうち2R（1R・7R）が投資割れ | RED-5 | ACCEPT | NO-CHANGE | 報告・Drive に併記。購入方針は変えない | なし |
| 2026-11-29 | 全体 | 影の候補 EXACT_UNIV は三連単が同じ3頭の並べ替えに寄り三連複の閉包が減って合計 20〜30点（79券面で平均 22.6点、本番 28.2点）。24R の比較が同じ30点になっていない | RED-5 | ACCEPT | REJECT-WITH-REASON（自動裁定・実行） | KSP-03（方式の比較は同じレース・同じ30点）。記録は消さず registry.OWNER_DECISIONS に REJECTED | 本PR・新候補 EXACT_UNIV_FILL |
| 2026-11-29 | 全体 | 影の候補 EXACT_BY_W_FILL も 21〜30点（平均 22.6点） | RED-5 | PARTIAL（W3頭以上で三連単を外したあと役割馬（6〜7頭）の組が尽きたため。11/28 に事前に決めた設計と確かめ方「20〜30点」のとおり） | SHADOW | 設計どおりの不足で比較の欠陥ではない。30R で点数と回収率を再点検 | なし |
| 2026-11-29 | 11R | 一本依存：11R の三連単 96,880円で BSI_EQ・PICKS・AUTO_SBO_SHARE_0.45・AUTO_PICKS_W_0.75 の回収率が1日で跳ねる | RED-5 | ACCEPT | NO-CHANGE | 昇格は順位差（片側検定）と最高1本を除いた回収率で判定（registry.PROMOTE、変えない）ので1本では昇格しない | なし |
| 2026-11-29 | 2,4,7R | 後知恵の点検：2歳戦の勝ち馬W外（今日 3/4R、累計 2歳 18R で勝ち馬∈W 9＝50%、ほか 39R で 30＝77%）に条件つき候補を作るか | RED-3 | EXISTING（MKT50 は 2歳 16R で勝ち馬の勝ち順位 4.44→3.62・4位内 8→11、ほかでも 3.62→3.22。条件をつけなくても同じ狙い） | EXISTING-RULE-ABSORBED | 研究の重複を避ける。MKT50 は 48R、100R で自動判定 | なし |
| 2026-11-29 | 10R | 研究の重複：三強型の三連複 0/9R（累計）に「三強のときだけ2頭軸（AXIS2）」を作るか | RED-4 | REBUT（AXIS2 も三強 9R で三連複 0、効かない）。人気を混ぜる MKT50 は 2/9 | EXISTING-RULE-ABSORBED | MKT50・SINGLE_C が比較中 | なし |
| 2026-11-29 | 4,12R | 後知恵：穴印の馬が1着で W外（累計 5例・3開催日、勝ち順位 6〜10位）に「穴印を W に入れる」案 | RED-3 | PARTIAL（W外は事実だが5例、勝ち順位が低く穴印3頭を全部 W に入れると30点を食う） | NO-CHANGE | 標本不足で判断できない。監視（10例で再点検） | なし |
| 2026-11-29 | 3,10R | 因果の取り違え：3R の一番の問題は P3外（予想）だが、1-2着がW内なのに◎（9番人気）1頭軸で三連複が成立しなかった（券面）。10R も◎1頭軸 | RED-4 | PARTIAL | SHADOW | 発走前 Red の C3_HUB_ALL_TRIO が 3R・10R とも当たり。SINGLE_*・EXACT_2HEAD で比較中 | なし |
| 2026-11-29 | 全体 | 旧コードの反省：#535（19:01 マージ）がランナーのジョブに入らず、card.md・primary・condition・個別条件の成績が出なかった | RED-1 | ACCEPT（ジョブは開始時の main で最長5時間半動く。ワークフローは触らない） | REGRESSION-ONLY | 本番の予想・券面は不変。新しいコードの tick で反省を自分でやり直す run.review_stale とテストを追加 | 本PR |
| 2026-11-29 | 11R | 条件の読み取り：ばんえいオークス(BG1) を「オープン」と数えた（名前の最後の「オープン定量」を拾った） | RED-1 | ACCEPT | REGRESSION-ONLY | BG1〜3・重賞が名前にあれば GRADED。テスト追加 | 本PR |
| 2026-11-29 | 全体 | 11/28 の UNKNOWN（最高1本を除いた回収率が累計要約と KSP で違う） | RED-5 | ACCEPT（定義の違いを確認：累計要約はその1Rの投資も除く 58.8%、KSP は払戻だけ除く 57.7%） | NO-CHANGE | 両方を併記して報告 | なし |
| 2026-11-29 | 全体 | 発走前 Red の規則の見分ける力：C1 24R・C3 24R とも倍率 1.0、R2 12R 0.75、P1 5R 1.44、P2 2R 1.41 | RED-5 | EXISTING | SHADOW | 100R 未満。100R で倍率が1前後なら REJECT-WITH-REASON（RULES_AT の新版） | なし |
| 2026-11-30 | 全12R | 精算の点検（投資＝点数×100−返還、払戻、取消・中止・同着） | RED-1 | ACCEPT（誤りなし：12R とも投資＝点数×100・返還 0、払戻は確定の三連複／三連単と一致。10R の取消2頭は予想の時点で除かれ券面に無い、1R の競走中止1頭は did_not_finish、同着 0） | NO-CHANGE | 再精算は不要 | なし |
| 2026-11-30 | 全12R | 都合の悪い結果の省略：PFS 84.9% の 49% が 2R の1本（14,350円）、最高1本除き 46.9%・2本除き 29.6%、的中7R のうち3R（8・11・12R）が投資割れ | RED-5 | ACCEPT | NO-CHANGE | 報告・Drive に併記。購入方針は変えない | なし |
| 2026-11-30 | 全12R | 1レースだけを根拠に登録した候補が無いか（2A ④の標本数） | RED-3 | ACCEPT（今日は新候補なし。12R とも既存候補への紐付けか NO-CHANGE） | NO-CHANGE | 研究の重複・後知恵を避けた | なし |
| 2026-11-30 | 8,10,11,12R | 因果：三連複は当たり三連単を外した4Rは券面（1-2着は W・P2 内、10・11R は三連単の頭が◎1頭、8・10・11R は全組合せにあったのに圧縮で外れた） | RED-4 | ACCEPT | SHADOW | 発走前 Red の C1_MULTI_W_SINGLE_HEAD が 8・10・11R で当たり。EXACT_2HEAD・SINGLE_*・EXACT_UNIV_FILL で同じ30点比較 | なし |
| 2026-11-30 | 5,6,7R | 因果：◎が着外で◎1頭軸の三連複が全滅（3Rとも C3_HUB_ALL_TRIO 当たり、6R は3頭とも役割内） | RED-4 | PARTIAL（6R は券面、5・7R は勝ち馬W外／2着P2外の予想も重なる） | EXISTING-RULE-ABSORBED | AXIS2（60R、最高1本除き 58.2→43.8 で悪い）・EXACT_2HEAD（7R の三連複を取れていた）で比較中 | なし |
| 2026-11-30 | 10R | 一本依存：10R の三連単 29,780円で NOPOS・POS_NOBACK・SINGLE_* の今日の払戻が本番を大きく上回る | RED-5 | ACCEPT | NO-CHANGE | 昇格は順位差と最高1本を除いた回収率で判定（registry.PROMOTE、変えない） | なし |
| 2026-11-30 | 3,4R（2歳） | 研究の重複：2歳の2着∈P2 が弱い（2歳 22R で 55%、ほか 46R で 76%）に条件つき候補を作るか | RED-3 | EXISTING（MKT50 は 2歳 20R の影で3着内馬の連順位5位内 1.90→2.00、勝ち馬の勝ち順位 4.00→3.35） | EXISTING-RULE-ABSORBED | 研究の重複を避ける。個別条件の成績で毎晩追う | なし |
| 2026-11-30 | 全体 | 11/29 の review.json が旧コードのまま（condition・primary なし）で、個別条件の成績から 11/29 の 12R が抜けた（57R 表示、実際は 69R） | RED-1 | ACCEPT（反省会が card.md だけを作ったため run.review_stale が働かなかった） | REGRESSION-ONLY | 本番の予想・券面は不変。review_stale が review.json も見る、累計で R*.json の見出しから条件を補う。テスト追加 | 本PR |
| 2026-11-30 | 全体 | forward_oos_ban.md で EXACT_UNIV が SHADOW、EXACT_UNIV_FILL の内容・状態が空欄 | RED-1 | ACCEPT（累計の表は registry.step の前に書かれるため、その夜の登録・不採用が翌開催日に載る時刻差。registry は REJECTED・SHADOW で正しい） | NO-CHANGE | 次の開催日で自動で直る。コード欠陥ではない | なし |
| 2026-11-30 | 全体 | 発走前 Red の規則の見分ける力：C1 36R 1.0、C3 33R 1.04、R2 15R 0.83、C2 4R 1.8、P1 6R 1.5、P2 3R 1.09 | RED-5 | EXISTING | SHADOW | 100R 未満。100R で倍率が1前後なら REJECT-WITH-REASON（RULES_AT の新版） | なし |
| 2026-11-30 | 全体 | RED-5 Meta：影の候補 25本、30R 以上本番と同じ券面のまま なし、同じ設定の重複 なし。EXACT_BY_W_FILL は 21〜30点（平均 26.1点） | RED-5 | PARTIAL（11/28 に決めた設計どおりの不足。ほかの候補は 27〜30点で本番と同じ幅） | SHADOW | 30R で点数と回収率を再点検（今 12R） | なし |
| 2026-12-02 | 全体（開催の無い日） | 影の候補の欠陥：EXACT_BY_W_FILL は三連複の足し込みが役割馬3頭の組で尽き、11/29・30 の24R中16R が27点未満・平均24.5点（本番 28.4点） | RED-5 | ACCEPT | REJECT-WITH-REASON（Purple 自動裁定、registry.OWNER_DECISIONS） | 同じ30点の比較になっていない（KSP-03）。三連単の頭の狙いは EXACT_2HEAD・EXACT_UNIV_FILL・SINGLE_A/B/C が30点で比較中 | 不採用（本PR） |
| 2026-12-02 | 全体（開催の無い日） | 研究の重複：MKT50_CLOSE は MKT50 と同じ狙いか | RED-3 | PARTIAL（同じ人気の混ぜ方だが、混戦・三強のときだけ。参考値では MKT50 は一強で回収を落とす 153,360→121,340円、条件つきは 165,130円） | SHADOW | 条件つきで別の問い（一強では本番の順位を信じる）。同じ30点 | 登録（本PR） |
| 2026-12-04 | 全体 | 後知恵：11R の FD_MAJORITY は1レースだけを根拠にした候補ではないか | RED-3 | PARTIAL（結果を使わない構造の欠陥＝禁止を免れた1頭が勝ち順位に関係なく◎。結果では払戻は変わらない。ただし効くレースは少ない） | SHADOW | 影の候補として登録、30R 以上本番と同じ券面なら RED-5 で REJECT-WITH-REASON | FD_MAJORITY |
| 2026-12-04 | 全体 | 精算の誤り：取消（8R）・競走中止（1・5R）・2着同着（12R）の精算 | RED-1 | ACCEPT（12R すべて券面から投資・払戻を再計算して一致、返還 0 は券面に無いため正しい） | NO-CHANGE | 再精算なし | なし |
| 2026-12-04 | 2,4,8R | 因果の取り違え：的中赤字・三連単の取り逃しを予想の失敗と数えていないか | RED-2 | ACCEPT（2・8R は 1〜3着とも役割内で券面の断線。4R は3着の役割外が重なる） | EXISTING-RULE-ABSORBED | SINGLE_*・EXACT_UNIV_FILL の比較に吸収 | なし |
| 2026-12-04 | 全体 | 研究の重複：FD_MAJORITY は NOMKT（POF・MOP を外す）と同じ狙いか | RED-3 | REBUT（NOMKT は市場の判定を外す、FD_MAJORITY は禁止の数が半数以上のときだけ働く。11R の 5-2 は人気を使わない禁止で NOMKT では変わらない） | SHADOW | 両方を比較 | FD_MAJORITY |
| 2026-12-04 | 全体 | 都合の悪い結果の省略：日の PFS 84.7% は 9R（12,290円、払戻の 42%）頼み | RED-3 | ACCEPT（最高1本除き 53.4%・2本除き 30.6%、的中赤字 2R、日の損益 −5,250円。累計 81R は 81.7%・最高1本除き 65.9%） | NO-CHANGE | 報告に両方の数字を書く | なし |
| 2026-12-04 | 全体 | 参考値の再計算の欠陥：challengers.replay が凍結時の本命禁止（5-2・MOP・POF）を落とし、BASE が 160券面中 18 で本番を再現しない | RED-1 | ACCEPT（docstring と実装の不一致。12/02 の参考値は BASE と候補に同じ誤差で結論は不変）。12/05：開催日の夜は参考値の再計算を使わず該当なし | 確認待ち（0/3、該当なし） | | 修正とテスト（#605） | #605 |
| 2026-12-04 | 11R | 発走前 Red が 0件：◎が勝ち順位10位でも指摘する規則が無い | RED-2 | ACCEPT。12/05：開催日の夜は参考値の再計算を使わず該当なし | 確認待ち（0/3、該当なし） | | governance.RULES_AT を 2026-12-04T23:30 の新版にし P3_HONMEI_LOW_RANK を追加（証拠のみ、本番は変えない。過去の記録は書き換えない） | #605 |
| 2026-12-04 | 全体 | 発走前 Red の規則の見分ける力（11/30→12/04）：C1 36R 1.0→47R 1.02、C3 33R 1.04→44R 1.02、R2 15R 0.83→20R 0.88、P2 3R 1.09→5R 0.96、P1 6R 1.5→8R 1.5、C2 4R 1.8→1.71 | RED-5 | EXISTING | SHADOW | 100R 未満。C1・C3 は 100R で倍率が1前後なら REJECT-WITH-REASON（RULES_AT の新版） | なし |
| 2026-12-04 | 全体 | RED-5 Meta：影の候補 26本（＋FD_MAJORITY で 27本）、30R 以上本番と同じ券面のまま なし、同じ設定の重複 なし、今日の 24券面で全候補 27〜30点 | RED-5 | EXISTING | NO-CHANGE | なし | なし |
| 2026-12-05 | 全12R | 精算の点検（投資＝点数×100−返還、払戻、取消・同着） | RED-1 | ACCEPT（12R すべて券面から再計算して一致。9R の取消1番は券面に無く返還 0、同着 0） | NO-CHANGE | 再精算は不要 | なし |
| 2026-12-05 | 全12R | 都合の悪い結果の省略：PFS 29.1% のうち 2R（4,610円）が払戻の 47%、最高1本除き 16.8%・2本除き 5.8%、5R は的中赤字 | RED-5 | ACCEPT | NO-CHANGE | daily_summary・報告・Drive に併記。購入方針は変えない | なし |
| 2026-12-05 | 1,7,9R | 後知恵：bta −6 の人気馬が3勝したので bta の減点を弱める候補を作るか | RED-3 | REBUT（累計の人気1〜4番 bta 段階別3着内率は −6 33%→+3 50% と単調。今日の3例は偶然の範囲） | NO-CHANGE | 1日の結果からの候補は後知恵 | なし |
| 2026-12-05 | 11R | 因果の取り違え：機械の P1:COMPRESSION_LOSS は圧縮ではなく組み立て（NOT_FORMED）の断線 | RED-2 | ACCEPT（圧縮で外した券 0、経路は三連複・三連単とも NOT_FORMED） | ADOPT-BEFORE-FREEZE | 本番の券面・数値は変えず、review の説明文を経路で分ける（id・件数は不変）。次の開催日の凍結前に main へ | 12/05 反省会PR |
| 2026-12-05 | 2,3,6,8R | 研究の重複：2歳の弱点に条件つき（2歳だけ人気を混ぜる）候補を作るか | RED-3 | EXISTING（MKT50・MKT_PLACE50 が比較中で同じ狙い。2歳 24R で MKT50 の改善は小さく、条件つきにしても同じ人気の混ぜ方） | EXISTING-RULE-ABSORBED | 既存候補を 2歳と古馬に分けて追う | なし |
| 2026-12-05 | 全体 | 本番の算式の変更が昇格によらない：formula_sha 3579c269394f→705d64da8208 は #606（P0）の NO_HONMEI_MAJORITY_IGNORE=True | RED-5 | PARTIAL（結果を使わない構造の欠陥＝不連続の修正で、12/04 Purple が P0 と裁定。ただし本番の◎の選び方が変わるので、影の比較なしの変更であることを明記すべき。今日 12R で◎が変わり的中したが1例で効果の判断はしない） | NO-CHANGE | P0 の範囲（不連続の除去）にとどまり数値の調整ではない。PROVENANCE.md の古い記述（本番 False）を直し、修復の効果確認に #606 の行を追加 | 12/05 反省会PR |
| 2026-12-05 | 全体 | 発走前 Red の規則の見分ける力（12/04→12/05）：C1 47R 1.02→59R 1.02、C3 44R 1.02→56R 1.02、R2 20R 0.88→27R 0.98、P1 8R 1.5→10R 1.63、P2 5R 0.96→10R 0.97、C2 4R 1.71→2.0（基準率の低下）、P3_HONMEI_LOW_RANK 0件 | RED-5 | EXISTING | SHADOW | 100R 未満（最多 59R）。100R で倍率が1前後なら REJECT-WITH-REASON（新しい RULES_AT で） | なし |
| 2026-12-05 | 全体 | RED-5 Meta：影の候補 26本、30R 以上本番と同じ券面のまま なし、同じ設定の重複 なし、今日の 12R で全候補 27〜30点 | RED-5 | EXISTING | NO-CHANGE | 自動裁定の対象なし | なし |
| 2026-12-06 | 全体 | 都合の悪い結果の省略：PFS 75.0% は 10R の1本（23,800円、払戻の 94%）による。最高1本を除くと 5.0%、2本除くと 0.0%、12R 中 10R が払戻 0 | RED-1 | ACCEPT（daily_summary の回収の頑健性と同じ数字。報告では 75.0% と最高1本除き 5.0% を並べる） | NO-CHANGE | 報告の書き方の確認。資金の結論は出さない | なし |
| 2026-12-06 | 全体 | 精算の誤り：12R を券面（有効な版）から再計算 | RED-1 | ACCEPT（投資・払戻・返還とも 12/12 一致。4R の出走取消2番は券面に無く返還 0） | NO-CHANGE | 再精算なし | なし |
| 2026-12-06 | 9R | 実行の欠陥：直前見直しの時間帯（18:20〜18:24）に実行が無く、CHECK10・オッズの取得が黙って飛ばされ、#481 の警告の対象にもならなかった | RED-1 | ACCEPT（ランナーの間隔 18:18:24→18:24:07。空白自体は実行環境の問題でコードでは直せないが、黙って飛ばすのはコードの欠陥） | ADOPT-BEFORE-FREEZE | P0：MISSED_WINDOW の記録・CHECK10_MISSED の警告・発走前ならオッズ取得。券面・印は変えない。次の開催日の凍結前に main へ | #628 |
| 2026-12-06 | 1,3,7,11R | 後知恵：bta −6 の馬が1・2着に7頭来た日に、bta を外す候補を作るのは1日の結果による仮説ではないか | RED-3 | PARTIAL（今日の bta −6 は 114頭中11頭で、うち7頭が1・2着。1日だけなら後知恵だが、KAP が直近36R で CONCEPT:bta 0.605→0.522 を事前の規則で検知しており、WET の全馬で 11月 69R は負 0.20・正 0.38、12月 36R は 0.34・0.35 と3開催日に渡る。11月の標本では外すと悪化（勝ち馬順位 3.58→3.65）するので、季節の変化の仮説として影でだけ確かめる） | SHADOW | 影の候補 KCP_ABLATE_bta_FULL を登録（本番は不変）。registry.KCP の自動登録と同じ名前・設定で重複しない | #629・KCP_ABLATE_bta_FULL |
| 2026-12-06 | 4,6R | 因果の取り違え：機械の P1:COMPRESSION_LOSS は圧縮ではなく◎1頭軸の組み立て（NOT_FORMED） | RED-2 | EXISTING（12/05 の説明文の修正どおり card.md に NOT_FORMED と表示。圧縮で外した券 0） | EXISTING-RULE-ABSORBED | AXIS2_CLOSE（4R 的中）・EXACT_UNIV_FILL（6R 的中）・MKT50_CLOSE（4R）の比較で追う | なし |
| 2026-12-06 | 10R | 研究の反例の省略：混戦・三強だけ券面や順位を変える候補（AXIS2_CLOSE・MKT50_CLOSE）は今日 4R で得をしたが、10R（混戦）の三連単 21,100円を失う | RED-3 | ACCEPT（AXIS2_CLOSE 12R の回収は最高1本除き 5.0→7.8% と小さく、10R の損は含まれている。型ごとの候補の成績は 4R の得と 10R の損を両方含めて見る） | NO-CHANGE | 前向き比較のまま（判断は 100R） | なし |
| 2026-12-06 | 2,12R | 研究の重複：三連単の頭を◎1頭にした取りこぼし（2R は的中赤字）に新候補を作るか | RED-3 | EXISTING（SINGLE_B・C＝2R +7,670円、EXACT_2HEAD＝2R +6,830円・12R +6,140円 が比較中、SINGLE_* 48R・EXACT_2HEAD 72R） | EXISTING-RULE-ABSORBED | 新候補は作らない | なし |
| 2026-12-06 | 全体 | 発走前 Red の規則の見分ける力（12/05→12/06）：C1 59R 1.02→71R 1.01、C3 56R 1.02→68R 1.02、R2 27R 0.98→33R 0.94、P1 10R 1.63→12R 1.55、P2 10R 0.97→13R 0.90、C2 4R 2.0→4R 2.25（基準率の変化） | RED-5 | EXISTING | SHADOW | 100R 未満（最多 71R）。100R で倍率が1前後なら REJECT-WITH-REASON（新しい RULES_AT で） | なし |
| 2026-12-06 | 全体 | RED-5 Meta：影の候補 30本（＋今夜 KCP_ABLATE_bta_FULL で 31本）、30R 以上本番と同じ券面のまま なし、同じ設定の重複 なし。KCP_ABLATE_brs（TPI だけ）・KCP_ABLATE_brs_FULL（TPI＋win_brs）・AUTO_SCORE_win_brs0.0（win_brs だけ）は経路の切り分けで設定が異なる | RED-5 | EXISTING | NO-CHANGE | 自動裁定の対象なし | なし |
| 2026-12-12 | 全12R | 精算の誤り：12R を有効な版の券面から再計算 | RED-1 | ACCEPT（投資 34,000円・払戻 5,250円が 12/12 一致。返還・取消・中止・同着 0） | NO-CHANGE | 再精算なし | なし |
| 2026-12-12 | 全体 | 都合の悪い結果の省略：PFS 15.4% は 10R の1本（4,410円、払戻の 84%）による。最高1本を除くと 2.7%、2本除くと 0.0%。7R は的中赤字（840円／2,800円） | RED-1 | ACCEPT（daily_summary の回収の頑健性と同じ数字。報告では 15.4% と最高1本除き 2.7% を併記） | NO-CHANGE | 報告で併記 | なし |
| 2026-12-12 | 全体 | 研究の設計の欠陥：20:13 の MKT50 昇格の後、影の候補は本番の変更を含まずに当たる（候補の config が絶対設定）。次の開催から候補の比較が「狙い＋MKT50 を外す」に混ざる | RED-5 | ACCEPT（challengers.run_all が c['config'] をそのまま当て、BASE だけが本番の設定。registry.step は昇格時に登録時刻だけを付け直していた） | ADOPT-BEFORE-FREEZE | 本番の数値・券面は変えず、比較の物差しの修正。次の開催の凍結前に入れる | PR #680（effective_config、テスト5本） |
| 2026-12-12 | 全体 | 後知恵・研究の重複：ROLE_W_MISS 7R（1・2・3・5・8・10・11R）に新しい順位の候補を作るか | RED-3 | REBUT（本番が今夜 MKT50 に変わり、比較は次の開催から MKT50 のもとでやり直し。勝ち馬の bta 負は KCP_ABLATE_bta_FULL〔#629〕、人気上位の W 外は MKT50 が受け持つ。新候補は同じ狙いの重複） | NO-CHANGE | 同じ本番のもとで既存候補の比較を進める | なし |
| 2026-12-12 | 2,5,11,12R | 因果の取り違え：P1:XDI_FINISHER（水分ボンバー上位・内部下位半分の馬が3着内）を xdi の馬を役割に足す根拠にしてよいか | RED-2 | REBUT（全期間で xdi の下位半分の P3 外は 25頭中3着内 6頭＝24%、xdi でない下位半分の P3 外は 322頭中 68頭＝21% で差がない。12R の2着7番は P2/P3 BUY で役割内） | NO-CHANGE | 見分ける力が無い印から候補は作らない。12R の一番の問題は COMPRESSION_LOSS に見直し | なし |
| 2026-12-12 | 9,12R | ◎1頭軸の組み立てで 1〜3着が役割内なのに三連複が NOT_FORMED（C3_HUB_ALL_TRIO 当たり） | RED-4 | EXISTING（AXIS2 108R・AXIS2_CLOSE 24R・SINGLE_* 60R が比較中。12R は AXIS2_CLOSE が的中、9R（一強）は AXIS2 のみ） | EXISTING-RULE-ABSORBED | 既存候補の比較を進める。勝ち順位不変の候補は今の昇格条件で動かない構造（OD-BAN-20261208-OBJECTIVE-CLASS で Owner 判断待ち） | なし |
| 2026-12-12 | 全体 | 発走前 Red の規則の見分ける力（12/06→12/12）：C1 71R 1.01→83R 1.01、C3 68R 1.02→80R 1.02、R2 33R 0.94→36R 0.90、P1 12R 1.55→16R 1.39、P2 13R 0.90→14R 0.94、C2 4R 2.25→2.48（基準率の変化） | RED-5 | EXISTING | SHADOW | 100R 未満（C1 は 83R・C3 は 80R、次の2開催日で 100R に届く見込み。届いて倍率1前後なら REJECT-WITH-REASON） | なし |
| 2026-12-12 | 全体 | RED-5 Meta：影の候補 34本（＋PREV）、30R 以上本番と同じ券面のまま なし、同じ設定の重複 なし。MKT50 昇格で MKT50_CLOSE・MKT_PLACE50 は本番に近い設定になる（#680 の後は MARKET_W 0.5 に重ねる） | RED-5 | PARTIAL（同じ券面のままかは次の開催から測る。30R で本番と同じなら自動裁定の対象） | SHADOW | 次の開催日から監視 | なし |
| 2026-12-13 | 全12R | 精算の誤り：12R を有効な版の券面と確定払戻から再計算 | RED-1 | ACCEPT（投資 34,300円・払戻 52,330円〔3R 三連複 3,900・7R 2,570＋11,130・10R 4,910＋26,430・12R 3,390〕が一致。6R の取消9番は券に無く返還 0、1R の競走中止6番は did_not_finish、同着 0） | NO-CHANGE | 再精算なし | なし |
| 2026-12-13 | 全体 | 都合の悪い結果の省略：PFS 152.6% は 10R の1本（31,340円、払戻の 60%）による。10R を除くと 66.6%、2本除き 25.5%、3本除き 13.1%。収支プラス 4R・最長連敗 3R | RED-1 | ACCEPT（daily_summary の回収の頑健性と同じ。報告では 152.6% と 66.6% を併記） | NO-CHANGE | 報告で併記 | なし |
| 2026-12-13 | 3,5,10R | 因果の取り違え：機械の一番の問題 P1:XDI_FINISHER は、3R・10R は3着の xdi 馬が穴印で券内（断線ではない）、5R は1〜3着が役割内の◎1頭軸 NOT_FORMED | RED-2 | ACCEPT（card と券面で確認） | NO-CHANGE | 個別レース反省台帳で一番の問題を EXACT・COMPRESSION_LOSS・OK に見直し。review.py の primary の優先順位（XDI が断線より先に選ばれる）は記録の問題で本番に影響なし、次の開催でも同じなら P2 として直す | なし |
| 2026-12-13 | 全体 | 研究の重複：xdi の馬が今日 13頭中7頭3着内（54%）。水分ボンバーの比率を上げる新候補を作るか | RED-2 | REBUT（全期間 83頭で3着内 31.3%、xdi でない馬 1,065頭 31.4% と同じ。今日を除くと 70頭中19頭＝27%。比率を上げる SBO60・AUTO_SBO_SHARE_0.45 が比較中で、今日の 12R はどちらも本番より悪い〔最高1本除き 31.1%・23.0% 対 66.6%〕） | NO-CHANGE | 1日の偏りで候補は作らない | なし |
| 2026-12-13 | 2,12R | 後知恵：MKT50 が◎を tpi 1位の馬から人気の馬へ変えた 2R・12R で、PREV（昇格前の本番）なら +37,790円・+21,160円。MKT50 を戻すべきか | RED-2 | REBUT（MKT50 のもとで 12R。9R は MKT50 が勝ち馬を 7→2位に上げた反例、1R は 4→7位に下げた例で両方向。戻す判断は PREV の比較で registry が事前固定の条件で自動で行う。PREV は 12R で最高1本除き 169.9% 対 本番 66.6% と大きいが、標本が1開催日） | NO-CHANGE | 本番を手で戻さない。PREV の比較を進める | なし |
| 2026-12-13 | 1〜9・11・12R | 直前見直しの欠落 11R（CHECK10_MISSED） | RED-1 | ACCEPT（13〜21時に 5分超の実行の空白が約35回、うち11回が発走10〜6分前の窓を覆った。12/06 は5回・12/12 は13回で増えている。記録・警告・オッズ取得は #628 どおり働いた） | OUT-OF-SCOPE→報告 | ランナー（実行環境）の問題で、ばんえいのコードでは直さない。同じワーカーの中央版の日曜処理との重なりが疑わしい（定期タスク km-local-race-day-autopilot のランナー）。Rev1 は全レース締切前に配信済み | なし（報告） |
| 2026-12-13 | 全体 | 発走前 Red の規則の見分ける力（12/12→12/13）：C1 83R 1.01→95R 1.01、C3 80R 1.02→92R 1.01、R2 36R 0.90→38R 0.90、P1 16R 1.39→17R 1.34、P2 14R 0.94→16R 1.05、C2 4R 2.48→2.53（基準率の変化）。今日の当たり：C3 8/12（1・2・4・5・6・8・9・11R、外れ 3・7・10・12R）、C1 2/12（3・12R）、P2 2/2（4・12R）、R2 1/2（9R）、P1 0/1（2R） | RED-5 | EXISTING | SHADOW | まだ 100R 未満（C1 95R・C3 92R、次の開催日で 100R に届く。届いて倍率1前後なら REJECT-WITH-REASON を新しい RULES_AT で） | なし |
| 2026-12-13 | 全体 | RED-5 Meta：影の候補 34本＋PREV。NEP_TRIM は 24R 中 23R が本番と同じ券（30R に届けば自動裁定の対象）、MKT50_CLOSE は今日 7/12 が同じ券。MKT50 は本番になった後も影の計算に残り 12/12 同じ券（比較表には出ない、害なし）。同じ設定の重複なし | RED-5 | PARTIAL | SHADOW | NEP_TRIM が次の開催で 30R 以上かつ本番と同じ券のままなら REJECT-WITH-REASON（registry の OWNER_DECISIONS の形で記録） | なし |
| 2026-12-14 | 全12R | 精算の誤り：12R を有効な版（全て Rev2）の券面と確定払戻から再計算 | RED-1 | ACCEPT（投資 34,200円・払戻 28,610円〔1R 2,290・3R 2,980・4R 3,150・5R 16,120・7R 870・8R 3,200〕が一致。2R の競走中止7番は did_not_finish で返還なし、取消・同着 0） | NO-CHANGE | 再精算なし | なし |
| 2026-12-14 | 全体 | 都合の悪い結果の省略：PFS 83.7% は 5R の1本（16,120円、払戻の 56%）による。除くと 39.9%、2本除き 32.6%、3本除き 23.9%。的中 6R のうち投資割れ 2R（1・7R）、収支プラス 4R | RED-1 | ACCEPT（daily_summary の回収の頑健性と一致。報告で併記） | NO-CHANGE | 報告で併記 | なし |
| 2026-12-14 | 2・6・9・10・11・12R | 発走前 C3_HUB_ALL_TRIO の当たり 6/11 のうち、◎軸が実際の原因なのは 6・9R だけ（2・10・11・12R は役割外の馬が断線） | RED-5 | ACCEPT（card の経路：6・9R は NOT_FORMED、他は OUT_OF_ROLE） | REJECT-WITH-REASON | 103R・倍率 1.01。ほぼ全レースで出る規則で見分ける力が無い。governance.RULES_AT を 2026-12-14T23:30 の新版にして発走前に出さない（定義と過去の記録は残す） | 本PR |
| 2026-12-14 | 全体 | C1_MULTI_W_SINGLE_HEAD：107R・当たり 21・当たり率 0.196・基準率 0.194・倍率 1.01（今日 2/12、1・4R） | RED-5 | ACCEPT | REJECT-WITH-REASON | 100R 以上で倍率1前後（12/12 の予告どおり）。三連単の頭の複数化は EXACT_2HEAD・EXACT_UNIV_FILL・SINGLE_A/B/C が影で比較中で、直した版の規則は作らない | 本PR |
| 2026-12-14 | 全体 | RED-5 Meta：NEP_TRIM は 12/12〜14 の 36R 中 35R が本番と同じ券（MKT50 のもと 24R は全て同じ） | RED-5 | ACCEPT | REJECT-WITH-REASON | 30R 以上本番と同じ券面のまま（12/13 の予告どおり）。registry.OWNER_DECISIONS に REJECTED を記録（記録は残す）。同じ狙いの直した版は作らない（否定コメントの馬がほぼ役割に入らず、外す効果が出ない） | 本PR |
| 2026-12-14 | 1R（＋12/13 2・12R） | 後知恵：MKT50 が◎を tpi 1位から人気の馬へ変えて三連単を失った（PREV なら +11,470円）。MKT50 を戻すべきか | RED-2 | REBUT（今日の MKT50 の◎≠tpi1位は 1・2・4・5・7・8R の6R で、◎1着は 5・8R、2着 1・7R、3着 4R、着外 2R と両方向。今日の PREV は最高1本除き 29.9% 対 本番 36.5% と本番が上。24R では PREV 125.0% 対 75.5%〔improvement_status〕で、判断は 100R の事前固定の条件） | NO-CHANGE | 本番を手で戻さない | なし |
| 2026-12-14 | 7・11R | 後知恵の点検：クラス A の弱さ（12R・PFS 5.0%・◎1着 0）に A 限定の候補を今日作るか | RED-3 | PARTIAL（勝ち馬W内 5/12 は全体 65% より低いが、12R で MKT50 のもとは2R。AXIS2 の A での 28,490円の大半は1レース） | NO-CHANGE | 改善の記録に仮説として書き、A の影の比較 20R で最高1本除きでも AXIS2 が上なら A 限定の2頭軸を1本だけ登録 | なし |
| 2026-12-14 | 11R | 直前見直しの逆効果：Rev2 で3着馬が P3 から外れ、初版の三連複 3,570円を失った | RED-2 | PARTIAL（今日の Rev2 は全体で Rev1 15,260円→28,610円、4・5・7R で +16,920円。1レースで直前見直しの規則は変えない） | NO-CHANGE | Rev1/Rev2 の差は daily_summary で毎晩記録を続ける | なし |
| 2026-12-14 | 3R | 機械の一番の問題 P1:XDI_FINISHER が断線の無いレースで選ばれる（12/13 3・5・10R に続き今日 3R） | RED-2 | ACCEPT（3着の xdi 馬は P3 BUY で券内、両券的中） | REGRESSION-ONLY | review.py の primary の優先順位は記録だけの問題で本番・券面に影響なし。個別レース反省台帳で見直して記録し、コードの変更は次の開催の再発を見て P2 として行う | なし |
| 2026-12-14 | 全体 | 発走前 Red の規則の見分ける力（12/13→12/14）：C1 95R 1.01→107R 1.01、C3 92R 1.01→103R 1.01、R2 38R 0.90→38R 0.92、P1 17R 1.34→17R 1.43、P2 16R 1.05→16R 1.11、C2 4R 2.53→5R 2.06。今日の当たり（有効な Rev2）：C1 2/12、C3 6/11、C2 0/1、その他は Rev2 で出ず | RED-5 | EXISTING | REJECT-WITH-REASON（C1・C3）／SHADOW（他、100R 未満） | 上の2行のとおり | 本PR |
| 2026-12-19 | 全12R | 精算の誤り：12R を有効な版の券面と確定払戻から再計算 | RED-1 | ACCEPT（投資 34,300円・払戻 18,900円〔2R 930・3R 750・6R 8,060・8R 1,930・9R 7,230〕が一致。10R の2着同着は三連複1組・三連単2組とも券に無く 0円で正しい。3R の9番、6R の4・5番の競走中止は返還なし、取消 0） | NO-CHANGE | 再精算なし | なし |
| 2026-12-19 | 全体 | 都合の悪い結果の省略：PFS 55.1% のうち 6R（8,060円）が払戻の 43%。除くと 34.4%、2本除き 12.6%、3本除き 6.6%。的中 5R のうち投資割れ 3R（2・3・8R） | RED-1 | ACCEPT（daily_summary の回収の頑健性と一致） | NO-CHANGE | 報告で 55.1% と 34.4% を併記 | なし |
| 2026-12-19 | 5,9,10R | 因果の取り違え：機械の一番の問題が XDI_FINISHER（5・9R）・DEAD_HEAT（10R）。実際は 5R が◎1頭軸の NOT_FORMED、9R は的中、10R は2着2頭とも P2 外 | RED-2 | ACCEPT（card の経路・役割で確認。12/13 3・5・10R、12/14 3R に続く再発で、12/14 の裁定「次の開催の再発を見て直す」に該当） | ADOPT-BEFORE-FREEZE | review.primary_issue を直した（記録の分類だけ、本番・券面・精算・昇格は不変） | #793 |
| 2026-12-19 | 9R | 後知恵：人気の比率が低い候補（PREV・NOMKT・MKT30 系）と AUTO_PICKS_W_0.75 が三連単 33,350円を取った。本番 MKT50 を戻すべきか | RED-2 | REBUT（今日の PREV は 154.0% だが最高1本を除くと 35.0% で本番 31.6% とほぼ同じ。勝ち馬の順位は PREV 3.0位・本番 2.0位と本番が良い。登録後の安全弁の純収支差 +33,820円も 9R を除くと +370円） | NO-CHANGE | 戻す判断は registry の安全弁（100R・開催日の塊）に任せる | なし |
| 2026-12-19 | 2歳（2〜5R、累計 51R） | 条件に共通の弱点：2歳は 51R・PFS 40.7%（最高1本除き 30.7%）・◎1着 9/51、2歳以外は 102R・92.8%（80.3%）・28/102。2歳に限れば EXACT_2HEAD（45R で最高1本除き 53%、MKT50 のもと 12R で 63% 対 本番 16%）が上。2歳だけ2頭の頭にする候補を登録するか | RED-2・RED-5 | PARTIAL（弱点は標本 51R で見えるが、候補の優位は 33候補×2群から後で選んだ数字。2歳以外では EXACT_2HEAD は本番より下） | SHADOW | 新候補は登録しない。「2歳は EXACT_2HEAD・それ以外は本番」は既存の影の券から正確に計算できるので、12/20 以降の 2歳 30R を事前に固定した条件（下の仮説）で数える | なし |
| 2026-12-19 | 12R | 単勝 1.0倍の馬を◎にせず 21.6倍の馬を◎にして全損。圧倒的人気を頭にする規則を作るか | RED-2 | PARTIAL（単勝 1.5倍以下の1番人気は全期間 8R で 7勝、◎がその馬でなかった 4R は◎0勝。ただし 8R で、うち 3R は MKT50 より前） | NO-CHANGE | 仮説として記録し 15R に届くまで候補は作らない | なし |
| 2026-12-19 | 7,11R | 発走前 Red の見落とし：◎が8着・6着に沈んだ一強2レースに発走前の指摘が無い | RED-3 | ACCEPT（P1・P2・C2・R2 のどれも条件外。一強の◎1着は 72R 中 19＝26% で、型の名前ほど◎は強くない〔12/17 (o) の較正と同じ〕） | EXISTING-RULE-ABSORBED | 一強の較正は (o)、券の集中は AXIS2・EXACT_2HEAD の比較で扱う。規則は足さない | なし |
| 2026-12-19 | 3,4R | 直前見直しの逆効果：Rev2 で 3R の三連単 3,130円・4R の三連複 4,850円を失った | RED-2 | PARTIAL（6・8・9R では +17,220円で、12R 合計は Rev1 9,660円→Rev2 18,900円。MKT50 の期間の累計も改善側） | NO-CHANGE | rev2_study.CONTROLS に登録済み（#792）。規則は変えない | なし |
| 2026-12-19 | 全体 | 発走前 Red の規則の見分ける力（12/14→12/19）：C2 5R 2.06→6R 2.4、P1 17R 1.43→17R 1.55、P2 16R 1.11→20R 1.09、R2 38R 0.92→38R 0.94（C1・C3 は不採用で件数は増えず 0.94・1.03）。今日の当たり（有効な版）：P2 2/4（1・3R、外れ 5・10R）、C2 1/1（8R） | RED-5 | EXISTING | SHADOW | 100R に届いた規則なし。P2・R2 は倍率1前後なので 100R で不採用の対象になる見込み | なし |
| 2026-12-19 | 全体 | RED-5 Meta：影の候補 32本＋PREV。30R 以上本番と同じ券のままの候補なし（36R で最も差が少ないのは MKT50_CLOSE 10/36・CUTS_ALT 11/36・BSI_EQ 14/36・AUTO_SCORE_win_brs0.0 15/36・AXIS2_CLOSE 17/36）。TRACKFIT は今日 0/12（水分 MID では補正が働かない設計、WET の 24R では 22R で違う）。同じ設定の重複なし | RED-5 | ACCEPT | SHADOW | 不採用なし。TRACKFIT は MID の日は比較の情報が増えないことを記録 | なし |
| 2026-12-20 | 全12R | 精算の誤り：12R を有効な版の券面と確定払戻から再計算 | RED-1 | ACCEPT（投資 34,900円・払戻 13,230円〔1R 790・2R 5,000・4R 1,040・5R 510・7R 1,160・8R 740・9R 560・12R 3,430、すべて三連複〕が一致。10R の8番の競走中止は返還なし、取消・同着 0） | NO-CHANGE | 再精算なし | なし |
| 2026-12-20 | 全体 | 都合の悪い結果の省略：PFS 37.9% のうち 2R（5,000円）が払戻の 38%。除くと 25.7%、2本除き 16.6%、3本除き 13.9%。的中 8R のうち投資割れ 6R（1・4・5・7・8・9R）、三連単は 0/12 | RED-1 | ACCEPT（daily_summary の回収の頑健性と一致） | NO-CHANGE | 報告で 37.9% と 25.7% を併記し、「8R 的中」だけを書かない | なし |
| 2026-12-20 | 5R | 直前見直しの欠落：機械の反省カードは「P0: なし」だが、queue には CHECK10_MISSED の警告がある | RED-3 | ACCEPT（review は CHECK_FAILED だけを P0 にし MISSED_WINDOW を数えていなかった。空白の原因は地方版の証拠の集計で、a461eb7204 で修正済み） | ADOPT-BEFORE-FREEZE | 反省の記録に P0 として数える（本番・券面・精算は不変） | #801 |
| 2026-12-20 | 4・9R | 因果の取り違え：機械の一番の問題 HIT_BUT_LOSS は結果で、原因は◎○▲が1〜3着なのに三連単の頭を◎1頭に固定した券の形 | RED-2 | ACCEPT（4R 9-1-3・9R 8-3-4 は勝2位の○が1着。ただし 9R は三連単でも 2,020円で投資割れ） | EXISTING-RULE-ABSORBED | 頭の複数化は SINGLE_A/B/C・EXACT_UNIV_FILL・EXACT_2HEAD が 48/100R で比較中 | なし |
| 2026-12-20 | 全体 | 後知恵：今日 SINGLE_A が 74.0%（最高1本除き 47.5%）で本番 37.9%（同じ計算で 23.6%）を上回った。馬単を今すぐ入れるか | RED-2 | REBUT（MKT50 のもとの 48R は最高1本除き SINGLE_A 69.1%・SINGLE_B 70.4%・SINGLE_C 69.3% 対 本番 60.6% で差は小さく、目的別の判定は 24/100R。今日の差は 4R の 8,500円が大半） | NO-CHANGE | 昇格は registry の条件に任せる。馬単の本番対応（EXACTA_PRODUCTION_READY）は済んでいる | なし |
| 2026-12-20 | B×MID（累計 15R、今日 6R） | 条件に共通の弱点か：B×MID は 27.5%（最高1本除き 10.7%）、勝ち馬は W に 13/15 入るのに◎1着は 2/15。B×MID だけ馬単重点（SINGLE_A、11R で 100.5%・最高1本除き 62.4%）にするか | RED-2・RED-5 | PARTIAL（◎1着 2/15 は全体の◎1着率 23% でも約3割の確率で起きる。候補の優位は 33候補×多くの条件から後で選んだ数字） | SHADOW | 新候補は登録しない。保存済みの影の券から正確に計算できるので、次の開催日以降の B×MID 20R を事前に固定した条件（下の仮説）で数える | なし |
| 2026-12-20 | 一強（MKT50 のもと 26R） | 一強は 34.0%（最高1本除き 23.2%）で、◎＝勝1位の1着 5 に対し勝2位が 10。一強だけ券を変えるか | RED-2 | PARTIAL（同じ 26R で PREV 41.4%〔23.0%〕・AXIS2 31.4%〔27.3%〕・SINGLE_B 55.2%〔41.4%〕。5 対 10 は偶然でも起きる差〔二項・両側 約0.3〕） | EXISTING-RULE-ABSORBED | 上位差が勝ちを表さないことは 12/17 (o) で確認済み。SINGLE_C が一強で三連単重点を比較中 | なし |
| 2026-12-20 | 8・11R（クラス A 累計 15R） | A の◎1着 0/15・PFS 5.7%。A 限定の候補を今日作るか | RED-3 | PARTIAL（0/15 は◎1着率 23% なら約2%の確率だが、条件を後で選んだ数字。AXIS2 の A での 65.0% は最高1本除き 8.6%） | NO-CHANGE | 12/14 に決めた 20R まで待つ（15/20R） | なし |
| 2026-12-20 | 2・7R | 直前見直しの効果：Rev2 で 2R 5,000円・7R 1,160円を得た（Rev1 は0円）。1R は勝ち馬が W から落ちたが払戻は同じ | RED-2 | ACCEPT（見直しのあった 11R で 6,560→12,720円。逆効果のレースなし） | NO-CHANGE | 規則は変えず毎晩記録を続ける | なし |
| 2026-12-20 | 全体 | 発走前 Red の規則の見分ける力（12/19→12/20）：C2 6R 2.4→7R 1.83、P1 17R 1.55→17R 1.59、P2 20R 1.09→21R 1.09、R2 38R 0.94→38R 0.96。今日の有効な版の指摘は2件で、当たり 1（7R P2）・外れ 1（1R C2）。指摘のあるレースの断線率 0.912 は指摘の無いレース 0.944 より低い | RED-5 | ACCEPT（発走前の指摘は全体としてまだ見分けていない） | SHADOW | 100R に届いた規則なし。本番には使っていない | なし |
| 2026-12-20 | 全体 | RED-5 Meta：影の候補 32本＋PREV。30R 以上本番と同じ券のままの候補なし（48R で差が少ないのは MKT50_CLOSE 12・CUTS_ALT 14・BSI_EQ 16・BSI_REC 19・AXIS2_CLOSE 21・TRACKFIT 22）。TRACKFIT は MID の 24R で 0/24 と動かない。同じ設定の重複なし | RED-5 | ACCEPT | SHADOW | 不採用なし。点数の違う候補（AXIS2・EXACT_2HEAD・SINGLE_* は 30点、本番は平均 28.7点）は回収率で比べる | なし |
| 2026-12-21 | 全体 | 後知恵：PFS 167.8% は MKT50 が効き始めた証拠か | RED-2 | REBUT（最高1本除き 130.1%・2本除き 86.3%・3本除き 47.1%。MKT50 のもと 60R の最高1本除きは 82.3%、KSP 177R は 79.2%） | NO-CHANGE | 昇格・戻すは registry の条件に任せる | なし |
| 2026-12-21 | 全体 | 精算の誤り（投資＝点数×100−返還、払戻、取消・同着・競走中止） | RED-1 | ACCEPT（12R を券面と確定払戻から再計算して 34,300円・57,550円で一致。返還 0、11R の競走中止5番は返還なし） | NO-CHANGE | 原本のまま | なし |
| 2026-12-21 | 4・6R | 因果の取り違え：機械の P2:HIT_BUT_LOSS は券面の失敗（三連単の頭を◎1頭に固定、6R は勝1位の○が MOP で外れた） | RED-4 | PARTIAL（4R は勝ち馬が勝3位で W 内、6R は勝1位。ただし 6R の型は MKT50 のもと 6R しかない） | EXISTING-RULE-ABSORBED | EXACT_UNIV_FILL・EXACT_2HEAD・SINGLE_* が同じ30点で比較中（6R の差 +16,010・−11,530・+10円） | なし |
| 2026-12-21 | 6R | 研究の重複・後知恵：NOMKT が 6R で +16,410円。人気を使わない式に戻すか | RED-2・RED-5 | REBUT（NOMKT は 60R で勝ち順位の平均差 +0.567〔悪化〕、今日の12R 合計は本番より −690円。PREV は −18,600円） | SHADOW | 影のまま比較 | なし |
| 2026-12-21 | 2・3・4・8R | 2歳の EXACT_2HEAD：今日 +2,750円。事前固定の 30R の前に決めるか | RED-2 | REBUT（8/30R、差の大半は 2・3R の三連複 2本） | SHADOW | 12/19 の事前固定どおり 30R で判断 | なし |
| 2026-12-21 | 7・9・10・12R | B×MID の SINGLE_A（12/20 に 11R で 100.5% から作った記録）：今日 −4,150円 | RED-2 | ACCEPT（12/20 の仮説は後で選んだ数字で、事前固定の初日に逆の結果。記録はそのまま 20R まで続ける） | SHADOW | 4/20R | なし |
| 2026-12-21 | 全体 | 発走前 Red の規則の見分ける力（12/20→12/21）：C2 7R 1.83→9R 1.88、P1 17R 1.59→17R 1.62、P2 21R 1.13→22R 1.13、R2 38R 0.96→38R 1.00。今日の有効な版の指摘は3件で当たり 2（9R P2・10R C2）・外れ 1（8R C2）。指摘のあるレースの断線率 0.915 対 指摘の無いレース 0.815 | RED-5 | ACCEPT（指摘の無いレースより断線率が高くなり見分け始めた兆しだが、指摘の無いレースは 27R と少ない） | SHADOW | 100R に届いた規則なし（R2 は 38R で 1.00、100R で判断） | なし |
| 2026-12-21 | 全体 | RED-5 Meta：影の候補 33本＋PREV。30R 以上本番と同じ券のままの候補なし。TRACKFIT は今日も MID で本番と同じ券（MID の 36R で差 0） | RED-5 | ACCEPT（TRACKFIT は WET の日に差が出る設計で、全体では同じ券ではない） | SHADOW | 不採用なし | なし |
| 2026-12-21 | 10〜12R | 実行：凍結が発走の 25.7〜27.7分前（ほかは 30.5〜33.9分前） | RED-1 | PARTIAL（ランナーの起動間隔のためで、予想の窓の中・締切超過 0・直前見直しも窓の中） | NO-CHANGE | コードは直さず報告に記録 | なし |
| 2026-12-28 | 全体 | 発走前 Red の規則の見分ける力（12/21→12/28）：C2 9R 1.88→11R 1.92、P1 17R 1.62→17R 1.68（今日の指摘なし）、P2 22R 1.13→26R 1.12、R2 38R 1.00→38R 1.01。今日の有効な版の指摘は6件で当たり 3（8R C2・11R P2・12R P2）・外れ 3（3R P2・5R C2・7R P2）。指摘のあるレースの断線率 0.911（123R）対 指摘の無いレース 0.818（33R） | RED-5 | ACCEPT（C2 は 11R・P1 は 17R と少なく、P2 と R2 は 1 前後のまま） | SHADOW | 100R に届いた規則なし（R2 は 38R、P2 は 26R で判断はまだ） | なし |
| 2026-12-28 | 5R | 発走前 Red の C2_HEAVY_COMPRESSION（三連単 4/120）は「外れ」と数えたが、実際の欠けは組み立て（NOT_FORMED）で、圧縮で勝ち筋が落ちるという狙いには近い | RED-4 | PARTIAL（当たりの判定は最初の断線の層で、NOT_FORMED は PAIR-P3-TERMINAL に入る。判定の定義は 11/27 の事前固定で変えない） | NO-CHANGE | 規則と当たりの定義は事前固定のまま。経路は card.md に残っている | なし |
| 2026-12-28 | 全体 | RED-5 Meta：影の候補 37本＋PREV。30R 以上本番と同じ券のままの候補なし。HONMEI_NO_BAN（12R 目）は改善の状況の表で「勝ち順位不変（今の条件では昇格できない構造）」、今日は券面が違ったのが 2R（3・5R）で払戻は同じ | RED-5 | PARTIAL（同じ30点・毎レースの比較にはなっているが、判定の物差し〔勝ち順位〕と変わるもの〔◎・三連単の頭〕が合っていない。登録時から分かっていた記録目的の比較） | SHADOW | 30R で券面が違ったレースの差を確かめ、物差しが合わないままなら REJECT-WITH-REASON にして、券面の目的で同じ狙いの候補を1つだけ登録し直すか決める | なし |
| 2026-12-28 | 7・8・9・11・12R | 実行：凍結が発走の 21.3〜24.1分前（ほかは 28.4〜34.9分前）。12/21 の Blue は「ランナーの起動間隔」と答えたが、ログでは5レースとも窓の開く1秒前（16:24:59・16:59:59・17:34:59・18:44:59・19:19:59）にばんえいの処理が始まって何もせず終わり、次の実行が約10分後 | RED-1 | ACCEPT（12/21 の応答は誤り。待ちの秒数 run.due_in の切り捨てで、ワークフローの BAN_WAIT が窓の直前に終わる。締切超過・直前見直しの逃しは 0） | ADOPT-BEFORE-FREEZE | P0 として due_in を切り上げ、窓の5秒前以内に始まった処理は開くまで待つ（run.pre_window_wait）。テスト2件 | 12/28 反省会PR |
| 2026-12-28 | 全体 | 算式の版が 705d64da8208→4909fc6f4b94 に変わった。昇格によるものか | RED-1 | EXISTING（昇格なし。12/21 に登録した影の候補 HONMEI_NO_BAN の切替 engine.NO_HONMEI_IGNORE_ALL〔本番 False〕が算式の定数の一覧に加わったため。影の BASE は 12/12R で本番と同じ券） | NO-CHANGE | 本番の挙動は不変。PROVENANCE と修復の効果確認（#509）に記録 | なし |
| 2026-12-28 | 3〜6・8・10・12R | 後知恵の点検：◎が着外 7/12R（◎3着内 5/12R＝42%、累計 102/189＝54%）から◎の選び方を今日変えるか | RED-3 | REBUT（1開催日の 12R で、累計の◎3着内率との差は二項の揺れの範囲。7R のうち4R は上位差 4 未満の接戦） | NO-CHANGE | 新候補は作らない。◎を変える候補（COMP_W_RIDGE・BENTER_CL 系・HONMEI_NO_BAN）の前向き比較に任せる | なし |
| 2026-12-28 | 全体 | 都合の悪い結果の省略：今日の影の首位 BENTER_CL_RIDGE +11,530円・COMP_W_RIDGE +10,310円の大半は 8R の三連単 10,260円の1本 | RED-3 | ACCEPT（8R を除くと +1,270円・+50円） | SHADOW | 12R 目で判断しない。昇格は registry の 100R 条件だけ | なし |
| 2026-12-29 | 全体 | 発走前 Red の規則の見分ける力（12/28→12/29）：C2 11R 1.92→13R 1.97、P1 17R 1.68→17R 1.64（今日の指摘なし）、P2 26R 1.12→28R 1.09、R2 38R 1.01→38R 1.00、E1/E5/E6 は初めて 4R で各 0.77。今日の有効な版の指摘は当たり 3（2R P2・10R C2・11R E1/E5/E6）・外れ 6（5R P2・11R C2・9・10・12R の E1/E5/E6）。指摘のあるレースの断線率 0.907（129R）対 指摘の無いレース 0.842（38R） | RED-5 | ACCEPT（C2 は 13R・P1 は 17R と少なく、P2 と R2 は 1 前後のまま） | SHADOW | 100R に届いた規則なし（R2 は 38R、P2 は 28R で判断） | なし |
| 2026-12-29 | 9〜12R | RED-5 Meta：E1_FEED_MISSING・E5_BARRIER_THIN・E6_HISTORY_THIN が同じ原因（Mac 以外のランナーで収集ファイルと NAR 台帳が無い）で毎回3つ同時に出る＝同じ指摘の重複に見える | RED-5 | PARTIAL（測るもの〔情報源・障害の根拠・過去走〕は別で、別々に欠けることもある。今日は1つの原因で3つが揃った。4R では判断できない） | SHADOW | 規則は変えない。100R で倍率と重なりを見る | なし |
| 2026-12-29 | 9〜12R | 実行：GitHub のランナーで動いた 9〜12R が、キンタロー・競馬ブック・NAR の過去成績なしで予想・配信された。発走前 Red は E1 を出したが、配信 Issue への警告が無く Owner に届かなかった | RED-1 | ACCEPT（ログにも FEED_MISSING の行が無く、原因はジョブの記録から後で追った） | ADOPT-BEFORE-FREEZE | 欠落をレースの記録・ログ・配信 Issue の警告に出す（本番の判定は不変） | #915 |
| 2026-12-29 | 7・8R | 実行：Mac のランナーが 16:57〜18:03 止まり、7R の直前見直しと 8R の予想を逃した | RED-1 | ACCEPT（地方版も同じ時間帯に記録なし。17:01 のジョブ失敗と 17:54 の再試行の失敗はランナー側） | NO-CHANGE | コードでは直さず報告（Mac のスリープ・電源・回線の確認を Owner に） | なし |
| 2026-12-29 | 全体 | 精算の誤り：11R の出走取消（7番）・1・3・4R の競走中止・2券種の払戻 | RED-1 | REBUT（11R を券面と確定払戻から再計算して全て一致。取消馬は凍結前に除外で券に無く返還 0、競走中止は返還なし） | NO-CHANGE | 再精算なし | なし |
| 2026-12-29 | 12R | 直前見直しで Rev1 の当たり（三連複 9,680円）を失った。Rev2 をやめるべきか | RED-3 | REBUT（今日の Rev2 の差は 9R +6,540円・12R −9,680円で −3,140円。1日の 2R で決めない。直前見直しの効果は既存の研究で累計を数えている） | EXISTING-RULE-ABSORBED | 直前見直しは本番のまま | なし |
| 2026-12-29 | 3R ほか | 都合の悪い結果の省略：今日の影の首位 COMP_W_RIDGE +36,280円の大半は 3R の三連単 26,490円の1本。AXIS2 の +18,810円も 3R（4・5・12R）だけ | RED-3 | ACCEPT（3R を除くと COMP_W_RIDGE +9,790円。どちらも 100R の登録条件に任せる） | SHADOW | 23R・83R で判断しない | なし |
| 2026-12-29 | 4・5・12R | 後知恵の点検：2着の穴印を P2 に入れる新候補を作るか | RED-3 | REBUT（1日の 3R から作った仮説で、同じ狙いの AXIS2・MKT_PLACE50 が目的別の比較中 59R） | EXISTING-RULE-ABSORBED | 新候補は作らない | なし |
| 2026-12-29 | 9〜12R | 比べ方：キンタロー・NAR が無い 4R の影も 100R の比較に入る。キンタロー由来の候補（PICKS・NOPOS・POS_NOBACK・TRACKFIT・KCP_ABLATE_bta/brs/mpa）はこの 4R で差が出にくい | RED-4 | PARTIAL（本番と候補は同じレース・同じ入力の対で、偏りではなく薄まり。昇格条件は事前固定で変えない） | SHADOW | 記録に残す（全レース記録 JSON の formality で区別できる） | なし |
| 2026-12-29 | 全体 | RED-5 Meta：影の候補 37本＋PREV。30R 以上本番と同じ券のままの候補なし。BENTER_CL は今日 11R とも払戻が本番と同じ（16,550円）だが券面は 11R とも違う。HONMEI_NO_BAN は今日 11R とも本番と同じ券（23R のうち違ったのは 12/28 の 2R だけ） | RED-5 | PARTIAL（HONMEI_NO_BAN は 30R に届いておらず、30R で同じ券のままなら RED-5 の不採用の条件に当たる） | SHADOW | 不採用なし。HONMEI_NO_BAN は 30R で見直す | なし |
| 2026-12-30 | 全12R | 実行：終日 GitHub のランナーで動き、収集の日付フォルダと NAR 台帳が無く、全12R（重賞 ばんえいダービー含む）がキンタロー・競馬ブック・NAR の過去成績なしの参考扱い（REFERENCE-RENDERED）。12/29 夜からの Mac のランナー停止が続いた | RED-1 | ACCEPT（#915 の警告は 13:25 に出たが、Mac 側の復旧が無く欠落が続いた。コードの欠陥ではない） | NO-CHANGE | コードでは直さず報告（Mac のランナー・収集の定期タスクの確認を Owner に） | なし |
| 2026-12-30 | 9R | 実行：GitHub のランナーの実行が 18:10〜18:32 に空き、9R の直前見直しを逃した（CHECK10_MISSED、Rev1 が有効）。10R の凍結も T-26.2 に遅れた | RED-1 | ACCEPT（ジョブの切れ目の空きで、コードの待ちではない。#628 の記録・警告は正しく動いた） | NO-CHANGE | 報告に含める | なし |
| 2026-12-30 | 全体 | 精算の誤り：取消・競走中止・同着・返還 | RED-1 | REBUT（12R とも non_starters・did_not_finish が空、返還 0、投資＝点数×100、払戻は三連複5本の確定払戻と一致） | NO-CHANGE | 再精算なし | なし |
| 2026-12-30 | 全体 | 発走前 Red の規則の見分ける力（12/29→12/30）：E1/E5/E6 4R 0.77→16R 1.31（今日 12R で当たり 6）、C2 13R 1.97→19R 1.84（今日 6R で当たり 2）、P1 17R 1.64→17R 1.58（指摘なし）、P2 28R 1.09→32R 1.11（今日 4R で当たり 3）、R2 38R 1.00→39R 1.00（今日 1R 当たり）。指摘のあるレースの断線率 0.908（141R）対 無いレース 0.842（38R） | RED-5 | ACCEPT（100R に届いた規則なし。E1/E5/E6 は今日1つの原因で12R同時に出ており、3つは重複して数えられている） | SHADOW | 規則は変えない。100R で倍率と重なりを見る | なし |
| 2026-12-30 | 全体 | 因果の取り違え：今日の PFS 22.8% は予想の失敗か、情報欠落か | RED-2 | PARTIAL（全12R が欠落の中で、勝ち馬∈W 6/12・役割と同じ頭数の人気順なら 9/12。指数は bsi と人気だけで、人気をなぞるほど情報が無かった。ただし同じ点数の無作為の期待 PFS 49.0% も下回り、券面側の弱さ〔三連単 0/12、的中5R すべて投資割れ〕もある） | SHADOW | 欠落の日の数字は改善の状況の「正式と参考を分けた集計」（#919）で分けて見る。本番は不変 | なし |
| 2026-12-30 | 全体 | 都合の悪い結果の省略：今日の影の首位 MKT_PLACE50 +12,660円は 3R の三連複1本、EXACT_UNIV_FILL +10,650円・NOMKT/PREV +5,440円は 1・7R の2本 | RED-3 | ACCEPT（3R を除くと MKT_PLACE50 は ±0。参考扱いの日の影は入力が薄く、1日で判断しない） | SHADOW | 100R・目的別の条件に任せる | なし |
| 2026-12-30 | 1〜12R | 後知恵・研究の重複の点検：2A で新しい候補を登録したか | RED-3 | REBUT（新候補 0。各レースの行動は既存候補への紐付け 6R・NO-CHANGE 6R） | NO-CHANGE | なし | なし |
| 2026-12-30 | 全体 | 比べ方：キンタロー由来の候補（PICKS・NOPOS・POS_NOBACK・TRACKFIT・KCP_ABLATE_mpa/brs/bta_FULL・MKT30_PICKS・AUTO_PICKS_W）は今日 12R とも本番と同じ払戻で、比較の R 数だけ進む | RED-4 | PARTIAL（同じレース・同じ入力の対で偏りではなく薄まり。12/29 と合わせ 16R が参考扱い） | SHADOW | 昇格条件は事前固定で変えない。全レース記録 JSON の formality と #919 の分けた集計で区別する | なし |
| 2026-12-30 | 全体 | RED-5 Meta：HONMEI_NO_BAN は 35R 中 33R が本番と同じ券、35R の払戻差 0円、勝ち順位は構造上不変（昇格できない） | RED-5 | ACCEPT（12/29 に「30R で同じ券のままなら不採用」と決めた条件に当たる。NEP_TRIM と同じ型） | REJECT-WITH-REASON | registry.OWNER_DECISIONS に REJECTED（記録は残す）、テスト追加。同じ狙いの新候補は作らない（◎だけを替える狙いは勝ち順位の比較で測れない） | 本PR・HONMEI_NO_BAN |
| 2026-12-30 | 1・4・5・6・7R（クラス C） | 12/12 の決定「クラス C の弱さは MKT50 で直るか、30R で本番で確認」 | RED-3 | ACCEPT（MKT50 のもとのクラス C は 34R・PFS 96.0%〔93,440円／97,300円〕、同じ期間の全体 107R・71.4%） | EXISTING-RULE-ABSORBED | 確認済みとして監視を閉じる（新候補なし） | なし |
| 2027-01-02 | 全12R | 精算の誤り：12R を有効な版の券面と確定払戻から再計算 | RED-1 | ACCEPT（投資 33,900円・払戻 14,840円〔1R 4,000・4R 2,790・5R 2,320・8R 720・10R 5,010〕が一致。競走中止5頭は返還なし、取消・同着 0） | NO-CHANGE | 一致 | なし |
| 2027-01-02 | 全体 | 都合の悪い結果の省略：PFS 43.8% のうち 10R（5,010円）が払戻の 34%。除くと 31.6%、2本除き 20.6%、3本除き 12.0%。的中 5R のうち投資割れ 3R（4・5・8R）、三連単は 1/12 | RED-1 | ACCEPT（daily_summary の回収の頑健性と一致。同じ点数の無作為の期待 PFS 31.0% は上回る） | NO-CHANGE | 記録どおり | なし |
| 2027-01-02 | 2・3・7R | 因果の取り違え：COMPRESSION_LOSS は予想の失敗か券面の失敗か | RED-2 | PARTIAL（1〜3着は全員役割内で、◎が着外のため◎1頭軸の組が作られなかった。予想の順位は1〜3着を拾い、券面の配り方が外した。#928 のとおり軸を増やす候補は累計で本番を上回っていない） | SHADOW | AXIS2・AXIS2_CLOSE・EXACT_2HEAD・EXACT_UNIV_FILL の比較を続ける | なし |
| 2027-01-02 | 全体 | 後知恵：今日の影の首位 COMP_W_RIDGE +21,410円（106.9%）、KCP_ABLATE_wda +15,880円・BENTER_CL_RIDGE +15,580円 | RED-2 | PARTIAL（3本とも 4R の三連単 12,220円が過半。COMP_W_RIDGE は除いても +9,190円で、47R の累計も本番を上回る〔#928〕が、開催日は5日だけ） | SHADOW | 昇格条件（100R・2開催期間・水分帯2つ）に任せる、あと 53R | なし |
| 2027-01-02 | 4・7R | 研究の重複：wda の大きな加点の◎が外れる型に新しい候補を作るか | RED-3 | EXISTING（KCP_ABLATE_wda〔107R〕・COMP_W_RIDGE〔wda −0.2、47R〕が同じ狙いで比較中） | SHADOW | 新候補は作らない | なし |
| 2027-01-02 | 1〜12R | 後知恵・研究の重複の点検：2A で1レースだけを根拠に候補を登録したか | RED-3 | REBUT（新候補 0。行動は既存候補への紐付け 7R・NO-CHANGE 5R） | NO-CHANGE | なし | なし |
| 2027-01-02 | 2・4・8・9R | 直前見直しの効果：修正版の 11R で Rev1 9,180円 → Rev2 10,840円（4R +2,790円）。ただし 2R は◎4→9 で三連複 1,130円を失った | RED-2 | ACCEPT（2R・4R は #928 で rev2_study.CONTROLS に登録済み。8・9R の◎の入れ替わりは払戻に影響なし） | EXISTING-RULE-ABSORBED | Rev2 の研究（rev2_study）で数える | なし |
| 2027-01-02 | 2・3・4・6R | 年またぎ：2歳の事前固定（EXACT_2HEAD、12/19）は 1月から同じ世代が「3歳」になり、定義のままでは件数が増えない | RED-3 | PARTIAL（事前固定の定義を結果を見たあとで変えると後知恵になる。3歳戦は 3月まで同じ世代） | SHADOW | 定義は変えず 2歳 20/30R のまま、3歳（旧2歳）を参考として別記（今日まで 5R） | なし |
| 2027-01-02 | 全体 | 発走前 Red の規則の見分ける力（12/30→1/2）：P2 32R 1.11→34R 1.15（今日 4・12R で当たり 2）、R2 39R 1.00→40R 1.01（今日 6R 当たり）、C2 19R 1.84→1.87（件数同じ、基準率の変化）、E1/E5/E6 16R 1.31→1.29・P1 17R 1.58→1.56（指摘なし）。指摘のあるレースの断線率 0.91（144R）対 無いレース 0.851（47R） | RED-5 | ACCEPT（100R 以上で倍率1前後の有効な規則なし〔C1・C3 は 12/14 に不採用済み〕。R2 は 40R で 1.01、100R で判断） | NO-CHANGE | 規則の版は 2026-12-14T23:30 のまま | なし |
| 2027-01-02 | 全体 | RED-5 Meta：影の候補 36本、30R 以上本番と同じ券のままの候補なし、同じ設定の重複なし。MKT50 のもとで 107R に達したのに昇格なし | RED-5 | ACCEPT（registry の判定で勝ち順位が有意に良い候補なし。引退は 300R） | NO-CHANGE | registry の自動判定のまま | なし |

## 2026-11-28 23:33 Owner「改善は承認無しで進めて欲しい」
- 承認待ちの止め（registry.OWNER_GATED）をやめ、本番の対応待ち（registry.PRODUCTION_SUPPORT）に置き換えた。SINGLE_A/B/C は昇格条件（100R・片側ボンフェローニ）を満たし、かつ tickets.EXACTA_PRODUCTION_READY が True なら自動で昇格する。対応が無いうちに条件を満たしたら NEEDS_PRODUCTION_SUPPORT を記録し、毎晩の反省会が馬単の本番対応（発走前オッズ・券面ツリー・精算・FORMAL）を実装する。
- KAG-BAN の Purple の不採用（REJECT-WITH-REASON）も毎晩の反省会が自分で実行する（registry.OWNER_DECISIONS と同じ形で記録）。昇格・戻す・引退の統計の条件は変えない。

## 2026-11-29 18:54 Owner「全レース1つずつ反省・改善を、永続的に」
- review.py：全レースに「一番の問題」（primary：P0→P1→主要なP2→OK／券の選び方）を必ず1つ付け、レースの条件（クラス・世代・水分帯・頭数帯・時間帯）を記録。1〜3着が役割内なのに圧縮で券面から外れたレースを P1:COMPRESSION_LOSS に（11/28 R11 は P2 の収支だけで P1 が空だった）。
- 各レースの反省カード review/R*.card.md（機械の部分）を毎回書き、毎晩の反省会がその下に考察と改善の行動を R*.analysis.md に1レースずつ書く。
- 個別条件の累計 output_ban/condition_ledger.json と review_period_summary.md の「個別条件の成績」：同じ条件のレースだけを集めて精度を測り、条件ごとの改善候補につなげる。

## 2026-11-29 反省会（Blue・Red・Purple、Claude による LEVEL-1〜2、ChatGPT の独立反証 LEVEL-3 待ち）
- 実績: 12R すべて FORMAL・締切超過 0・警告 0・情報源4種（キンタロー・競馬ブック・水分ボンバー・公式）12/12。全レース直前見直しの Rev2 を配信（券面が変わったのは 1・2・6・9・11R）。投資 33,700円・払戻 31,270円・PFS 92.8%（最高1本除き 48.7%）。三連複 6的中（1・5・6・7・9・11R）・三連単 1（5R）。◎ 1着 3・3着内 7
- 一番の問題の内訳: P1:ROLE_W_MISS 6（2・4・6・7・8・12R）、P1:ROLE_P2_MISS 2（1・10R）、P1:ROLE_P3_MISS 1（3R）、OK 3（5・9・11R）
- 旧コードの反省（P0）: ランナーのジョブが #535 のマージ前に main を取り出していたため、20:27 の反省に card.md・primary・condition・個別条件の成績が無い。反省会が手元で作り直した（非公開キャッシュが無いので bsi・isv の値は手元では入らない。データの review.json はランナーのものを残す）

| 日付 | レース | 区分 | 仮説 | 検証方法 | 状態 |
|---|---|---|---|---|---|
| 2026-11-29 | 2,4,7R（2歳） | P1 | 2歳戦は過去走が少なく指数の土台が薄いので、人気（市場）の情報が勝ち馬の捕捉に効く（2歳 18R で勝ち馬∈W 50%、ほか 77%。2歳 16R の影で MKT50 は勝ち順位 4.44→3.62） | 既存の MKT50・MKT30 を 100R で自動判定。個別条件の成績（世代）で 2歳の勝ち馬∈W を毎晩追う | 影で計測中（既存） |
| 2026-11-29 | 10R（三強） | KDP | 三強型は累計 9R で三連複 0（本番も AXIS2 も 0）。◎1頭軸が三強の取りこぼしを生むのではなく、勝ち馬が順位で沈む（人気を混ぜる MKT50 で 2/9） | MKT50・SINGLE_C を 100R で比較。型の定義（intel.STRUCTURE）は変えない | 影で計測中（既存） |
| 2026-11-29 | 9,11R | P1 | 着順の組が役割の全組合せにあったのに三連単から外れた（compressed_out_exact、三連単 52,320円・96,880円）。三連単を全組合せから選び、余りを三連複で30点まで埋めれば残る | 新候補 EXACT_UNIV_FILL（tickets.EXACT_PICK=UNIVERSE＋TRIO_FILL、同じ30点、79券面で全て30点）を 100R で比較 | 候補登録（本PR） |
| 2026-11-29 | 4,12R | P1 | 穴印の1着が W外（累計5例・3開催日、勝ち順位 6〜10位） | 個別レース反省台帳で件数を数え、10例で再点検 | 監視 |
| 2026-11-29 | 全体 | KIEP | 57R で単調でない成分は brs・cpu・front_bonus・lis・mpa・wda（isv は単調に戻った）。今日の 1〜3着の役割外だった馬の多くが mpa（丸数字の前進）1位なのに tpi 下位（1R 2着・2R 3着・3R 3着・7R 1着・8R 3着）。mpa は 3着内 AUC 0.462 で向きが逆の疑い | 100R で KCP_ABLATE_mpa が自動登録される（同時3本）。既存の NOPOS・POS_NOBACK と重ねて作らない | 監視（既存） |

## 2026-11-30 反省会（Blue・Red・Purple、Claude による LEVEL-1〜2、ChatGPT の独立反証 LEVEL-3 待ち）
- 実績: 12R すべて FORMAL・締切超過 0・警告 0・情報源3種（キンタロー・競馬ブック・水分ボンバー）12/12（公式コメントは重賞が無く対象外）。直前見直しで Rev2 9R（2・10・11R は変更なし）。投資 34,400円・払戻 29,220円・PFS 84.9%（最高1本除き 46.9%）。三連複 7的中（1・2・8・10・11・12R、うち 1・2R は三連単も）・三連単 2。◎ 1着 6・3着内 8
- 一番の問題の内訳: P1:ROLE_P2_MISS 3（3・4・7R）、P1:ROLE_W_MISS 2（5・12R）、P1:ROLE_P3_MISS 2（2・9R）、P1:COMPRESSION_LOSS 1（6R）、P2:HIT_BUT_LOSS 2（8・11R）、OK 2（1・10R）
- 個別レースの行動: 既存候補に紐付け 9R（2・3・5・6・7・8・10・11・12R）、NO-CHANGE 3R（1・4・9R）、新候補 0、修正（P0）1（累計の条件の抜け、本PR）

| 日付 | レース | 区分 | 仮説 | 検証方法 | 状態 |
|---|---|---|---|---|---|
| 2026-11-30 | 8,10,11R | P1 | 着順の組が役割の全組合せにあったのに三連単が圧縮で外れた（累計 18R、最も多い断線の型）。10・11R は1着候補が複数なのに頭が◎1頭 | 既存の EXACT_2HEAD（36R、最高1本除き 57.8→75.0）・SINGLE_*（24R）・EXACT_UNIV_FILL（12R）で同じ30点比較。新しい候補は作らない | 影で計測中（既存） |
| 2026-11-30 | 3,4R（2歳） | P1 | 2歳戦の2着の取りこぼし（2着∈P2：2歳 22R 55%、ほか 46R 76%）は勝ち馬W外と同じく指数の土台の薄さによる | MKT50 が 2歳の連順位5位内を改善しているので既存で追う。個別条件の成績（世代）の 2着∈P2 を毎晩見て、30R で再点検 | 監視（既存） |
| 2026-11-30 | 5,12R | P1 | 人気上位（2〜4番人気）の勝ち馬が勝ち順位6〜7位で W外（累計 W外 22R の主な型）。12R は MKT50・NOPOS で 7→3位 | MKT50（60R、順位差 −0.483・上側 0.033）を 100R で自動判定 | 影で計測中（既存） |
| 2026-11-30 | 全体 | KIEP | 69R で単調でない成分は brs・cpu・front_bonus・isv・lis・mpa・wda（isv が × に戻った：上位 0.344＜中位 0.37、36R）。wda~front_bonus の順位相関 0.612→0.632 で重複が続く。mpa は 3着内 AUC 0.474 | 100R で 3着内 AUC 0.55 未満なら registry が KCP_ABLATE_* を自動登録（同時3本）。NOPOS・POS_NOBACK が mpa・brs を比較中。同じ狙いの候補は作らない | KCP の自動登録待ち |
| 2026-11-30 | 全体 | KCP | 合成（win_score 0.650・place_score 0.652）が人気（pop 0.682）を下回るまま（69R、差 −0.03）。今日は bsi 0.736・place_score 0.683 が pop 0.649 を上回った（1日） | 毎晩の差を追う。人気を混ぜる MKT30・MKT50 が比較中 | 監視 |

## 2026-12-04 反省会（Blue・Red・Purple、Claude による LEVEL-1〜2、ChatGPT の独立反証 LEVEL-3 待ち）
- 実績: 12R すべて FORMAL・締切超過 0・警告 0・情報源3種（キンタロー・競馬ブック・水分ボンバー）12/12。直前見直しで Rev2 が効いたのは 7R（3・4・5・7・8・11・12R、ほかは券面不変）。投資 34,300円・払戻 29,050円・PFS 84.7%（最高1本＝9R を除き 53.4%、2本除き 30.6%）。三連複 5的中（2・4・5・8・9R、うち 2・8R は投資割れ）・三連単 1（9R）。◎ 1着 2・3着内 5。精算 12R を券面から再計算して全一致（8R の出走取消、1・5R の競走中止、12R の2着同着とも正しい、再精算なし）
- 一番の問題の内訳（機械）: P1:ROLE_W_MISS 4（1・6・7・10R）、P2:HIT_BUT_LOSS 2（2・8R）、P1:ROLE_P3_MISS 2（4・11R）、P1:ROLE_P2_MISS 1（5R）、P1:COMPRESSION_LOSS 1（3R）、P0:DEAD_HEAT 1（12R、記録の旗で欠陥ではない）、OK 1（9R）。反省会の見直し: 3・12R は「勝ち順位1位の馬が POF で本命禁止→◎のずれ＋◎1頭軸」、11R は「本命禁止の多数化で◎が勝ち順位10位」、2・4・8R は三連単の頭が◎1頭（券面）
- 個別レースの行動: 既存候補に紐付け 6R（1・7R MKT50_CLOSE、2・8R SINGLE_*、3・12R NOMKT）、新候補 1（11R FD_MAJORITY）、修正（P0）1（challengers.replay、11R で発見）、NO-CHANGE 5R（4・5・6・9・10R）
- P0: 結果既知の参考値の再計算 challengers.replay が、凍結時の本命禁止（5-2 強制降格・MOP・POF）を engine._rank の作り直しで落としていた（docstring は「凍結時の値をそのまま使う」）。81R 中 9R（Rev2 を含め 160券面中 18）で BASE の再計算が本番の券面と違った。修正後 160/160 で一致。12/02 の参考値（MKT50_CLOSE・MKT_PLACE50 の登録根拠）は BASE と候補に同じ誤差が入っていたため結論は変わらない（69R で再計算：BASE 153,360→158,370円、MKT50_CLOSE 165,130→171,790円、MKT_PLACE50 158,690→193,480円、どちらも BASE 以上のまま）
- 発走前 Red の規則を新版に（RULES_AT 2026-12-04T23:30）: P3_HONMEI_LOW_RANK（◎の勝ち順位が4位以下）を追加。11R は発走前の指摘が 0件だった。過去 160券面に当てると 12/04 11R の2券面だけで出る。過去の R*.gov.json は書き換えない

| 日付 | レース | 区分 | 仮説 | 検証方法 | 状態 |
|---|---|---|---|---|---|
| 2026-12-04 | 1,7,10R | P1 | 人気上位（1〜2番人気）の勝ち馬を勝ち順位5〜8位に置く型が今日 3R（11/30 の 5・12R と合わせ 5R）。1・7R は三強型で、人気を混ぜると 5→1・5→3位 | 既存の MKT50_CLOSE（三強・混戦だけ、24R に）・MKT50（84R）で比較。新しい候補は作らない | 影で計測中（既存） |
| 2026-12-04 | 2,4,8R | P1 | 三連複は当たり三連単を外した 3R はすべて頭が◎1頭（発走前 Red の C1 が 3R とも当たり）。2・8R は勝ち馬が W 内 | 既存の SINGLE_A/B/C（36R に）・EXACT_UNIV_FILL（36R に）。今日は SINGLE_C が本番 84.7%→163.2%、EXACT_UNIV_FILL 138.2%（1日、目安にもならない） | 影で計測中（既存） |
| 2026-12-04 | 3,12R | P1 | 勝ち順位1位の1番人気が POF で本命禁止になり、繰り上がった◎が着外（累計 81R で勝ち順位1位の本命禁止は 9回、その馬の3着内 3・1着 2） | 既存の NOMKT（POF・MOP を外す、48R に）。標本が少なく判断できない | 影で計測中（既存） |
| 2026-12-04 | 11R | P1（構造） | 重い別定で 5-2 の「690kg以上」が全頭に当たり、免れた1頭（勝ち順位10位）が◎に。全頭禁止なら勝ち順位1位が◎になるので、規則の効き方が不連続 | 新しい影の候補 FD_MAJORITY（半数以上が本命禁止なら◎は勝ち順位1位）。参考値 81R で券面が変わるのは 1R だけ。30R 以上本番と同じ券面なら RED-5 で不採用 | 影の候補に登録 |
| 2026-12-04 | 全体 | KCP | 81R で合成（tpi 0.664・win_score 0.659・place_score 0.662）は人気（pop 0.684）を下回るまま（差 −0.02、11/30 は −0.03）。今日の 12R は tpi 0.741 が pop 0.692 を上回ったが、1着 AUC は pop 0.806 が上（1日） | 毎晩の差を追う。人気を混ぜる MKT30・MKT50・MKT50_CLOSE・MKT_PLACE50 が比較中 | 監視 |
| 2026-12-04 | 全体 | KIEP | 単調でない成分は brs・cpu・front_bonus・lis・mpa・wda（isv は ○ に戻った）。wda~front_bonus の順位相関 0.636（0.632 から上昇）で重複が続く。mpa の 3着内 AUC 0.472・wda 0.497 は識別なし | 100R で 3着内 AUC 0.55 未満なら registry が KCP_ABLATE_* を自動登録（最も早い成分で残り約 20R）。同じ狙いの候補は作らない | KCP の自動登録待ち |
| 2026-12-04 | 全体 | KAP | FLAGGED（直近36R 対 それ以前45R）。CONCEPT:dcr 0.53→0.333 は dcr が全頭同値でない 3R だけの数字、SOURCE:official 0→0.333 は公式コメント（重賞・特別だけ）の取得の増加で、予想の環境変化ではない | 検知だけで本番は変えない。dcr・official は標本が増えるまで監視 | 監視 |

## 2026-12-05 反省会（Blue・Red・Purple、Claude による LEVEL-1〜2、ChatGPT の独立反証 LEVEL-3 待ち）
- 実績: 12R すべて FORMAL・締切超過 0・警告 0・情報源3種 12/12。Rev2 が有効 9R（券面が変わったのは 1・6・7・9・11R）、初版のまま 3R（5・8・10R）。投資 33,800円・払戻 9,820円・PFS 29.1%（最高1本＝2R を除き 16.8%、2本除き 5.8%）。三連複 3的中（2・5・12R、5R は投資割れ）・三連単 0。◎ 1着 3（3・4・12R）・3着内 6。精算 12R を券面から再計算して一致（9R の出走取消1番は券面に無く返還 0）。
- 一番の問題の内訳（機械）: P1:ROLE_W_MISS 6（1・2・5・7・8・9R）、P1:ROLE_P2_MISS 3（3・6・10R）、P1:ROLE_P3_MISS 1（4R）、P1:COMPRESSION_LOSS 1（11R、見直し：圧縮ではなく◎1頭軸の組み立てで NOT_FORMED）、OK 1（12R）。勝ち馬・2着馬の 9頭が 2〜4番人気なのに指数 5〜10位（2歳戦 4R はすべて）。
- 個別レースの行動: 既存候補に紐付け 8R（1・5R MKT50_CLOSE、2R MKT50・MKT_PLACE50 の 2歳分割、3・7・12R MKT_PLACE50、4R MKT30・MKT30_PICKS、11R AXIS2・EXACT_UNIV_FILL）、修正 1（11R、review の説明文、本PR）、NO-CHANGE 4R（6・8・9・10R）、新候補 0。
- 算式の版: formula_sha 3579c269394f→705d64da8208（12/05 20:15 記録）。engine の変化は #606（P0、NO_HONMEI_MAJORITY_IGNORE=True）で、registry の昇格によるものではない。tickets の実装 sha の変化は影の候補用の追加（TRIO_FILL・EXACT_PICK など、本番の値は None）で、12/04 の replay 修正後に BASE の再計算が凍結券面 160/160 と一致。PROVENANCE.md の FD_MAJORITY の行が「本番 False・不連続を残したまま」と古かったので本PRで直した。

| 日付 | レース | 区分 | 仮説 | 検証方法 | 状態 |
|---|---|---|---|---|---|
| 2026-12-05 | 2,3,6,8R（2歳） | P1（条件） | 2歳戦では指数が人気に負ける差が古馬より大きい（レース内3着内 AUC：2歳 26R tpi 0.610 対 人気 0.655、古馬 67R 0.668 対 0.692）。今日の 2歳 4R はすべて 2〜4番人気で指数 7〜10位の馬が1・2着。2歳の過去走が少なく bsi・isv が不安定（UNSTABLE の −2）なことが原因の候補 | 既存の MKT50（2歳 24R で勝ち馬の平均順位 3.67→3.46、古馬 60R は 3.83→3.12）・MKT_PLACE50（2歳 8R）を 2歳と古馬に分けて毎晩追う。人気を混ぜる同じ狙いの候補が比較中なので新候補は作らない（11/30 の Red 指摘と同じ判断） | 影で計測中（既存・分割集計） |
| 2026-12-05 | 1,7,9R | P1 | 勝ち馬3頭が bta −6（第2障害の区間が遅い評価）の 2〜4番人気。bta の減点が強すぎるのでは | 累計で人気1〜4番の馬を bta 段階別に見ると3着内率 −6 33%（24頭）・−3 42%・0 44%・+3 50%・+6 49% と単調で、今日の3例は偶然の範囲。11/23 の不支持と同じ | 不支持（新候補なし） |
| 2026-12-05 | 11R | P1（構造） | 混戦（上位差 0.32）の◎1頭軸で、◎抜きの役割馬3頭の組が作られない（NOT_FORMED）。機械は COMPRESSION_LOSS と表示して原因を取り違えやすい | 既存の AXIS2（84R）・EXACT_UNIV_FILL（36R）で比較。説明文を経路で分ける修正（本PR、id・件数は不変） | 影で計測中（既存）・表示は修正 |
| 2026-12-05 | 全体 | KCP | 93R で合成（tpi 0.652・win_score 0.644・place_score 0.651）は人気（pop 0.682）を下回る差が −0.030 に広がった（12/04 は −0.020）。今日の 12R は tpi 0.567 対 pop 0.669 と大きく負けた | 次の開催日に mpa（91R・0.488）・wda（92R・0.496）・brs（91R・0.504）などが 100R に達し、registry が KCP_ABLATE_*（同時3本まで）を自動登録する見込み。同じ狙いの候補は作らない | KCP の自動登録待ち |
| 2026-12-05 | 全体 | KIEP | 単調でない成分は brs・cpu・front_bonus・lis・mpa・wda のまま（brs は上位と下位が同じ 0.339）。wda~front_bonus の順位相関 0.639（0.636 から上昇）。官公式コメントの取得率 0.129（重賞・特別だけ）。bsi の 3着内 AUC は 0.673→0.678 で人気並み | KCP の自動登録で外す候補が比べられる。wda・front の二重計上は KCP_ABLATE の結果を見てから | 監視 |
| 2026-12-05 | 全体 | KDP・KSP・KAP | 混戦 25R 41.1%・三強 13R 45.8%・二強 15R 56.5% に対し一強 40R 112.6%（12/04 125.0% から低下）。KSP は 93R・8開催日で回収 74.9%（最高1本除く 61.1%）・最大ドローダウン 90,300円（85R）。KAP は FLAGGED（直近36R 回収 66.4% 対 それ以前 80.4%、CONCEPT:bsi 0.62→0.717 は bsi の識別力が上がった側の変化、official 0.211→0 は特別戦の少なさ） | 型ごとの券面は SINGLE_C・MKT50_CLOSE で比較中。資金の結論は出さない。検知だけで本番は変えない | 監視 |

## 2026-12-06 反省会（Blue・Red・Purple、Claude による LEVEL-1〜2、ChatGPT の独立反証 LEVEL-3 待ち）
- 実績: 12R すべて FORMAL・締切超過 0・警告 0・情報源3種 12/12。Rev2 が有効 8R（1・3〜8・10R）、初版のまま 4R（2・11・12R は変更なし、9R は直前見直しが実行されず＝P0）。投資 33,800円・払戻 25,340円・PFS 75.0%（最高1本＝10R を除き 5.0%、2本除き 0.0%）。三連複 2的中（2R は投資割れ・10R）・三連単 1（10R 5-4-10）。◎ 1着 1（10R、7番人気）・3着内 5。精算 12R を券面から再計算して一致（4R の出走取消2番は券面に無く返還 0）。
- 一番の問題の内訳（機械）: P1:ROLE_W_MISS 5（1・3・5・7・8R）、P1:ROLE_P2_MISS 2（9・11R）、P1:COMPRESSION_LOSS 2（4・6R、どちらも◎1頭軸の組み立てで NOT_FORMED）、P1:ROLE_P3_MISS 1（12R）、P2:HIT_BUT_LOSS 1（2R）、OK 1（10R）。見直し：9R は P0:CHECK10_MISSED を一番に。今日は bta −6 の馬が 114頭中11頭なのに、うち7頭が1・2着（1R の1・2着、7R の1・2着、3R の1着、5R・11R の2着）。
- 個別レースの行動: 新候補 1（KCP_ABLATE_bta_FULL、1R を代表に 3・7・11R も紐付け、#629）、既存候補に紐付け 5R（2・4・6・10・12R）、修正 1（9R、#628）、NO-CHANGE 2R（5・8R）。
- P0: 9R の直前見直しの欠落（ランナーの間隔 18:18:24→18:24:07 が窓 18:20〜18:24 を覆った）。空白そのものは実行環境（ランナーの停止・遅れ、同じワーカーの地方版の処理の可能性）でコードでは直せないので報告に含める。黙って飛ばす欠陥は #628 で修正。
- 算式の版: formula_sha 705d64da8208 のまま（12/05 から変化なし）。昇格・戻す・引退なし（最長 96R）。KCP の自動登録 3本（mpa・brs・wda）と queue の KCP_ABLATE_brs_FULL（#623）・KCP_ABLATE_bta_FULL（#629）は次の開催日から比較。

| 日付 | レース | 区分 | 仮説 | 検証方法 | 状態 |
|---|---|---|---|---|---|
| 2026-12-06 | 1,3,5,7,11R | P1・KAP | 12月に入って bta（第2障害の区間の評価）の向きが消えた。WET の全馬で 11月 69R は bta 負の3着内率 0.20・正 0.38、12月 36R は 0.34・0.35。KAP も CONCEPT:bta 0.605→0.522 を検知。冬の馬場（凍結・砂の入れ替え・障害の傾斜の変化）で過去の障害区間の秒数が今の力を表さなくなった、または近走の障害区間が 11月の重い馬場の記録で古くなった可能性 | 影の候補 KCP_ABLATE_bta_FULL（TPI と win_bta の両方から外す）を前向きで比べる。結果既知の参考値（近似）は 11月で悪化・12月で改善なので、月別に分けて見る。本番の BTA_BANDS は変えない | 影で計測（新規 #629） |
| 2026-12-06 | 4,6R | P1（構造） | 三強の型（上位差 0.15・3.36）で◎が4着に落ち、1〜3着がすべて役割内なのに◎1頭軸の三連複が全滅。三強は累計 16R で回収 37.2% | 既存の AXIS2_CLOSE（4R 的中）・EXACT_UNIV_FILL（6R 的中）・MKT50_CLOSE で比較。10R（混戦）の反例（AXIS2_CLOSE・MKT50_CLOSE が 21,100円を失う）も含めて判断 | 影で計測中（既存） |
| 2026-12-06 | 1,9,11R | P1 | 2着馬の P2 外は 1・3番人気（1R・9R）と 6番人気（11R）。MKT_PLACE50 は 9R で 2着を P2 に入れたが払戻は同じ | 既存の MKT_PLACE50（48R）で比較。新候補は作らない | 影で計測中（既存） |
| 2026-12-06 | 全体 | KCP | 105R で合成（tpi 0.649・win_score 0.641・place_score 0.650）は人気（pop 0.682）を下回る差 −0.033（12/05 は −0.030）。今日の 12R は tpi 0.626 対 pop 0.689 | mpa（0.500）・brs（0.496）・wda（0.498）が 100R に達し KCP_ABLATE_* を自動登録（同時3本）。bta は 0.577 で自動登録の外だが、12月の低下を KCP_ABLATE_bta_FULL で確かめる | 自動登録済み・比較待ち |
| 2026-12-06 | 全体 | KIEP | 単調でない成分は brs・cpu・dcr・front_bonus・lis・mpa・wda（dcr は 4R だけ）。wda~front_bonus の順位相関 0.639→0.619。公式コメントの取得率 0.129→0.114（特別戦だけ）。bta は累計では単調（0.39/0.29/0.24）だが 12月は崩れた | KCP_ABLATE の結果で wda・front の二重計上を判断。bta は上の候補 | 監視 |
| 2026-12-06 | 全体 | KDP・KSP・KAP | 混戦 27R 69.0%（10R の1本で 41.1% から上昇）・三強 16R 37.2%・二強 18R 47.0%・一強 44R 103.8%。KSP 105R・9開催日で回収 74.9%（最高1本除く 62.7%）・最大ドローダウン 113,480円（97R）・連続不的中 最長 8R・的中赤字 18/38。KAP FLAGGED（直近36R 回収 63.0% 対 それ以前 81.2%、CONCEPT:bta・lis、SOURCE:official） | 型ごとの券面は AXIS2_CLOSE・SINGLE_C・MKT50_CLOSE で比較。資金の結論は出さない。検知だけで本番は変えない | 監視 |

## Owner 決定 2026-12-07（決定3・8・9・10、本番の点数・重み・閾値・指数式・券面規則・30点上限・MEC・KRS・資金方針は不変）

| 決定 | 何をしたか | 確かめ方 | 状態 |
|---|---|---|---|
| 3 中止レースへの送信を止める | 送信・再計算・再試行の前に楽天の帯広の場別レース一覧（race_card/list/RACEID/<開催コード>00）の「レース中止」行と日付つきの「帯広競馬／ばんえい競馬 第N競走以降…取り止め」告知を読み、発走前の中止レースを ABANDONED（`abandoned` に証拠・検出時刻・発走までの分）にして予想・配信・直前見直し Rev2・オッズ取得・精算の再試行をしない。予想・見直しで取る出馬表も同じ告知を読む。1 tick に一覧1ページまで（次の発走前レースが90分以内なら15分ごと、他は60分ごと）、失敗しても止めない。地方版 e6959ba9e3 と同じ考え方（keiba.go.jp は robots で不可） | `tests/test_banei_v4_owner_20261207.py`（一覧の行・告知・別の日/別の場の無視・送信なし・再試行なし・見直し中の中止・読めなくても止めない）。次の開催日の autopilot_log の CALLOFF_PROBE_FAIL の有無 | 実装（確認待ち） |
| 8 昇格条件「2場以上」の読み替え | `registry.PROMOTE_SPREAD`（登録 2026-12-07）：比較に入ったレースが2開催期間以上（楽天の開催コードの開催回、11/21〜30＝0417・12/04〜06＝0418）かつ水分帯2つ以上（engine.moisture_band の DRY/MID/WET、UNKNOWN 除く）を昇格条件に追加。PROMOTE（min_races 100 等）は変えない。12/06 時点の影30本はどれも 100R 未満で、今日の昇格可否は変わらない。100R に近い MKT30・MKT50・PICKS（96R、0417/0418・MID/WET）は満たす。MKT30_PICKS（72R）・MKT50_CLOSE・MKT_PLACE50 などは WET だけで、MID/DRY のレースが比較に入るまで昇格しない | improvement_status.md の「開催期間・水分帯」列と「広がり不足」 | 実装 |
| 9 FORMAL 表示を区別する | 配信（Issue）の見出し・券面本文の区分・日次表・Rev2 の理由・画像カードの札を ISSUE-DECLARED-FORMAL（v4.0-BAN の5つの自動 Gate 通過の自己宣言）／REFERENCE-RENDERED に。内部の判定値 `formality`（FORMAL）と券の中身は不変。84 Gate の実行認証（正式 Signed FINAL）を名乗る表示を残さない（11/23 ChatGPT 反省 P0-1） | 同テスト（本文・見出し・日次表・画像カードの札、地方版の札は元に戻る） | 実装 |
| 10 役割の組の外の券に理由を残す | `tickets.removed_ext`（removed の拡張、記録のみ）：役割の組（role_w×role_p2×role_p3）の外の券に OUTSIDE_ROLE_ANA_MARK／TRIO_FILL／EXACT_CLOSURE／HONMEI_HEAD／FORMATION、役割上は成立するが買わなかった組に NOT_SELECTED_COMPRESSION／CAP30／NO_EXACT_SHAPE／HEAD_LIMIT／COLUMN_LIMIT／AXIS ほか。`review.role_receipt_audit` が読み、未記録の未採択三連単（unlogged）と理由なしの組の外の券を数える。11/21〜12/06 の Rev1/Rev2 207 券面を作り直して券面・SHA が全件一致、105R の unlogged 7,948組→0・理由なしの組の外 0 | 同テスト（実レース3件の SHA 一致・全件に理由・旧記録は従来どおり） | 実装 |

## 2026-12-12 反省会（Blue・Red・Purple、Claude による LEVEL-1〜2、ChatGPT の独立反証 LEVEL-3 待ち）
- 実績: 12R すべて FORMAL・締切超過 0・警告 0・情報源3種 12/12。Rev2 が有効 10R、初版のまま 2R（4・5R は変更なし）。投資 34,000円・払戻 5,250円・PFS 15.4%（最高1本＝10R を除き 2.7%、2本除き 0.0%）。三連複 2的中（7R は的中赤字・10R）・三連単 0。◎ 1着 1（4R）・3着内 4。精算 12R を券面から再計算して一致。今日の全12R は昇格前の本番（KM-BAN-v4.0-static-r1）。
- 一番の問題の内訳（見直し後）: P1:ROLE_W_MISS 7（1・2・3・5・8・10・11R）、P1:COMPRESSION_LOSS 2（9・12R、どちらも◎1頭軸の組み立てで NOT_FORMED）、P1:ROLE_P3_MISS 1（4R）、P1:ROLE_P2_MISS 1（6R）、P2:HIT_BUT_LOSS 1（7R）。
- 個別レースの行動: 既存候補に紐付け 7R（1・4・5・7・9・10・12R）、NO-CHANGE 5R（2・3・6・8・11R）、新候補 0、修正 0（レース固有ではない P0 を #680 で修正）。
- 改善の仕組み: 20:13 に MKT50 が自動昇格（108R・勝ち馬の評価順位 −0.565・3着内の捕捉 +0.139・最高1本除く回収 52.1→62.0%・2開催期間・MID/WET）。本番は KM-BAN-v4.0-static-r1+MKT50@20261212、戻し先 PREV を影で比較。昇格時に全候補の登録時刻が付け直され、比較は次の開催から MKT50 のもとでやり直し（最長 0R）。
- P0: 昇格直後に、影の候補の設定が本番の変更を含まずに当たる欠陥を発見（候補の狙いと「MKT50 を外す」が混ざる）→ #680 で修正・マージ（次の開催の凍結前）。13:34 の取消確認で楽天への接続タイムアウト1件（SOURCE_HOLD、次の確認で回復、影響なし。実行環境のネットワークで、コードの欠陥ではない）。
- 算式の版: formula_sha 705d64da8208 のまま。formula_sha はコードの定数だけを覆うので、本番の設定の昇格（MKT50）では動かない。本番の変更は版名と BASE の config_sha で追う。

| 日付 | レース | 区分 | 仮説 | 検証方法 | 状態 |
|---|---|---|---|---|---|
| 2026-12-12 | 1,5,10R | P1・KAP | 12/06 の仮説（12月に bta の向きが消えた）が続く。今日も勝ち馬3頭が bta −3〜−6 で勝ち順位 8〜9位。KAP は CONCEPT:bta 0.605→0.47（12/06 は 0.522）とさらに低下、KCP の bta 3着内 AUC は 0.577→0.564 | 既存の KCP_ABLATE_bta_FULL（12R：順位差 −0.917、10R の勝ち馬 9→2位、12R は 3→6位の反例）。#680 の後は MKT50 の上で bta を外す比較になる | 影で計測中（既存、MKT50 のもとで 0R から） |
| 2026-12-12 | 1,3,4,5R | P1（条件） | クラス C（全期間 36R・PFS 32.8%、C×WET 32R・33.3%）の弱さは、人気上位を W・P3 から外す型。影の MKT50 はクラス C の 31R で回収 78.8%（本番 29.1%） | 本番に昇格した MKT50 のもとで、次の 30R のクラス C の成績を個別条件の成績で確かめる。条件つきの新候補は作らない | 本番で確認（MKT50） |
| 2026-12-12 | 8,12R | P1（条件） | クラス A は 10R・PFS 3.0%（◎1着 0・◎3着内 1）。標本が少なく判断できない | 30R に達したら個別条件の成績で再評価 | 監視 |
| 2026-12-12 | 全体 | KCP | 117R で合成（tpi 0.637・win_score 0.627・place_score 0.640）は人気（pop 0.672）を下回る差 −0.032（12/06 −0.032）。0.55 未満は jbr 0.532・cpu・lis・front 0.523・mpa 0.506・wda 0.505・brs 0.488（KCP_ABLATE_mpa・brs・wda は比較中、同時3本の上限） | 本番が人気を50%混ぜる形になり、合成と人気の差は MKT50 のもとで測り直し | 監視 |
| 2026-12-12 | 全体 | KIEP | 単調でない成分は brs・cpu・dcr・front_bonus・lis・mpa・wda（12/06 と同じ）。wda~front_bonus の順位相関 0.619→0.614。公式コメントの取得率 0.114→0.103（特別戦だけ）。bta は累計で単調（0.374/0.299/0.253）を保つが差が縮む | 既存の KCP_ABLATE_wda・KCP_ABLATE_bta_FULL。新候補なし | 監視 |
| 2026-12-12 | 全体 | KDP・KSP・KAP | 一強 53R 89.7%（44R 103.8% から低下）・混戦 28R 66.5%・二強 19R 44.4%・三強 17R 35.1%。KSP 117R・10開催日で回収 68.8%（最高1本除く 57.8%・3本除く 46.2%）・純損益 −103,170円・最大ドローダウン 126,930円（109R）・連続不的中 最長 8R・的中赤字 19/40R（開催日が少なく目安にもならない）。KAP FLAGGED（直近36R 回収 39.8% 対 それ以前 81.7%、CONCEPT:tpi 0.664→0.575・win_score 0.659→0.555・bta・brs・mpa・bwl） | 合成そのものの識別力が直近で落ちている。MKT50 の昇格がその手当てになるかを次の開催から見る。資金の結論は出さない | 監視 |

## 2026-12-13 反省会（Blue・Red・Purple、Claude による LEVEL-1〜2、ChatGPT の独立反証 LEVEL-3 待ち）
- 実績: 12R すべて FORMAL・締切超過 0・情報源3種 12/12。本番 MKT50 の2開催日目（初の全日）。Rev2 が有効 1R（10R）、初版のまま 11R（すべて直前見直しの窓を実行の空白で逃した MISSED_WINDOW）。投資 34,300円・払戻 52,330円・PFS 152.6%（最高1本＝10R を除き 66.6%、2本除き 25.5%）。三連複 4的中（3・7・10・12R）・三連単 2（7R 10-3-6・10R 9-7-4）。◎ 1着 2（7・10R）・3着内 5。精算 12R を券面と確定払戻から再計算して一致（6R 取消9番は券に無く返還 0、1R 競走中止6番は did_not_finish）。
- 一番の問題の内訳（見直し後）: P1:ROLE_W_MISS 4（1・4・6・8R）、P1:COMPRESSION_LOSS 3（2・5・11R、どれも◎1頭軸の組み立てで NOT_FORMED）、EXACT 2（3・12R、三連単の頭が◎1頭）、P1:ROLE_P2_MISS 1（9R）、OK 2（7・10R）。機械の P1:XDI_FINISHER（3・5・10R）は断線ではないので見直した。
- 個別レースの行動: 既存候補に紐付け 6R（2・3・4・7・11・12R）、NO-CHANGE 6R（1・5・6・8・9・10R）、新候補 0、修正 0。
- 改善の仕組み: 昇格・戻す・引退・不採用なし。MKT50 のもとで全候補 12R（判断は 100R から）。戻し先 PREV は 12R で最高1本除き 169.9%（本番 66.6%）だが、9R は MKT50 が勝ち馬を 7→2位に上げた反例もあり、戻すかは registry の事前固定の条件に任せる。
- P0: 直前見直しの欠落 11R（CHECK10_MISSED）。ログの 5分超の実行の空白が 13〜21時に約35回（12/06 5回・12/12 13回から増加）。ばんえいのコードの欠陥ではなく、記録・警告・オッズ取得は #628 どおり働いた。ランナー側（定期タスク km-local-race-day-autopilot と同じワーカー、日曜の中央版の処理との重なりが疑わしい）として報告。凍結は発走の約22〜34分前、配信はすべて締切前。
- 算式の版: formula_sha 705d64da8208 のまま（12/05 から。本番の変更は版名と config_sha で追う）。

| 日付 | レース | 区分 | 仮説 | 検証方法 | 状態 |
|---|---|---|---|---|---|
| 2026-12-13 | 2・5・11R（＋C3 当たり 8/12R） | P1 | ◎1頭軸の三連複が、1〜3着とも役割内でも NOT_FORMED で全滅する型が続く（12/12 は 9・12R、今日 2・5・11R）。◎の3着内率（今日 5/12）が軸の信頼に足りない | 既存の AXIS2（今日 2・11R で三連複）・AXIS2_CLOSE（2R）・EXACT_UNIV_FILL・SINGLE_*。勝ち順位不変の候補は今の昇格条件で動かない構造（OD-BAN-20261208-OBJECTIVE-CLASS で Owner 判断待ち） | 影で計測中（既存） |
| 2026-12-13 | 2・12R | P1（後知恵の点検つき） | 上位2頭の差が小さいレース（2R 1.69・12R 0.35）で、MKT50 が◎を tpi 1位の馬から人気の馬へ変え、勝ち馬を◎から外した | PREV（戻し先）と MKT50 の比較（registry）。1日の2例では判断しない。MKT50 の昇格根拠は 108R で勝ち馬の評価順位 −0.565 | 監視（新候補なし） |
| 2026-12-13 | 1・4・6R | P1（条件） | クラス C（累計 41R・PFS 44.0%、C×WET 37R・45.6%）は今日も 4R 中 3R が勝ち馬W外（6〜9番人気の勝ち馬）。人気を混ぜても拾えない型 | 12/12 の決定どおり MKT50 のもとで 30R（今 4R）を個別条件の成績で確かめる。同じ狙いの新候補は作らない | 本番で確認（MKT50、4/30R） |
| 2026-12-13 | 全体 | KCP | 129R で合成（place_score 0.640・tpi 0.636・win_score 0.624）は人気（pop 0.666）を下回る差 −0.026（12/12 −0.032 から縮小）。bsi 0.661（96R）は人気並み。0.55 未満は jbr 0.537・cpu・lis・front 0.521・mpa 0.509・wda 0.502・brs 0.477（mpa・brs・wda は KCP_ABLATE で比較中、同時3本の上限） | 自動登録の条件は変えない。比較中の KCP_ABLATE_* は MKT50 のもとで 12R | 監視 |
| 2026-12-13 | 全体 | KIEP | 単調でない成分は brs・cpu・dcr・front_bonus・lis・mpa・wda（12/12 と同じ）。重複 wda~front_bonus 0.617（0.614）。取得率 kintaro・keibabook・sbo 1.0、公式コメント 0.093（特別戦だけ、0.103 から低下）。bwl が 8R で判定に入った（AUC 0.556） | 既存の KCP_ABLATE_wda・KCP_ABLATE_bta_FULL。新候補なし | 監視 |
| 2026-12-13 | 全体 | KDP・KSP・KAP | 一強 57R 83.3%（89.7% から低下）・混戦 31R 75.7%（66.5%）・二強 22R 43.6%（44.4%）・三強 19R 96.9%（35.1% から 10R の的中で上昇）。KSP 129R・11開催日で回収 76.7%（最高1本除く 66.7%・3本除く 51.6%）・純損益 −85,140円・最大ドローダウン 140,130円（121R）・連続不的中 最長 8R・的中赤字 19/44R（開催日が少なく目安にもならない）。KAP FLAGGED（直近36R 74.9% 対 それ以前 81.2%、CONCEPT:brs 0.504→0.41・bta 0.587→0.504・bwl 0.534→0.621。12/12 に出ていた tpi・win_score は今日の結果で検知から外れた） | 二強の弱さは SINGLE_C・AXIS2_CLOSE で比較中。bta の向きの変化は KCP_ABLATE_bta_FULL（今日 6R は反例）。資金の結論は出さない | 監視 |

## 2026-12-14 反省会（Blue・Red・Purple、Claude による LEVEL-1〜2、ChatGPT の独立反証 LEVEL-3 待ち）
- 実績: 12R すべて FORMAL・締切超過 0・情報源3種 12/12・警告 0。本番 MKT50 の3開催日目。直前見直しは 12R すべて REVISION_2（12/13 の CHECK10_MISSED 11R は再発せず）。投資 34,200円・払戻 28,610円・PFS 83.7%（最高1本＝5R を除き 39.9%、3本除き 23.9%）。三連複 6的中（1・3・4・5・7・8R）・三連単 3（3・5・8R）。◎ 1着 4（3・5・8・10R）・3着内 8。精算 12R を券面と確定払戻から再計算して一致（2R 競走中止7番は did_not_finish）。Rev1 15,260円→Rev2 28,610円。
- 一番の問題の内訳（見直し後）: P1:ROLE_W_MISS 2（2・7R）、P1:COMPRESSION_LOSS 2（6・9R、◎1頭軸 NOT_FORMED）、P1:ROLE_P2_MISS 2（10・12R）、P1:ROLE_P3_MISS 1（11R）、EXACT 2（1・4R）、OK 3（3・5・8R）。
- 個別レースの行動: 既存候補に紐付け 6R（1・4・5・6・9・11R）、NO-CHANGE 6R（2・3・7・8・10・12R）、新候補 0、修正 0。
- Purple の自動裁定（実行）: 発走前 Red の C1_MULTI_W_SINGLE_HEAD（107R・倍率 1.01）と C3_HUB_ALL_TRIO（103R・1.01）を REJECT-WITH-REASON、governance.RULES_AT 2026-12-14T23:30 の新版で発走前に出さない（定義・過去の記録は残し、表に「不採用」と表示）。影の候補 NEP_TRIM（36R 中 35R が本番と同じ券）を REJECT-WITH-REASON（registry.OWNER_DECISIONS）。
- 改善の仕組み: 昇格・戻す・引退なし。MKT50 のもとで全候補 24R（判断は 100R）。
- P0: なし（警告 0、GOV_FAIL・ERROR・ban tick exit 0、情報源欠落 0、E3/E4 0）。
- 算式の版: formula_sha 705d64da8208 のまま。

| 日付 | レース | 区分 | 仮説 | 検証方法 | 状態 |
|---|---|---|---|---|---|
| 2026-12-14 | 7・11R（累計クラス A 12R） | P1（条件） | クラス A は勝ち馬W内 5/12・◎1着 0/12・PFS 5.0%。勝ち馬の勝ち順位は全候補で平均 5前後（10頭前後で無作為並み）＝指数が A の勝ち馬を見分けていない。A は上位の力が接近して◎1頭への集中が合わない | A の影の比較が 20R に達したら、AXIS2（12R で 28,490円、大半は1レース）が最高1本を除いても本番を上回るか確かめ、上回れば A 限定の2頭軸の候補を1本だけ登録（今は標本不足で作らない） | 監視（12/20R） |
| 2026-12-14 | 6・9R（12/12 9・12R、12/13 2・5・11R） | P1 | ◎1頭軸の三連複が、1〜3着とも役割内でも NOT_FORMED で全滅する型が3開催日続く（今日 2R） | 既存の AXIS2・AXIS2_CLOSE・EXACT_UNIV_FILL・SINGLE_*（今日 9R で AXIS2 系 +1,280円）。勝ち順位不変の候補は今の昇格条件で動かない構造（OD-BAN-20261208-OBJECTIVE-CLASS で Owner 判断待ち） | 影で計測中（既存） |
| 2026-12-14 | 1R（12/13 2・12R） | P1（後知恵の点検つき） | MKT50 が◎を tpi 1位の馬から人気の馬へ変えて勝ち馬を頭から外す型 | PREV と MKT50 の比較（registry、24R）。今日は PREV が本番より下（最高1本除き 29.9% 対 36.5%）で両方向 | 監視（新候補なし） |
| 2026-12-14 | 全体 | KCP | 141R で合成（place_score 0.641・tpi 0.638・win_score 0.627）は人気（pop 0.672）を下回る差 −0.031（12/13 −0.026 から拡大）。bsi 0.663（108R）は人気並み。0.55 未満は jbr 0.542・cpu 0.535・lis 0.527・front 0.522・mpa 0.512・wda 0.501・dcr・brs 0.482（mpa・brs・wda は KCP_ABLATE で比較中、同時3本の上限） | 自動登録の条件は変えない。KCP_ABLATE_* は MKT50 のもとで 24R | 監視 |
| 2026-12-14 | 全体 | KIEP | 単調でない成分に jbr が加わった（上位 0.380・中位 0.288・下位 0.298、差は小さい）。他は brs・cpu・dcr・front_bonus・lis・mpa・wda（12/13 と同じ）。重複 wda~front_bonus 0.624（0.617）。取得率 kintaro・keibabook・sbo 1.0、公式コメント 0.085（特別戦だけ、0.093 から低下） | jbr は 141R の3着内 AUC 0.542 で 100R 以上・0.55 未満だが、KCP の同時3本の上限で自動登録待ち。新候補は作らない（KCP_ABLATE と同じ狙い） | 監視 |
| 2026-12-14 | 全体 | KDP・KSP・KAP | 一強 67R 77.4%（83.3% から低下）・混戦 31R 75.7%（今日なし）・二強 23R 66.4%（43.6% から 5R の三連単で上昇）・三強 20R 92.1%（96.9%）。KSP 141R・12開催日で回収 77.3%（最高1本除く 68.2%・3本除く 54.4%）・純損益 −90,730円・最大ドローダウン 140,130円（133R）・連続不的中 最長 8R・的中赤字 21/50R（開催日が少なく目安にもならない）。KAP FLAGGED（直近36R 84.1% 対 それ以前 74.9%、CONCEPT:cpu 0.506→0.600・dcr 0.482→0.571、どちらも判定R の少ない成分。12/13 の brs・bta・bwl は検知から外れた） | 検知だけで本番は変えない。cpu・dcr は判定 32R・5R と少なく原因の候補は作らない | 監視 |

## 2026-12-19 反省会（Blue・Red・Purple、Claude による LEVEL-1〜2、ChatGPT の独立反証 LEVEL-3 は 12/19 夜の指令を受領・回答済み #792）
- 実績: 12R すべて FORMAL（v4.0の自動検査6群での判定）・締切超過 0・情報源3種 12/12・警告 0。本番 MKT50 の4開催日目（開催期間 0419、水分 MID 2.4%）。直前見直し 12/12R（REVISION_2 11・変更なし 1）。投資 34,300円・払戻 18,900円・PFS 55.1%（最高1本＝6R を除き 34.4%、3本除き 6.6%）。三連複 5的中（2・3・6・8・9R）・三連単 1（6R）。◎ 1着 4（2・6・8・9R）・3着内 6、勝ち馬W内 11/12。精算 12R を券面と確定払戻から再計算して一致。Rev1 9,660円→Rev2 18,900円（見直しのあった 11R）。
- 一番の問題の内訳（見直し後）: P1:ROLE_P2_MISS 3（7・10・11R）、P1:COMPRESSION_LOSS 2（5・12R、◎1頭軸 NOT_FORMED）、EXACT 2（3・8R）、P1:ROLE_W_MISS 1（1R）、P1:ROLE_P3_MISS 1（4R）、P2:HIT_BUT_LOSS 1（2R）、OK 2（6・9R）。勝ち馬は 11/12 で W に入ったのに三連単は 1/12＝予想より券の形（◎1頭の頭・1頭軸）で失った日。
- 個別レースの行動: 既存候補に紐付け 9R（2・3・4・5・7・8・9・11・12R）、NO-CHANGE 3R（1・6・10R）、新候補 0、修正 0。
- P0: なし（警告・GOV_FAIL・ERROR・ban tick exit・情報源欠落・E3/E4 すべて 0）。P2 の修正 1件：review.primary_issue（同着・xdi の記録の印を一番の問題に選ばない）。
- 改善の仕組み: 昇格・戻す・引退・不採用なし。MKT50 のもとで全候補 36R（判断は 100R、あと 64R＝約6開催日）。目的別の判定（券面・2・3着）は 12/19 から 12R。
- 隣どうしの馬番の前向きの記録（12/18 (p)、K＝6 の入れ替え）: 12R で 18,900→25,160円（8R +920・9R +5,340）、隣の組の実数/期待 3/7.0（z −1.9）。1開催日で読めない。
- 算式の版: formula_sha 705d64da8208 のまま。

| 日付 | レース | 区分 | 仮説 | 検証方法 | 状態 |
|---|---|---|---|---|---|
| 2026-12-19 | 2〜5R（2歳 累計 51R） | P1（条件） | 2歳は PFS 40.7%（最高1本除き 30.7%）・◎1着 18%・三連単 3/51 で、2歳以外（92.8%・27%・11/102）より明らかに弱い。若馬は◎1頭に頭を決める力が足りず、頭を2頭に分ける方が合う | 「2歳は EXACT_2HEAD の券・それ以外は本番の券」を保存済みの影の券から計算する（新しい影は要らない）。事前固定：12/20 以降に発走した 2歳の STRICT 30R で、純収支の差が正、かつ最高1本を除いた回収率でも本番を上回れば、2歳限定の2頭の頭の候補を1本だけ登録。満たさなければ棄却 | 記録中（0/30R） |
| 2026-12-19 | 12R（単勝 1.5倍以下 累計 8R） | P1 | 人気の順位だけを混ぜる式は 1.0倍と 3.0倍の1番人気を区別せず、圧倒的人気を◎から外して全損する（◎でなかった 4R は4回ともその馬が勝ち） | 単勝 1.5倍以下の1番人気が 15R に届いたら、MKT50 のもとでの◎との成績を比べ、外した側が負け続けていれば「オッズの大きさ」を使う候補を1本だけ登録 | 監視（8/15R、MKT50 のもとでは 3R） |
| 2026-12-19 | 5・12R（12/13 2・5・11R、12/14 6・9R） | P1 | ◎1頭軸の三連複が、1〜3着とも役割内でも NOT_FORMED で全滅する型が MKT50 の 36R で 7R | 既存の AXIS2・AXIS2_CLOSE・EXACT_UNIV_FILL・SINGLE_*。36R の最高1本除きは AXIS2_CLOSE 71.7%・AXIS2 69.1%・EXACT_UNIV_FILL 71.2%・SINGLE_B 77.1% 対 本番 68.5% で差は小さい（6R のように◎1頭が効く回で失う）。目的別の判定は 100R | 影で計測中（既存） |
| 2026-12-19 | 11R（クラス A 13R） | P1（条件） | A は◎1着 0/13・PFS 4.6% | 12/14 の仮説のまま。AXIS2 の A での 73% は 12/05 11R を除くと 8% | 監視（13/20R） |
| 2026-12-19 | 全体 | KCP | 153R で合成（place_score 0.645・tpi 0.641・win_score 0.63）は人気（pop 0.68）を下回る差 −0.035（12/14 −0.031）。bsi 0.666（120R）は人気に近い。0.55 未満は jbr 0.543・bwl 0.536・cpu 0.53・lis 0.528・front 0.52・mpa 0.512・wda 0.505・dcr 0.5・brs 0.483 | 自動登録の条件は変えない。mpa・brs・wda は比較中（36R、順位差 +0.111・−0.111・−0.056）で同時3本の上限、jbr・front は空き待ち | 監視 |
| 2026-12-19 | 全体 | KIEP | 単調でない成分は brs・cpu・dcr・front_bonus・jbr・lis・mpa・wda で 12/14 と同じ。重複 wda~front_bonus 0.624（同じ）。取得率 kintaro・keibabook・sbo 1.0、公式コメント 0.078（0.085 から低下、特別戦だけの情報源） | 新候補は作らない（KCP_ABLATE と同じ狙い） | 監視 |
| 2026-12-19 | 全体 | KDP・KSP・KAP | 一強 72R 76.8%（12/14 77.4%）・混戦 34R 76.3%（75.7%）・二強 26R 59.8%（66.4%、今日 3〜5R の二強が 750円だけ）・三強 21R 89.3%（92.1%）。KSP 153R・13開催日で回収 75.5%（最高1本除く 67.2%・3本除く 54.4%）・純損益 −106,130円・最大ドローダウン 140,130円（145R）・連続不的中 最長 8R・的中赤字 24/55R（開催日が少なく目安にもならない）。KAP FLAGGED（直近36R 97.1% 対 それ以前 68.8%、CONCEPT:bwl 0.556→0.458・dcr 0.482→0.571、どちらも判定 10R・5R の少ない成分。cpu は検知から外れた） | 検知だけで本番は変えない。bwl・dcr は母数が少なく原因の候補は作らない | 監視 |

## 2026-12-20 反省会（Blue・Red・Purple、Claude による LEVEL-1〜2、ChatGPT の独立反証 LEVEL-3 待ち）
- 実績: 12R すべて FORMAL（v4.0の自動検査6群での判定）・締切超過 0・情報源3種 12/12・警告 1（CHECK10_MISSED:05）。本番 MKT50 の5開催日目（開催期間 0419、水分 MID 2.3%）。直前見直し 11/12R（すべて REVISION_2、5R は窓を逃し Rev1 が有効）。投資 34,900円・払戻 13,230円・PFS 37.9%（最高1本＝2R を除き 25.7%、3本除き 13.9%）。三連複 8的中（1・2・4・5・7・8・9・12R）うち投資割れ 6、三連単 0/12。◎ 1着 1（12R）・3着内 9、勝ち馬W内 9/12。精算 12R を券面と確定払戻から再計算して一致。Rev1 6,560円→Rev2 12,720円（見直しのあった 11R）。
- 一番の問題の内訳（見直し後）: P1:ROLE_W_MISS 3（1・7・10R）、P1:COMPRESSION_LOSS 2（3・11R、◎1頭軸 NOT_FORMED）、EXACT 2（4・9R、頭を◎1頭に固定）、P2:HIT_BUT_LOSS 2（5・8R、5R は P0:CHECK10_MISSED も）、P1:ROLE_P3_MISS 1（6R）、P1:ROLE_P2_MISS 1（12R）、OK 1（2R）。◎は 9/12 で3着内に来たが1着は1回で、安い三連複だけが残った日。
- 個別レースの行動: 既存候補に紐付け 5R（3・4・6・9・11R）、修正の確認 1R（5R）、NO-CHANGE 6R（1・2・7・8・10・12R）、新候補 0。
- P0: 5R の直前見直しの欠落（原因は地方版の証拠の集計、地方側 a461eb7204 で修正済み）。反省カードがそれを P0 に数えていなかった点を #801 で修正（記録のみ）。ほか（GOV_FAIL・ERROR・ban tick exit・情報源欠落・E3/E4）0。
- 改善の仕組み: 昇格・戻す・引退・不採用なし。MKT50 のもとで全候補 48R（判断は 100R、あと 52R＝約5開催日）。目的別の判定（券面・2・3着）は 24R。資金の安全弁（登録後 24R）：PREV との純収支差 +27,600円だが最高1R を除くと −5,850円で条件に届かない。
- 隣どうしの馬番の前向きの記録（12/18 (p)、K＝6 の入れ替え）: 12/19 からの 24R で 32,130→42,590円（今日は 11R の +4,200円）、隣の組の実数/期待 12/14.7（z −0.93）。2開催日で読めない。
- 算式の版: formula_sha 705d64da8208 のまま。

| 日付 | レース | 区分 | 仮説 | 検証方法 | 状態 |
|---|---|---|---|---|---|
| 2026-12-20 | 3〜7・9・10R（B×MID 累計 15R） | P1（条件） | B×MID は勝ち馬を W に入れている（13/15）のに◎が勝たず（2/15）、三連単 0/15・PFS 27.5%。1着候補を W 全頭に広げる馬単重点が合う | 「B×MID は SINGLE_A・それ以外は本番の券」を保存済みの影の券から計算する（新しい影は要らない）。事前固定：2026-12-21 以降に発走した B×MID の STRICT 20R で、純収支の差が正、かつ最高1本を除いた回収率でも本番を上回れば、B×MID 限定の候補を1本だけ登録。満たさなければ棄却 | 記録中（0/20R） |
| 2026-12-20 | 2・3・7・8R（2歳、12/19 の事前固定） | P1（条件） | 2歳は EXACT_2HEAD の券が合う（12/19） | 12/20 以降の 2歳 30R。今日の 4R は払戻が本番と同じ 6,900円で、投資が 11,200円→12,000円と多い分 −800円 | 記録中（4/30R） |
| 2026-12-20 | 3・11R | P1 | ◎1頭軸の三連複が、1〜3着とも役割内でも NOT_FORMED で全滅する型が MKT50 の 48R で 9R | 既存の AXIS2・EXACT_2HEAD（この9R で各5R・15,000円）・EXACT_UNIV_FILL（5R・17,220円）・SINGLE_B/C（4R・8,650円）。ただし今日の2R はどの候補も 0円。48R の最高1本除きは AXIS2 60.8%・AXIS2_CLOSE 63.0%・EXACT_UNIV_FILL 66.0% 対 本番 60.6% で差は小さい | 影で計測中（既存） |
| 2026-12-20 | 8・11R（クラス A 15R） | P1（条件） | A は◎1着 0/15・PFS 5.7% | 12/14 の仮説のまま（20R で判断）。AXIS2 の A での 65.0% は最高1本除き 8.6%（本番 3.7%） | 監視（15/20R） |
| 2026-12-20 | 全体（単勝 1.5倍以下） | P1 | 圧倒的人気を◎から外すと全損する（12/19） | 今日は直前の時点で 1.5倍以下の馬が無く件数は増えない | 監視（8/15R、MKT50 のもとでは 3R） |
| 2026-12-20 | 全体 | KCP | 165R で合成（place_score 0.652・tpi 0.645・win_score 0.634）は人気（pop 0.69）を下回る差 −0.038（12/19 −0.035）。今日だけでは pop 0.805・bsi 0.749・place_score 0.741。0.55 未満は jbr 0.544・bwl 0.536・lis 0.529・front 0.52・cpu 0.517・wda 0.509・mpa 0.508・dcr 0.5・brs 0.49 | 自動登録の条件は変えない。mpa・brs・wda は比較中（48R、順位差 0・−0.188・−0.083）で同時3本の上限、jbr・front は空き待ち | 監視 |
| 2026-12-20 | 全体 | KIEP | 単調でない成分は brs・cpu・dcr・front_bonus・jbr・lis・mpa。wda は×から○になったが 0.319/0.317/0.300 とほぼ平らで、効くようになったのではない。重複 wda~front_bonus 0.634（12/19 0.624）。取得率 kintaro・keibabook・sbo 1.0、公式コメント 0.073（0.078 から低下、特別戦だけの情報源） | 新候補は作らない（KCP_ABLATE と同じ狙い） | 監視 |
| 2026-12-20 | 全体 | KDP・KSP・KAP | 一強 79R 71.2%（12/19 76.8%）・混戦 35R 79.1%（76.3%）・二強 29R 58.4%（59.8%）・三強 22R 87.2%（89.3%）。KSP 165R・14開催日で回収 72.7%（最高1本除く 65.0%・3本除く 53.2%）・純損益 −127,800円・最大ドローダウン 151,990円（157R）・連続不的中 最長 8R・的中赤字 30/63R（開催日が少なく目安にもならない）。KAP FLAGGED（直近36R 58.7% 対 それ以前 76.7%、CONCEPT:pop 0.666→0.773 が新たに検知、bwl・dcr は判定 10R・5R の少ない成分） | pop の検知の中身：直近36R は上位3番人気が3着内に平均 1.89頭（それ以前 1.47頭）、1番人気の3着内 26/36（69/127）、三連単の配当の中央値 12,900円（21,240円）。人気どおりに決まって配当が安い時期で、的中が増えても投資割れになる。人気の比率を上げる向きでも下げる向きでも原因を確かめる候補は MKT30・NOMKT・PREV が比較中なので足さない。検知だけで本番は変えない | 監視 |

## 2026-12-21 反省会（Blue・Red・Purple、Claude による LEVEL-1〜2、ChatGPT の独立反証 LEVEL-3 待ち）
- 実績: 12R すべて FORMAL（v4.0の自動検査6群での判定）・締切超過 0・情報源3種 12/12・警告 0。本番 MKT50 の6開催日目（開催期間 0419、水分 MID 2.1%）。直前見直し 12/12R（すべて REVISION_2、窓の中）。投資 34,300円・払戻 57,550円・PFS 167.8%（最高1本＝5R を除き 130.1%、2本除き 86.3%、3本除き 47.1%）。三連複 7的中（1・4・5・6・7・10・11R、払戻 18,290円）うち投資割れ 2（4・6R）、三連単 4的中（1・5・7・11R、39,260円）。◎ 1着 5（1・5・7・8・11R）・3着内 9、勝ち馬W内 9/12。精算 12R を券面と確定払戻から再計算して一致（11R の競走中止5番は did_not_finish・返還なしで正しい）。Rev1 36,380円→Rev2 57,550円（5R +12,920・7R +3,340・10R +4,910、逆効果 0R）。
- 一番の問題の内訳（反省会の判定）: OK 4（1・5・7・11R）、P1:ROLE_W_MISS 3（3・9・12R、9R は8番人気・12R は10番人気の勝ち）、P1:ROLE_P2_MISS 2（8・10R、2着は無印の4・8番人気）、EXACT 2（4・6R、機械は P2:HIT_BUT_LOSS。頭を◎1頭に固定）、P1:COMPRESSION_LOSS 1（2R、◎1頭軸 NOT_FORMED）。
- 個別レースの行動: 既存候補に紐付け 4R（2・3・6・7R）、NO-CHANGE 8R（1・4・5・8・9・10・11・12R）、新候補 0、修正 0。
- P0: なし（警告・GOV_FAIL・ERROR・ban tick exit・情報源欠落・E3/E4・CHECK10_MISSED すべて 0）。記録：10〜12R の凍結が発走の 25.7〜27.7分前（ほかは 30.5〜33.9分前）。ランナーの起動間隔（18:35→18:42、19:04→19:13、19:34→19:42）によるもので、予想の窓（T-35）の中・締切超過なし。コードは直さない。
- 改善の仕組み: 昇格・戻す・引退・不採用なし。MKT50 のもとで全候補 60R（判断は 100R、あと 40R＝約4開催日）。目的別の判定（券面・2・3着）は 36R。今日の本番は PREV より純収支 +18,600円。
- 算式の版: formula_sha 705d64da8208 のまま。

| 日付 | レース | 区分 | 仮説 | 検証方法 | 状態 |
|---|---|---|---|---|---|
| 2026-12-21 | 2・3・4・8R（2歳、12/19 の事前固定） | P1（条件） | 2歳は EXACT_2HEAD の券が合う（12/19） | 12/20 以降の 2歳 30R。今日の4R で EXACT_2HEAD 4,110円・投資 12,000円 対 本番 760円・11,400円で差 +2,750円（2・3R が各 +1,420・+1,530円）。累計 8R で差 +1,950円 | 記録中（8/30R） |
| 2026-12-21 | 7・9・10・12R（B×MID、12/20 の事前固定） | P1（条件） | B×MID は SINGLE_A の券が合う（12/20） | 12/21 以降の B×MID 20R。今日の4R で SINGLE_A 5,180円・12,000円 対 本番 8,830円・11,500円で差 −4,150円（10R の三連複 4,910円を SINGLE_A は落とした） | 記録中（4/20R） |
| 2026-12-21 | 8・11R（クラス A 累計 17R） | P1（条件） | A は◎1着 0/15・PFS 5.7%（12/14） | 今日は◎1着 2/2（8R は2着が無印で0円、11R は 16,230円）。累計 17R・PFS 38.2%（最高1本除き約 5%） | 監視（17/20R） |
| 2026-12-21 | 6・10R（MKT50 のもと 6R） | P1 | 勝ち順位1位の馬が本命禁止（MOP・force_down）で○になると、三連単の頭を◎1頭にして取り逃がす | MKT50 のもと 5開催日で勝1位≠◎ は 6R、勝1位の1着 2・◎の1着 1。差：EXACT_UNIV_FILL +16,010円・EXACT_2HEAD −11,530円・SINGLE_A/C +10円。6R では判断できない。新候補は作らず既存の EXACT_UNIV_FILL・EXACT_2HEAD・SINGLE_* の比較に任せる | 監視（6R） |
| 2026-12-21 | 全体（単勝 1.5倍以下） | P1 | 圧倒的人気を◎から外すと全損する（12/19） | 今日の直前の最低は 10R の 1.7倍（◎から外れて1着）で条件に入らず件数は増えない | 監視（8/15R、MKT50 のもとでは 3R） |
| 2026-12-21 | 全体 | KCP | 177R で合成（place_score 0.654・tpi 0.647・win_score 0.636）は人気（pop 0.69）を下回る差 −0.036（12/20 −0.038）。今日だけでは bsi 0.758・pop 0.70・place_score 0.688。0.55 未満は jbr 0.547・bwl 0.536・lis 0.531・front 0.524・cpu 0.52・mpa 0.506・wda 0.506・brs 0.491・dcr 0.472 | 自動登録の条件は変えない。mpa・brs・wda は比較中（60R、順位差 +0.05・−0.117・−0.033）で同時3本の上限 | 監視 |
| 2026-12-21 | 全体 | KIEP | 単調でない成分は brs・cpu・dcr・front_bonus・jbr・lis・mpa・wda（wda は 12/20 に○になったが 0.317/0.318/0.302 で再び×、平らなまま）。重複 wda~front_bonus 0.626（0.634）。取得率 kintaro・keibabook・sbo 1.0、公式コメント 0.068（0.073、特別戦だけの情報源） | 新候補は作らない（KCP_ABLATE と同じ狙い） | 監視 |
| 2026-12-21 | 全体 | KDP・KSP・KAP | 一強 87R 86.9%（12/20 71.2%）・混戦 37R 77.1%（79.1%）・二強 31R 54.7%（58.4%）・三強 22R 87.2%。KSP 177R・15開催日で回収 79.2%（最高1本除く 72.0%・3本除く 61.0%）・純損益 −104,550円・最大ドローダウン 151,990円（169R）・連続不的中 最長 8R・的中赤字 32/70R（開催日が少なく目安にもならない）。KAP FLAGGED（直近36R 86.6% 対 それ以前 77.3%、CONCEPT:pop 0.672→0.761・isv 0.582→0.672、bwl・dcr は判定 10R・6R の少ない成分） | 人気どおりに決まる時期が続く（pop・isv の識別力が上がった）。検知だけで本番は変えない。二強の弱さは AXIS2_CLOSE・SINGLE_C が比較中 | 監視 |

## 2026-12-28 反省会（Blue・Red・Purple、Claude による LEVEL-1〜2、ChatGPT の独立反証 LEVEL-3 待ち）
- 実績: 12R すべて FORMAL（v4.0の自動検査6群での判定）・締切超過 0・情報源3種 12/12・警告 0。本番 MKT50 の7開催日目（開催期間 0419 の続き、水分 WET 3.1%）。直前見直し 12/12R（REVISION_2 11・変更なし 1〔11R〕、すべて窓の中）。投資 34,600円・払戻 18,480円・PFS 53.4%（最高1本＝7R を除き 33.9%、2本除き 23.4%）。三連複 6的中（1・2・7・8・9・11R、8,450円／投資 20,100円＝42.0%）うち投資割れ 3（1・8・11R）、三連単 2的中（2・7R、10,030円／14,500円＝69.2%）。◎ 1着 3（2・7・9R）・3着内 5、勝ち馬W内 10/12。精算 12R を券面と確定払戻から再計算して一致（取消・競走中止・同着なし）。Rev1 14,850円→Rev2 18,170円（直前見直しの効果は +3,320円）。
- 一番の問題の内訳: OK 3（2・7・9R）、P1:ROLE_P2_MISS 3（3・4・8R）、P1:ROLE_W_MISS 2（1・12R）、P1:COMPRESSION_LOSS 2（5・6R、どちらも◎1頭軸の組み立てで作られず NOT_FORMED）、P1:ROLE_P3_MISS 2（10・11R）。機械の判定を全レースで確かめ、上書きなし。
- 個別レースの行動: 既存候補に紐付け 9R（2・4・5・7・8・9・10・11・12R）、NO-CHANGE 3R（1・3・6R）、新候補 0、修正 0。
- P0: 予想の凍結の遅れ（7・8・9・11・12R が T-21〜24）。原因は run.due_in の切り捨て→修正（12/28 反省会PR）。5R の修正版の data ブランチへの公開が締切の約5秒後（本人への配信は締切内）。これは別の作業（#895・#897、Drive HQ3_BAN_CP048・050）で証拠として数える仕組みが入ったが、今夜のランナーの反省（20:12）は旧コードで review に check10_publish_lag が無い。警告・GOV_FAIL・ERROR・ban tick exit・情報源欠落・E3/E4・CHECK10_MISSED は 0。
- 改善の仕組み: 昇格・戻す・引退・不採用なし。MKT50 のもとで従来の候補は 72R（判断は 100R、あと 28R＝12/29〜1/3 の開催でおよそ届く）、目的別の判定（券面・2・3着）は 48R。12/25〜26 に登録した COMP_W_RIDGE・BENTER_CL・BENTER_CL_RIDGE・HONMEI_NO_BAN は 12R 目。今日の影の上位は BENTER_CL_RIDGE +11,530円・COMP_W_RIDGE +10,310円（どちらも 8R の1本が大半）、PICKS・POS_NOBACK・KCP_ABLATE_wda +6,720円（5R）、下位は NOMKT −15,960円・PREV／MKT30 −9,240円。
- 算式の版: formula_sha 705d64da8208→4909fc6f4b94（昇格ではなく、HONMEI_NO_BAN の切替の定数〔本番 False〕が算式の一覧に加わったため。本番の券は BASE と 12/12R で同じ）。

| 日付 | レース | 区分 | 仮説 | 検証方法 | 状態 |
|---|---|---|---|---|---|
| 2026-12-28 | 2・3・6・8R（2歳、12/19 の事前固定） | P1（条件） | 2歳は EXACT_2HEAD の券が合う（12/19） | 12/20 以降の 2歳 30R。今日の4R で EXACT_2HEAD 3,200円・投資 12,000円 対 本番 6,480円・11,700円で差 −3,280円（2R の本番の三連単 3,280円を落とした）。累計 12R で差 −1,330円。MKT50 のもとの2歳は 28R・PFS 29.6%（◎1着 4） | 記録中（12/30R） |
| 2026-12-28 | —（B×MID、12/20 の事前固定） | P1（条件） | B×MID は SINGLE_A の券が合う（12/20） | 今日は WET で該当なし | 記録中（4/20R） |
| 2026-12-28 | 8R（クラス A 累計 18R） | P1（条件） | A は◎1着が少ない（12/14） | 今日は◎5が着外、三連複 2,480円だけ（投資割れ）。累計 18R・PFS 40.8%・◎1着 2（MKT50 のもと 10R・70.1%） | 監視（18/20R） |
| 2026-12-28 | 1・3・4R（クラス C、12/12 の決定） | P1（条件） | C の弱さは MKT50 で直るか | MKT50 のもとのクラス C は今日を含め 25R・PFS 117.5%・◎1着 7。今日の3R は 30%・0%・0% | 本番で確認（25/30R） |
| 2026-12-28 | 5・6R | P1 | ◎1頭軸に依存した券は、◎が着外だと役割内の組でも作られない（今日 1頭軸 9R のうち4R が全損、5・6R は NOT_FORMED） | 既存の AXIS2・AXIS2_CLOSE（券面の目的別 48R）が同じ狙い。今日はどちらも −3,280円（○も着外のレースが多い） | 監視（新候補なし） |
| 2026-12-28 | 11・12R | P1 | 上位差1未満の二強で POF により勝ち順位1位が◎から外れると、着順の入れ替わりで三連単を落とす | 二強は累計 34R・54.3%（MKT50 のもと 16R・62.2%）。既存の AXIS2_CLOSE・SINGLE_C・HONMEI_NO_BAN が比較中（今日の 11R は HONMEI_NO_BAN の券が本番と同じ） | 監視 |
| 2026-12-28 | 全体 | KCP | 189R で合成（place_score 0.656・tpi 0.648・win_score 0.636）は人気（pop 0.693）を下回る差 −0.037（12/21 −0.036）。今日だけでは bsi 0.834・pop 0.729・place_score 0.68 で、合成は人気を下回る。0.55 未満は bwl 0.548（11R）・jbr 0.546・lis 0.535・cpu 0.527・front 0.526・wda 0.506・mpa 0.503・brs 0.487・dcr 0.472（6R） | 自動登録の条件は変えない。mpa・brs・wda は比較中（72R、順位差 +0.042・−0.111・−0.083）で同時3本の上限 | 監視 |
| 2026-12-28 | 全体 | KIEP | 単調でない成分は brs・dcr・jbr・lis・mpa・wda（front_bonus・cpu は○に戻った）。重複 wda~front_bonus 0.623（12/21 0.626）。取得率 kintaro・keibabook・sbo 1.0、公式コメント 0.063（0.068、特別戦だけの情報源）。COMP_W_RIDGE（wda −0.2・brs 0）がこの非単調・重複への候補として比較中 | 新候補は作らない（KCP_ABLATE・COMP_W_RIDGE と同じ狙い） | 監視 |
| 2026-12-28 | 全体 | KDP・KSP・KAP | 一強 92R 84.5%（12/21 86.9%）・混戦 40R 71.3%（77.1%）・二強 34R 54.3%（54.7%）・三強 23R 95.3%（87.2%）。KSP 189R・16開催日で回収 77.6%（最高1本除く 70.8%・3本除く 60.5%）・純損益 −120,670円・最大ドローダウン 151,990円（181R）・連続不的中 最長 8R・的中赤字 35/76R（開催日が少なく目安にもならない）。KAP FLAGGED（直近36R 86.0% 対 それ以前 75.5%、CONCEPT:bsi 0.666→0.78・isv 0.588→0.67、bwl・dcr は判定 11R・6R の少ない成分） | 人気どおりではなく基礎能力（bsi・isv）どおりに決まる時期。検知だけで本番は変えない | 監視 |

## 2026-12-29 反省会（Blue・Red・Purple、Claude による LEVEL-1〜2、ChatGPT の独立反証 LEVEL-3 待ち）
- 実績: 12R のうち精算 11R・締切超過 1R（8R）。FORMAL 7R（1〜7R、v4.0の自動検査6群での判定）・参考扱い（REFERENCE-RENDERED）4R（9〜12R）。本番 MKT50 の8開催日目（水分 WET 2.9%）。投資 31,000円・払戻 16,550円・PFS 53.4%（最高1本＝3R を除き 35.4%、2本除き 13.5%）。三連複 4的中（2・3・9・10R、11,660円／16,700円＝69.8%）うち投資割れ 1（10R）、三連単 1的中（9R、4,890円／14,300円＝34.2%）。◎ 1着 2（9・10R）・3着内 7、勝ち馬W内 6/11。精算 11R を券面と確定払戻から再計算して一致（11R の出走取消7番は凍結前に除外、1・3・4R の競走中止は返還なし）。直前見直し Rev1 19,690円→Rev2 16,550円（9R +6,540円・12R −9,680円で −3,140円）。同じ点数の無作為選択の期待 PFS 80.4% を下回る。
- 一番の問題の内訳: P0:FEED_MISSING 4（9〜12R）、P1:ROLE_W_MISS 5（1・2・6・7・11R の機械判定のうち 11R は FEED_MISSING を優先）→ 4（1・2・6・7R）、P1:ROLE_P2_MISS 2（4・5R）、OK 1（3R）、P0:MISSED_DEADLINE 1（8R）。機械の判定を全レースで確かめ、上書きなし（8R は予想が無いので手で付けた）。
- 個別レースの行動: 既存候補に紐付け 3R（3・4・5R）、修正（P0 の PR）4R（9〜12R、うち 10〜12R は候補にも紐付け）、NO-CHANGE 5R（1・2・6・7・8R）、新候補 0。
- P0: ①Mac のランナーが 16:57〜18:03 止まった（地方版・ばんえいとも記録なし。14:25 開始のジョブが 17:01 に失敗、17:54 の再試行も Mac で2分で失敗）。7R の直前見直しを逃し（CHECK10_MISSED、Rev1 が有効）、8R は締切超過。コードでは直さない。②18:01 の再開は GitHub のランナー（ubuntu-latest、Mac 以外）で動き、Mac にだけある収集ファイル（キンタロー・競馬ブック・公式コメント）と NAR の過去成績（全頭の出走数 0）が無いまま 9〜12R を予想・配信した（キンタローの PDF の直接取得の予備も取れず、水分ボンバーと人気だけの評価）。発走前 Red は E1/E5/E6 を出したが、配信 Issue への警告の種類が無く、Owner に知らせられなかった→ #915 で FEED_MISSING の記録と警告を追加（本番の判定・FORMAL の定義は不変）。ワークフロー（ランナーの選び方）は触らない。
- 改善の仕組み: 昇格・戻す・引退・不採用なし。MKT50 のもとで従来の候補は 83R（判断は 100R、あと 17R）、目的別の判定は 59R。COMP_W_RIDGE・BENTER_CL・BENTER_CL_RIDGE・HONMEI_NO_BAN は 23R。今日の影の上位は COMP_W_RIDGE +36,280円（3R の三連単 26,490円が大半）・AUTO_SBO_SHARE_0.15 +33,930円・SBO0 +24,250円（11R の1本）、下位は POS_NOBACK・NOPOS・CUTS_ALT −6,580円・SINGLE_B/C −3,510円。9〜12R の影はキンタロー・NAR 無しの同じ入力で比べている（キンタロー由来の候補はこの 4R では差が出にくい）。
- 算式の版: formula_sha 4909fc6f4b94 のまま（変化なし）。

| 日付 | レース | 区分 | 仮説 | 検証方法 | 状態 |
|---|---|---|---|---|---|
| 2026-12-29 | 2・3・5・11R（2歳、12/19 の事前固定） | P1（条件） | 2歳は EXACT_2HEAD の券が合う（12/19） | 12/20 以降の 2歳 30R。今日の4R で EXACT_2HEAD 16,400円 対 本番 9,700円で差 +6,700円（5R の三連単）。累計 16R で差 +5,370円。今日の2歳の本番 PFS 85.8%（4R） | 記録中（16/30R） |
| 2026-12-29 | —（B×MID、12/20 の事前固定） | P1（条件） | B×MID は SINGLE_A の券が合う（12/20） | 今日は WET で該当なし | 記録中（4/20R） |
| 2026-12-29 | —（クラス A） | P1（条件） | A は◎1着が少ない（12/14） | 今日は A のレースなし | 監視（18/20R） |
| 2026-12-29 | 1・3・4・6R（クラス C、12/12 の決定） | P1（条件） | C の弱さは MKT50 で直るか | 今日の 4R は 6,580円／11,200円＝58.8%（1R は◎の競走中止）。MKT50 のもとのクラス C は 29R | 本番で確認（29/30R） |
| 2026-12-29 | 4・5・12R | P1 | 2着に穴印の人気薄が来ると、◎1頭軸の三連複では◎と穴の組しか無く P2 外で落ちる | 既存の AXIS2（◎○2頭軸＋◎抜き○ライン、目的別 59R）が今日 3R とも取れていた（+18,810円）。72R まではほぼ同じ回収で、1日で判断しない | 監視（新候補なし） |
| 2026-12-29 | 2・7R | P1 | 点数（tpi・win_score）では上位の人気薄が、人気の混合（MKT50）で勝ちの順位を落として W 外 | NOMKT・PREV（人気を使わない）は 83R で勝ち順位の平均差 +0.53（本番より悪い）。今日の 2・7R はどちらも 0円で取れていない | 監視（新候補なし） |
| 2026-12-29 | 9〜12R | P0（情報） | 情報源が欠けたまま予想すると、どれだけ悪くなるか | 今日の 4R は PFS 59.1%（6,850円／11,600円）、◎1着 2。4R では判断できない。欠落は #915 で記録・警告し、次からは発走前に Owner が気付ける | 記録のみ |
| 2026-12-29 | 全体 | KCP | 200R で合成（place_score 0.656・tpi 0.648・win_score 0.637）は人気（pop 0.693）を下回る差 −0.037（12/28 −0.037）。今日だけでは pop 0.701・place_score 0.654。0.55 未満は bwl 0.548（11R）・jbr 0.543・lis 0.534・cpu 0.523・front 0.521・wda 0.505・mpa 0.501・brs 0.492・dcr 0.472（6R） | 自動登録の条件は変えない。mpa・brs・wda は比較中（83R、順位差 +0.024・−0.12・−0.024）で同時3本の上限 | 監視 |
| 2026-12-29 | 全体 | KIEP | 単調でない成分は brs・dcr・jbr・lis・mpa・wda（12/28 と同じ）。重複 wda~front_bonus 0.616（0.623）。取得率 kintaro・keibabook 1.0→0.98（9〜12R の欠落）、sbo 1.0、公式コメント 0.095 | 新候補は作らない（KCP_ABLATE・COMP_W_RIDGE と同じ狙い）。取得率の低下は情報の欠陥で、指数の欠陥ではない | 監視 |
| 2026-12-29 | 全体 | KDP・KSP・KAP | 一強 98R 84.1%（12/28 84.5%）・三強 24R 91.4%（95.3%）・混戦 44R 67.5%（71.3%）・二強 34R 54.3%（54.3%）。KSP 200R・17開催日で回収 76.2%（最高1本除く 69.8%・3本除く 60.1%）・純損益 −135,120円・最大ドローダウン 158,880円（192R）・連続不的中 最長 8R・的中赤字 36/80R（開催日が少なく目安にもならない）。KAP FLAGGED（それ以前 164R 72.5% 対 直近 36R 93.3%、CONCEPT:bsi 0.672→0.787、bwl・dcr は判定 11R・6R の少ない成分） | 検知だけで本番は変えない。今日の 9〜12R は bsi が水分ボンバーだけで作られており、直近の bsi の数字に混ざる | 監視 |

## 2026-12-30 反省会（Blue・Red・Purple、Claude による LEVEL-1〜2、ChatGPT の独立反証 LEVEL-3 待ち）
- 実績: 12R すべて精算・締切超過 0R。FORMAL 0R・参考扱い（REFERENCE-RENDERED）12R（v4.0の自動検査6群での判定：全レースでキンタロー・競馬ブックが無く不成立）。本番 MKT50 の9開催日目（水分 WET）。投資 34,900円・払戻 7,940円・PFS 22.8%（最高払戻の12R を投資ごと除くと 17.5%）。三連複 5R 的中（5・6・9・10・12R、すべて投資割れ）・三連単 0R。◎1着 2（7・12R）・3着内 7。勝ち馬∈W 6・2着∈P2 9・3着∈P3 10。
- 一番の問題の内訳: 機械は 12R とも P0:FEED_MISSING:kintaro（情報欠落を優先）。レースとしての問題は P1:ROLE_W_MISS 6（1・2・5・6・8・11R）、P1:ROLE_P2_MISS 2（4・7R）、P1:ROLE_P3_MISS 1（3R）、三連単の頭（EXACT）2（9・10R）、三連単の2着（断線なし）1（12R）。
- 個別レースの行動: 既存候補に紐付け 6R（1・3・7・9・10・12R）、NO-CHANGE 6R（2・4・5・6・8・11R）、新候補 0、修正 0（P0 はランナーで、コードの欠陥なし）。
- P0: ①終日 GitHub のランナーで動き、収集の日付フォルダと NAR 台帳が無かった（Mac のランナーの停止が 12/29 夜から続いた）。#915 の警告 FEED_MISSING は 13:25 に1回出た。コードでは直さず報告（Mac のランナーと、キンタロー・競馬ブックの収集の定期タスクが動いていない）。②GitHub のランナーの実行が 18:10〜18:32 に空き、9R の直前見直しを逃した（Rev1 が有効、発走前の組合せオッズも未取得）・10R の凍結が T-26.2。コードの欠陥ではない。
- Purple の実行: HONMEI_NO_BAN を REJECT-WITH-REASON（35R 中 33R 本番と同じ券・払戻差 0円・勝ち順位は構造上不変）。クラス C の確認（MKT50 のもと 34R・96.0%）を確認済みで閉じた。
- 改善の仕組み: 昇格・戻す・引退なし。MKT50 のもとで従来の候補は 95R（判断は 100R、あと 5R＝次の開催日の前半）、目的別の判定は 71R、COMP_W_RIDGE・BENTER_CL・BENTER_CL_RIDGE は 35R。今日の影の上位は MKT_PLACE50 +12,660円（3R の1本）・EXACT_UNIV_FILL +10,650円・BENTER_CL +6,830円（7R）・SINGLE_A +5,660円。
- 算式の版: formula_sha 4909fc6f4b94 のまま（変化なし）。

| 日付 | レース | 区分 | 仮説 | 検証方法 | 状態 |
|---|---|---|---|---|---|
| 2026-12-30 | 2・3・4・5R（2歳、12/19 の事前固定） | P1（条件） | 2歳は EXACT_2HEAD の券が合う（12/19） | 12/20 以降の 2歳 30R。今日の 4R は EXACT_2HEAD と本番が同じ払戻（5R の 1,640円）。累計 20R で EXACT_2HEAD 32,250円 対 本番 25,480円・差 +6,770円 | 記録中（20/30R） |
| 2026-12-30 | —（B×MID、12/20 の事前固定） | P1（条件） | B×MID は SINGLE_A の券が合う（12/20） | 今日は WET で該当なし | 記録中（4/20R） |
| 2026-12-30 | —（クラス A） | P1（条件） | A は◎1着が少ない（12/14） | 今日は A のレースなし | 監視（18/20R） |
| 2026-12-30 | 1・4・5・6・7R（クラス C、12/12 の決定） | P1（条件） | C の弱さは MKT50 で直るか | MKT50 のもとのクラス C 34R・PFS 96.0%（全体 107R・71.4%）。今日の C 5R は 2,840円／14,600円＝19.5%（参考扱いの日） | 確認済み（30R 到達、監視を閉じる） |
| 2026-12-30 | 1・7R | P1 | 人気薄の勝ち馬・2着が人気の混合（MKT50）で役割外に落ちる | 人気を弱める NOMKT・PREV・AUTO_MARKET_W_0.15 が今日 1・7R で +10,650円、ただし 5・6・12R で −5,210円。95R では NOMKT・PREV の勝ち順位の平均差 +0.54（本番より悪い） | 監視（新候補なし） |
| 2026-12-30 | 9・10・12R | P1 | 上位差の小さい（0.15〜0.9）混戦で、三連単の頭を◎1頭に絞ると取れない | 既存の SINGLE_A/B/C（W 全頭を1着候補）が今日 +3,850・+1,510・+300円。95R の回収率（最高1本除く）は本番を下回る（62.1／55.0／53.8％ 対 67.6％） | 監視（新候補なし） |
| 2026-12-30 | 全12R | P0（情報） | 情報源が全て欠けた日の成績 | 今日 12R・PFS 22.8%（12/29 の欠落 4R は 59.1%）、欠落 16R 合計で PFS 31.8%（14,790円／46,500円）。正式の日との比較は #919 の分けた集計で見る | 記録のみ |
| 2026-12-30 | 全体 | KCP | 212R で合成（place_score 0.651・tpi 0.646・win_score 0.636）は人気（pop 0.693）を下回る差 −0.042（12/29 −0.037）。今日だけでは pop 0.693 対 tpi 0.609・place_score 0.575（情報欠落の日で差が広い）。0.55 未満は bwl 0.548（11R）・jbr 0.543・cpu 0.527・lis 0.526・front 0.521・wda 0.502・mpa 0.501・brs 0.492・dcr 0.476（8R） | 自動登録の条件は変えない。mpa・brs・wda は比較中（95R、順位差 +0.021・−0.105・−0.063）で同時3本の上限 | 監視 |
| 2026-12-30 | 全体 | KIEP | 単調でない成分は brs・dcr・jbr・lis・mpa・wda（12/29 と同じ）。重複 wda~front_bonus 0.616（同じ）。取得率 kintaro・keibabook 0.98→0.925（今日 12R の欠落）、sbo 1.0、公式コメント 0.09 | 新候補は作らない（KCP_ABLATE・COMP_W_RIDGE と同じ狙い）。取得率の低下はランナーの停止で、指数の欠陥ではない | 監視 |
| 2026-12-30 | 全体 | KDP・KSP・KAP | 一強 102R 81.3%（12/29 84.1%）・三強 24R 91.4%（同じ）・混戦 51R 62.6%（67.5%）・二強 35R 52.7%（54.3%）。KSP 212R・18開催日で回収 73.1%（最高1本除く 67.1%・3本除く 58.0%）・純損益 −162,080円・最大ドローダウン 185,840円（204R）・連続不的中 最長 8R・的中赤字 41/85R（開催日が少なく目安にもならない）。KAP FLAGGED（直近36R 41.6% 対 それ以前 176R 79.7%、SOURCE:kintaro・keibabook 1.0→0.556、CONCEPT:bsi 0.681→0.783） | 環境の変化の主因は情報源の欠落（直近 36R のうち 16R）で、検知は正しい。本番は変えない | 監視 |

## 2027-01-02 反省会（Blue・Red・Purple、Claude による LEVEL-1〜2、ChatGPT の独立反証 LEVEL-3 待ち）
- 実績: 12R すべて精算・締切超過 0R。全12R でキンタロー・競馬ブック・水分ボンバー・公式コメントがそろい FORMAL 12R（v4.0の自動検査6群での判定）。本番 MKT50 の10開催日目（WET 9R・MID 3R）。投資 33,900円・払戻 14,840円・PFS 43.8%（最高払戻の10R を投資ごと除くと 31.6%）。三連複 5R 的中（1・4・5・8・10R、投資割れ 4・5・8R）・三連単 1R（10R）。◎1着 2（1・10R）・3着内 6。勝ち馬∈W 7・2着∈P2 8・3着∈P3 11。
- 一番の問題の内訳: P1:ROLE_W_MISS 5（5・6・8・11・12R）、P1:COMPRESSION_LOSS 3（2・3・7R、全て◎の着外で◎1頭軸の組が作られない）、P1:ROLE_P2_MISS 2（1・4R）、P1:ROLE_P3_MISS 1（9R）、P2:LOW_PAYOUT_STRUCTURE 1（10R）。
- 個別レースの行動: 既存候補に紐付け 7R（2・3・4・6・7・9・10R）、NO-CHANGE 5R（1・5・8・11・12R）、新候補 0、修正 0（P0 なし）。
- P0: なし。alerts なし、GOV_FAIL なし、run.py の異常終了なし、FEED_MISSING なし（feeds_present 12/12）、直前見直し 11R が窓の中（1R は変更なしで Rev1 維持）、初版の凍結 T-32.3〜34.9・Rev2 T-8.9〜10.0。精算を有効な版の券面と確定払戻から再計算し全12R 一致。競走中止 5頭（4R 7・5R 10・6R 5・7R 3・11R 5）は did_not_finish で返還なし（正しい）。
- Purple の実行: 不採用・規則の変更なし（100R 以上で倍率1前後の有効な発走前規則なし、30R 以上本番と同じ券の候補なし）。2歳の事前固定（EXACT_2HEAD）は年が替わり同じ世代が「3歳」になったため、定義は変えず 2歳 20/30R のまま、3歳（旧2歳）を参考として別に記録する。
- 改善の仕組み: 昇格・戻す・引退なし。MKT50 のもとで従来の候補が 107R に達した（昇格条件の 100R を越えたが、勝ち順位が有意に良い候補なし：最良の KCP_ABLATE_bta_FULL・KCP_ABLATE_wda でも順位差 −0.121・−0.112、上側 0.14・0.159）。目的別の判定は 83R、COMP_W_RIDGE・BENTER_CL・BENTER_CL_RIDGE は 47R（100R まで 53R＝約4〜5開催日）。今日の影の上位は COMP_W_RIDGE +21,410円（106.9%）・KCP_ABLATE_wda +15,880円・BENTER_CL_RIDGE +15,580円（いずれも 4R の三連単 12,220円が過半）。
- 算式の版: formula_sha 4909fc6f4b94 のまま（変化なし）。

| 日付 | レース | 区分 | 仮説 | 検証方法 | 状態 |
|---|---|---|---|---|---|
| 2027-01-02 | 4・7R | P1 | wda の大きな加点（+10）で◎が1番人気を上回り、◎が外れる（wda は 221R で 3着内 AUC 0.498・単調でない） | 既存の KCP_ABLATE_wda（107R、順位差 −0.112・上側 0.159、最高1本除き 66.7% 対 64.9%）と COMP_W_RIDGE（wda −0.2、47R、順位差 −0.447）で比べる | 監視（新候補なし） |
| 2027-01-02 | 2・3・7R | P1 | ◎1頭軸で、1〜3着が役割内なのに◎の着外で全滅する（#928 で 107R に 15R、全て◎4着以下） | AXIS2 72.2%・AXIS2_CLOSE 72.5%・EXACT_UNIV_FILL 77.7% 対 本番 74.6%（#928）。今日は AXIS2 +2,530円・AXIS2_CLOSE +530円・EXACT_UNIV_FILL −1,780円 | 監視（券面の配り方の代償、新候補なし） |
| 2027-01-02 | 10・11・12R（B×MID、12/20 の事前固定） | P1（条件） | B×MID は SINGLE_A の券が合う | 2026-12-21 以降の STRICT 7R で本番 13,840円／19,900円 対 SINGLE_A 10,960円／21,000円（純収支の差 −3,980円）。今日は 10R +770円・11・12R 0円 | 記録中（7/20R） |
| 2027-01-02 | 2・3・4・6R（3歳＝旧2歳） | P1（条件） | 2歳は EXACT_2HEAD の券が合う（12/19） | 事前固定の定義（2歳）は変えず 20/30R のまま（2歳の累計 20R は EXACT_2HEAD 32,250円 対 本番 25,480円）。1月からの3歳（同じ世代）は参考で別記：5R で EXACT_2HEAD 5,910円／15,000円 対 本番 2,790円／14,300円 | 記録中（20/30R、3歳は参考 5R） |
| 2027-01-02 | —（クラス A） | P1（条件） | A は◎1着が少ない（12/14） | 今日は A のレースなし | 監視（18/20R） |
| 2027-01-02 | 全体 | KCP | 224R で合成（place_score 0.65・tpi 0.646・win_score 0.636）は人気（pop 0.696）を下回る差 −0.046（12/30 −0.042）。bsi 0.697（173R）は初めて pop と並んだ。今日だけでは bsi 0.753・pop 0.746・tpi 0.645・win_score 0.643。0.55 未満は bwl 0.548（11R）・jbr 0.543・cpu 0.53・lis 0.523・front 0.519・mpa 0.499・wda 0.498・brs 0.493・dcr 0.476（8R） | 自動登録の条件は変えない。mpa・brs・wda は比較中（107R、順位差 +0.009・−0.093・−0.112）で同時3本の上限 | 監視 |
| 2027-01-02 | 全体 | KIEP | 単調でない成分は brs・dcr・jbr・lis・mpa・wda（12/30 と同じ）。重複 wda~front_bonus 0.62（0.616）。取得率 kintaro・keibabook 0.925→0.929、sbo 1.0、公式コメント 0.09→0.138（今日は 12/12R で取得） | 新候補は作らない（KCP_ABLATE・COMP_W_RIDGE と同じ狙い） | 監視 |
| 2027-01-02 | 全体 | KDP・KSP・KAP | 一強 110R 79.3%（12/30 81.3%）・三強 24R 91.4%（同じ）・混戦 54R 60.9%（62.6%）・二強 36R 51.3%（52.7%）。KSP 224R・19開催日で回収 71.6%（最高1本除く 65.9%・3本除く 57.2%）・純損益 −181,140円・最大ドローダウン 204,900円（216R）・連続不的中 最長 8R・的中赤字 44/90R（開催日が少なく目安にもならない）。KAP FLAGGED（直近36R 38.3% 対 それ以前 188R 78.0%、SOURCE:kintaro・keibabook 1.0→0.556、official 0.064→0.528） | 直近36R に情報源が欠けた 16R（12/29・30）が入ったままの検知で、今日は全部そろった。official の上昇は年末年始の特別戦で公式コメントが出たため。本番は変えない | 監視 |

## 個別レース反省台帳

全レースを1つずつ（Owner 2026-11-29 18:54）。行動＝既存候補に紐付け／新候補（ID）／修正（PR）／NO-CHANGE（理由）。詳しくはデータの output_ban/<日付>/review/R*.analysis.md。

| 日付 | R | 条件 | 一番の問題 | 行動 |
|---|---|---|---|---|
| 2026-11-29 | 1 | C・WET・10頭・EARLY・一強 | P1:ROLE_P2_MISS | 紐付け MKT50（このレースで三連単 8-4-6 的中、+5,680円） |
| 2026-11-29 | 2 | D・2歳・WET・10頭・EARLY・混戦 | P1:ROLE_W_MISS | 紐付け MKT50・MKT30（勝ち馬の勝ち順位 5→4）、TRACKFIT（5→2） |
| 2026-11-29 | 3 | C・2歳・WET・10頭・EARLY・混戦 | P1:ROLE_P3_MISS | 紐付け SINGLE_A（馬単 2-10、+1,430円） |
| 2026-11-29 | 4 | B・2歳・WET・10頭・EARLY・混戦 | P1:ROLE_W_MISS | NO-CHANGE（穴印の1着・勝ち順位9位、どの候補も8位以下。穴印1着は累計5例で判断できない） |
| 2026-11-29 | 5 | C・WET・9頭・MID・一強 | OK | 紐付け SINGLE_B・SINGLE_C（馬単 9-6、+900円） |
| 2026-11-29 | 6 | B・WET・9頭・MID・混戦 | P1:ROLE_W_MISS | 紐付け TRACKFIT（勝ち馬 6→4位）・MKT30/MKT50（6→5位） |
| 2026-11-29 | 7 | 産地限定・2歳・WET・10頭・MID・一強 | P1:ROLE_W_MISS | 紐付け MKT50（勝ち馬 7→4位、W内に入る） |
| 2026-11-29 | 8 | B・WET・8頭・MID・二強 | P1:ROLE_W_MISS | 紐付け NOPOS・MKT50・EXACT_2HEAD（三連複 4-3-8 的中、+2,580円） |
| 2026-11-29 | 9 | B・WET・10頭・MID・一強 | OK | 紐付け SINGLE_A（馬単 3-5、+11,760円）・新候補 EXACT_UNIV_FILL（三連単が圧縮で外れた） |
| 2026-11-29 | 10 | B・WET・9頭・LATE・三強 | P1:ROLE_P2_MISS | 紐付け MKT50・SINGLE_C（三強型の比較）。このレースで本番より払戻が多い候補は無し |
| 2026-11-29 | 11 | GRADED・3歳・WET・10頭・LATE・一強 | OK | 紐付け BSI_EQ・PICKS・AUTO_SBO_SHARE_0.45・AUTO_PICKS_W_0.75（三連単 5-6-10、+96,880円）・新候補 EXACT_UNIV_FILL。条件の読み取りを修正（本PR） |
| 2026-11-29 | 12 | B・WET・10頭・LATE・二強 | P1:ROLE_W_MISS | NO-CHANGE（穴印の1着・8番人気・勝ち順位8位、どの候補も6位以下。標本不足） |
| 2026-11-30 | 1 | C・WET・8-9頭・EARLY・二強 | OK | NO-CHANGE（三連複・三連単とも的中、本番より払戻が多い候補なし） |
| 2026-11-30 | 2 | D・2歳・WET・8-9頭・EARLY・一強 | P1:ROLE_P3_MISS | 紐付け SBO60・AUTO_SBO_SHARE_0.45（3着が XDI 馬、穴印の線で的中） |
| 2026-11-30 | 3 | D・2歳・WET・10頭・EARLY・一強 | P1:ROLE_P2_MISS | 紐付け MKT50（2歳の2着の取りこぼし、2歳 20R で連順位5位内を改善） |
| 2026-11-30 | 4 | C・2歳・WET・10頭・EARLY・混戦 | P1:ROLE_P2_MISS | NO-CHANGE（2着は勝ち順位10位・7番人気、どの候補でも役割外。後知恵を避ける） |
| 2026-11-30 | 5 | C・WET・10頭・MID・一強 | P1:ROLE_W_MISS | 紐付け MKT50（勝ち馬 6→5位、W には届かず） |
| 2026-11-30 | 6 | B・2歳・WET・8-9頭・MID・混戦 | P1:COMPRESSION_LOSS | 紐付け MKT50（勝ち馬 6→4位）・SBO60・EXACT_2HEAD（三連複 2-3-8、+920円） |
| 2026-11-30 | 7 | C・WET・8-9頭・MID・一強 | P1:ROLE_P2_MISS | 紐付け EXACT_2HEAD（三連複 1-2-4、+10,960円） |
| 2026-11-30 | 8 | B・WET・10頭・MID・混戦 | P2:HIT_BUT_LOSS | 紐付け SINGLE_A（馬単 4-1、+1,960円） |
| 2026-11-30 | 9 | B・WET・8-9頭・MID・一強 | P1:ROLE_P3_MISS | NO-CHANGE（B×WET の P3外は 21R 中 3R、このレースだけの事情。本番より払戻が多い候補なし） |
| 2026-11-30 | 10 | B・WET・8-9頭・LATE・一強 | OK | 紐付け NOPOS・POS_NOBACK（三連単 4-6-8、+29,780円）・SINGLE_A/B/C（+32,400円） |
| 2026-11-30 | 11 | A・WET・10頭・LATE・混戦 | P2:HIT_BUT_LOSS | 紐付け SINGLE_A/B/C（馬単 4-9、+780円）・MKT50（勝ち馬 3→2位）。A は 5R で判断できない |
| 2026-11-30 | 12 | B・WET・8-9頭・LATE・一強 | P1:ROLE_W_MISS | 紐付け MKT50・NOPOS（勝ち馬 7→3位） |
| 2026-12-04 | 1 | C・WET・10頭・EARLY・三強 | P1:ROLE_W_MISS | 紐付け MKT50_CLOSE・MKT50（勝ち馬 5→1位、三連複 2-7-10、+1,840円） |
| 2026-12-04 | 2 | D・2歳・WET・8-9頭・EARLY・二強 | P2:HIT_BUT_LOSS | 紐付け SINGLE_A/B/C（馬単 3-9、+17,170円）・EXACT_UNIV_FILL（+13,120円） |
| 2026-12-04 | 3 | C・2歳・WET・8-9頭・EARLY・混戦 | P1:COMPRESSION_LOSS（見直し：POF で◎のずれ） | 紐付け NOMKT（◎5番、三連複 4-5-9、+1,140円） |
| 2026-12-04 | 4 | C・2歳・WET・10頭・EARLY・混戦 | P1:ROLE_P3_MISS | NO-CHANGE（三連複的中、本番より払戻が多い候補なし。3着は勝ち・連 6〜7位でどの候補でも役割外） |
| 2026-12-04 | 5 | C・WET・10頭・MID・二強 | P1:ROLE_P2_MISS | NO-CHANGE（強制昇格 ▲ の2着。強制昇格 49頭の3着内率 31% は平均並みで根拠なし） |
| 2026-12-04 | 6 | B・2歳・WET・10頭・MID・混戦 | P1:ROLE_W_MISS | NO-CHANGE（穴印3頭の決着は1例、本番より払戻が多い候補なし） |
| 2026-12-04 | 7 | C・WET・10頭・MID・三強 | P1:ROLE_W_MISS | 紐付け MKT50_CLOSE・MKT50・MKT30（勝ち馬 5→3位、三連複 3-4-6、+810円） |
| 2026-12-04 | 8 | B・WET・8-9頭・MID・一強 | P2:HIT_BUT_LOSS | 紐付け SINGLE_A/B/C（馬単 4-3・三連単 4-3-7、+15,680円）・EXACT_UNIV_FILL（+14,140円） |
| 2026-12-04 | 9 | B・WET・10頭・MID・三強 | OK | NO-CHANGE（三連複・三連単とも的中） |
| 2026-12-04 | 10 | B・WET・10頭・LATE・一強 | P1:ROLE_W_MISS | NO-CHANGE（1〜3着とも役割外、どの候補も勝ち馬 4位以下で券面に届かない） |
| 2026-12-04 | 11 | OTHER（牝馬選抜別定）・WET・10頭・LATE・一強 | P1:ROLE_P3_MISS（見直し：本命禁止の多数化で◎が勝ち順位10位） | 新候補 FD_MAJORITY・修正（challengers.replay の本命禁止、P0）・Red 新規則 P3_HONMEI_LOW_RANK（#605） |
| 2026-12-04 | 12 | B・WET・10頭・LATE・一強 | P0:DEAD_HEAT（精算は正しい。見直し：POF で◎のずれ） | 紐付け NOMKT（◎2番、+5,930円） |
| 2026-12-05 | 1 | C・WET・10頭・EARLY・混戦 | P1:ROLE_W_MISS | 紐付け MKT50_CLOSE・MKT50（勝ち馬 6→2位、三連複 2-3-5、+9,390円） |
| 2026-12-05 | 2 | D・2歳・WET・8-9頭・EARLY・三強 | P1:ROLE_W_MISS | 紐付け MKT50・MKT_PLACE50 の 2歳分割の追跡（本番より払戻が多い候補なし、勝ち馬 8→5位） |
| 2026-12-05 | 3 | C・2歳・WET・8-9頭・EARLY・二強 | P1:ROLE_P2_MISS | 紐付け MKT_PLACE50・MKT50（三連複・三連単 2-6-9／9-2-6、+25,730円） |
| 2026-12-05 | 4 | C・WET・10頭・EARLY・一強 | P1:ROLE_P3_MISS | 紐付け MKT30・MKT30_PICKS（三連複・三連単、+14,760円） |
| 2026-12-05 | 5 | B・WET・10頭・MID・混戦 | P1:ROLE_W_MISS | 紐付け MKT50_CLOSE（勝ち馬 5→3位、払戻は本番と同じ） |
| 2026-12-05 | 6 | B・2歳・WET・10頭・MID・一強 | P1:ROLE_P2_MISS | NO-CHANGE（2着は全候補で役割外、本番より払戻が多い候補なし） |
| 2026-12-05 | 7 | B・WET・10頭・MID・一強 | P1:ROLE_W_MISS | 紐付け MKT_PLACE50・MKT50（三連複 1-4-8、+1,020円） |
| 2026-12-05 | 8 | A・2歳・WET・10頭・MID・混戦 | P1:ROLE_W_MISS | NO-CHANGE（人気を混ぜると勝ち馬の順位が下がる、A は 7R で判断できない） |
| 2026-12-05 | 9 | B・WET・8-9頭・MID・二強 | P1:ROLE_W_MISS | NO-CHANGE（勝ち馬・3着馬とも全候補で役割外。bta −6 の勝ちは累計で偶然の範囲） |
| 2026-12-05 | 10 | B・WET・10頭・MID・一強 | P1:ROLE_P2_MISS | NO-CHANGE（9番人気の2着は全候補で役割外） |
| 2026-12-05 | 11 | A・WET・8-9頭・LATE・混戦 | P1:COMPRESSION_LOSS（見直し：◎1頭軸の組み立てで NOT_FORMED） | 紐付け AXIS2・EXACT_UNIV_FILL（三連複 1-3-8、+25,340円）・修正（review の説明文、12/05 反省会PR） |
| 2026-12-05 | 12 | B・WET・10頭・LATE・一強 | OK | 紐付け MKT_PLACE50（三連単 6-1-4 も的中、+33,640円） |
| 2026-12-06 | 1 | C・WET・10頭・EARLY・二強 | P1:ROLE_W_MISS | 新候補 KCP_ABLATE_bta_FULL（#629、1・2着とも bta −6）・紐付け MKT50・MKT_PLACE50（三連複 1-3-7、+1,790円） |
| 2026-12-06 | 2 | D・2歳・WET・8-9頭・EARLY・一強 | P2:HIT_BUT_LOSS | 紐付け SINGLE_B・SINGLE_C（+7,670円）・EXACT_2HEAD（三連単 2-3-1、+6,830円） |
| 2026-12-06 | 3 | D・2歳・WET・8-9頭・EARLY・一強 | P1:ROLE_W_MISS | 紐付け KCP_ABLATE_bta_FULL（#629、8番人気の勝ち馬が bta −6 で勝ち順位9位） |
| 2026-12-06 | 4 | C・2歳・WET・8-9頭・EARLY・三強 | P1:COMPRESSION_LOSS（見直し：◎1頭軸の組み立てで NOT_FORMED） | 紐付け AXIS2_CLOSE（三連複 1-4-7、+950円）・MKT50_CLOSE（三連単 1-7-4、+6,050円） |
| 2026-12-06 | 5 | C・WET・10頭・MID・二強 | P1:ROLE_W_MISS | NO-CHANGE（6・8番人気の1・2着は全候補で役割外、偶然の範囲） |
| 2026-12-06 | 6 | B・2歳・WET・10頭・MID・三強 | P1:COMPRESSION_LOSS（見直し：◎1頭軸の組み立てで NOT_FORMED） | 紐付け EXACT_UNIV_FILL・EXACT_2HEAD（三連複 2-4-5、+7,480円） |
| 2026-12-06 | 7 | B・WET・10頭・MID・三強 | P1:ROLE_W_MISS | 紐付け KCP_ABLATE_bta_FULL（#629、1・2着とも bta −6） |
| 2026-12-06 | 8 | A・2歳・WET・8-9頭・MID・一強 | P1:ROLE_W_MISS | NO-CHANGE（本番より払戻の多い候補なし、A×WET 8R で判断できない） |
| 2026-12-06 | 9 | B・WET・10頭・MID・二強 | P0:CHECK10_MISSED（機械は P1:ROLE_P2_MISS） | 修正 #628（直前見直しを逃したときの記録・警告・オッズ取得） |
| 2026-12-06 | 10 | B・WET・10頭・LATE・混戦 | OK | 紐付け（反例）MKT50_CLOSE・AXIS2_CLOSE が三連単 21,100円を失う |
| 2026-12-06 | 11 | オープン・WET・10頭・LATE・混戦 | P1:ROLE_P2_MISS | 紐付け KCP_ABLATE_bta_FULL（#629、2着が bta −6 で勝ち順位10位） |
| 2026-12-06 | 12 | B・WET・8-9頭・LATE・一強 | P1:ROLE_P3_MISS | 紐付け EXACT_2HEAD（三連複 1-3-8、+6,140円）・SINGLE_A（+2,420円） |
| 2026-12-12 | 1 | C・WET・10頭・EARLY・一強 | P1:ROLE_W_MISS | 紐付け KCP_ABLATE_bta_FULL・MKT50（本番に昇格、勝ち馬 9→7位） |
| 2026-12-12 | 2 | D・2歳・WET・8-9頭・EARLY・一強 | P1:ROLE_W_MISS | NO-CHANGE（5・9・7番人気の組、全候補で勝ち馬 6位以下、偶然の範囲） |
| 2026-12-12 | 3 | C・2歳・WET・10頭・EARLY・一強 | P1:ROLE_W_MISS | NO-CHANGE（10番人気の勝ち馬は全候補で10位。1・2番人気の役割外は本番に昇格した MKT50 が受け持つ） |
| 2026-12-12 | 4 | C・WET・10頭・EARLY・三強 | P1:ROLE_P3_MISS | 紐付け SINGLE_A・SINGLE_C（馬単 10-7、+3,730円） |
| 2026-12-12 | 5 | C・WET・10頭・MID・二強 | P1:ROLE_W_MISS | 紐付け KCP_ABLATE_bta_FULL（勝ち馬が bta −6、8→6位） |
| 2026-12-12 | 6 | B・2歳・WET・10頭・MID・一強 | P1:ROLE_P2_MISS | NO-CHANGE（2着の5番人気は全候補で下位、B は強い条件） |
| 2026-12-12 | 7 | B・WET・10頭・MID・一強 | P2:HIT_BUT_LOSS | 紐付け MKT50（本番に昇格、三連単 9-3-10 +3,020円）・EXACT_2HEAD・EXACT_UNIV_FILL |
| 2026-12-12 | 8 | A・2歳・WET・10頭・MID・一強 | P1:ROLE_W_MISS | NO-CHANGE（払戻の多い候補なし、クラス A 8R で判断できない） |
| 2026-12-12 | 9 | B・WET・8-9頭・MID・一強 | P1:COMPRESSION_LOSS（◎1頭軸の組み立てで NOT_FORMED） | 紐付け AXIS2（三連複 2-8-9 +1,330円）・SINGLE_A（+2,110円）・MKT50 |
| 2026-12-12 | 10 | B・WET・10頭・MID・一強 | P1:ROLE_W_MISS（三連複は的中） | 紐付け KCP_ABLATE_bta_FULL（勝ち馬が bta −6、9→2位） |
| 2026-12-12 | 11 | B・WET・10頭・LATE・一強 | P1:ROLE_W_MISS | NO-CHANGE（払戻の多い候補なし、B×LATE は強い条件） |
| 2026-12-12 | 12 | A・WET・8-9頭・LATE・混戦 | P1:COMPRESSION_LOSS（見直し：機械は P1:XDI_FINISHER、2着の xdi 馬は役割内） | 紐付け AXIS2_CLOSE（三連複 2-3-7 +1,420円）・SINGLE_A（+3,070円）、反例 KCP_ABLATE_bta_FULL（勝ち馬 3→6位） |
| 2026-12-13 | 1 | C・WET・10頭・EARLY・一強 | P1:ROLE_W_MISS（P0:CHECK10_MISSED はランナー） | NO-CHANGE（9・10番人気の1・3着、払戻の多い候補なし。クラス C は MKT50 のもとで 30R まで確認、C は今日まで MKT50 で 4R） |
| 2026-12-13 | 2 | D・2歳・WET・8-9頭・EARLY・二強 | P1:COMPRESSION_LOSS（◎1頭軸 NOT_FORMED。MKT50 が◎を tpi 1位の4番から3番へ変えた） | 紐付け PREV（戻し先、+37,790円）・NOMKT・MKT30・MKT30_PICKS、三連複は AXIS2・AXIS2_CLOSE・EXACT_2HEAD・EXACT_UNIV_FILL（+6,630円） |
| 2026-12-13 | 3 | C・2歳・WET・8-9頭・EARLY・三強 | EXACT（見直し：機械は P1:XDI_FINISHER、3着の xdi 馬は穴印で券内） | 紐付け SINGLE_A・SINGLE_C（馬単 8-5 +2,920円） |
| 2026-12-13 | 4 | C・2歳・WET・10頭・EARLY・混戦 | P1:ROLE_W_MISS（勝ち馬 tpi 3位→MKT50 で勝ち順位6位） | 紐付け MKT30_PICKS・NOPOS・EXACT_2HEAD（三連複 +5,660円） |
| 2026-12-13 | 5 | B・2歳・WET・10頭・MID・混戦 | P1:COMPRESSION_LOSS（見直し：機械は P1:XDI_FINISHER、1〜3着とも役割内で◎1頭軸 NOT_FORMED） | NO-CHANGE（払戻の多い候補なし、7-4-8番人気、B は強い条件） |
| 2026-12-13 | 6 | C・WET・8-9頭・MID・二強 | P1:ROLE_W_MISS | NO-CHANGE（1・3着は tpi 8・9位、払戻の多い候補なし。KCP_ABLATE_bta_FULL でも勝ち馬7位＝bta 仮説の反例） |
| 2026-12-13 | 7 | C・WET・10頭・MID・混戦 | OK | 紐付け SINGLE_A/B/C（馬単 10-3 +2,130円）、13候補は払戻が少ない（反例） |
| 2026-12-13 | 8 | B・WET・10頭・MID・一強 | P1:ROLE_W_MISS | NO-CHANGE（勝ち馬 tpi 9位、最良の候補でも7位、B×WET は強い条件） |
| 2026-12-13 | 9 | B・WET・10頭・MID・一強 | P1:ROLE_P2_MISS | NO-CHANGE（2着は全候補で複勝10位。MKT50 は勝ち馬を 7→2位に上げた＝PREV との比較に記録） |
| 2026-12-13 | 10 | B・WET・10頭・LATE・三強 | OK（見直し：機械は P1:XDI_FINISHER、3着は穴印で券内） | NO-CHANGE（三連単的中 31,340円、19候補は払戻が少ない＝反例） |
| 2026-12-13 | 11 | オープン・WET・8-9頭・LATE・一強 | P1:COMPRESSION_LOSS（◎1頭軸 NOT_FORMED） | 紐付け MKT30_PICKS・PICKS・SBO60・TRACKFIT・NOPOS・KCP_ABLATE_brs/wda（◎8で +5,270円）、AXIS2・EXACT_2HEAD・EXACT_UNIV_FILL（+1,140円） |
| 2026-12-13 | 12 | B・WET・10頭・LATE・二強 | EXACT（見直し：機械は OK。MKT50 が◎を tpi 1位の10番から1番へ変えた） | 紐付け SINGLE_A/B/C（+25,370円）・PREV・MKT30・NOMKT・EXACT_UNIV_FILL（三連単 +21,160円） |
| 2026-12-14 | 1 | C・WET・8頭・EARLY・一強 | EXACT（見直し：機械は P2:HIT_BUT_LOSS。MKT50 が◎を tpi 1位の8から人気の1へ変え、三連単の頭を失った） | 紐付け PREV・NOMKT・MKT30・MKT30_PICKS・AUTO_MARKET_W_0.15（三連単 +11,470円）、SINGLE_A（+1,670円） |
| 2026-12-14 | 2 | D・2歳・WET・8-9頭・EARLY・一強 | P1:ROLE_W_MISS（勝ち馬は全候補で9位＝最下位） | NO-CHANGE（払戻の多い候補なし、偶然の比重大） |
| 2026-12-14 | 3 | D・2歳・WET・8-9頭・EARLY・一強 | OK（見直し：機械は P1:XDI_FINISHER、3着は P3 で券内） | NO-CHANGE（両券的中、払戻の多い候補なし） |
| 2026-12-14 | 4 | C・WET・10頭・EARLY・一強 | EXACT（見直し：機械は OK。勝ち馬9は W 内・頭は◎だけ） | 紐付け KCP_ABLATE_bta_FULL・KCP_ABLATE_wda・PREV（勝ち馬 3→2位、払戻は同じ） |
| 2026-12-14 | 5 | C・WET・10頭・EARLY・二強 | OK（三連単 12,900円、Rev2 で追加） | 紐付け SINGLE_B（馬単 +2,170円）、10候補は払戻が少ない（反例） |
| 2026-12-14 | 6 | B・2歳・WET・8-9頭・MID・三強 | P1:COMPRESSION_LOSS（◎1頭軸 NOT_FORMED） | 紐付け AXIS2_CLOSE・AXIS2（今日はどちらも外れ） |
| 2026-12-14 | 7 | A・2歳・WET・10頭・MID・一強 | P1:ROLE_W_MISS（三連複は的中、投資割れ） | NO-CHANGE（標本不足：クラス A 12R・◎1着 0。A の 20R で AXIS2 の差を再確認する仮説を記録） |
| 2026-12-14 | 8 | B・WET・8-9頭・MID・一強 | OK | NO-CHANGE（両券的中、10候補は払戻が少ない） |
| 2026-12-14 | 9 | B・WET・10頭・MID・一強 | P1:COMPRESSION_LOSS（◎1頭軸 NOT_FORMED、人気上位3頭の決着） | 紐付け PICKS・KCP_ABLATE_wda（+6,220円）、SINGLE_A（+1,490円）、AXIS2・EXACT_2HEAD・EXACT_UNIV_FILL・SINGLE_B/C・KCP_ABLATE_bta_FULL（+1,280円） |
| 2026-12-14 | 10 | B・WET・8-9頭・MID・一強 | P1:ROLE_P2_MISS（2着は tpi 最下位・7番人気） | NO-CHANGE（払戻の多い候補なし） |
| 2026-12-14 | 11 | A・WET・10頭・LATE・一強 | P1:ROLE_P3_MISS（Rev2 で3着馬が P3 から外れ、初版の三連複 3,570円を失った） | 紐付け PICKS・MKT30_PICKS・AUTO_PICKS_W_0.75・BSI_REC・KCP_ABLATE_bta_FULL・KCP_ABLATE_brs_FULL（+3,570円）、SINGLE_A/B/C（+1,630円） |
| 2026-12-14 | 12 | B・WET・10頭・LATE・一強 | P1:ROLE_P2_MISS（2・3着とも役割外、7・9番人気） | NO-CHANGE（払戻の多い候補なし） |
| 2026-12-19 | 1 | C・MID・10頭・EARLY・混戦 | P1:ROLE_W_MISS | NO-CHANGE（払戻の多い候補なし。3着は8番人気・全候補で役割外） |
| 2026-12-19 | 2 | D・2歳・MID・10頭・EARLY・三強 | P2:HIT_BUT_LOSS（◎1着だが2着9が三連単の2着列に入らず） | 紐付け SINGLE_A・SINGLE_C（馬単 +1,130円）。反例 PREV・NOMKT・MKT30_PICKS・AUTO_MARKET_W_0.15・SINGLE_B（−930円） |
| 2026-12-19 | 3 | C・2歳・MID・10頭・EARLY・二強 | EXACT（◎○の差 0.01 で頭を1頭に固定。機械は P2:HIT_BUT_LOSS） | 紐付け EXACT_2HEAD・EXACT_UNIV_FILL・SINGLE_B・PREV・NOMKT・MKT30・MKT30_PICKS・AUTO_MARKET_W_0.15・KCP_ABLATE_brs_FULL（+3,130円）、SINGLE_A/C（+830円） |
| 2026-12-19 | 4 | B・2歳・MID・10頭・EARLY・二強 | P1:ROLE_P3_MISS（直前の人気の低下で3着馬が役割外に。Rev1 は三連複的中） | 紐付け AXIS2・AXIS2_CLOSE・SBO0（+4,850円）、SINGLE_A/B/C（+1,540円） |
| 2026-12-19 | 5 | B・2歳・MID・9頭・MID・二強 | P1:COMPRESSION_LOSS（◎1頭軸 NOT_FORMED。機械は P1:XDI_FINISHER、3着は役割内） | 紐付け AXIS2・AXIS2_CLOSE・EXACT_2HEAD・EXACT_UNIV_FILL（+4,630円）、SINGLE_A/B/C（+2,370円） |
| 2026-12-19 | 6 | C・MID・10頭・MID・一強 | OK | NO-CHANGE（両券的中。反例 AXIS2・EXACT_2HEAD・EXACT_UNIV_FILL・NOPOS・KCP_ABLATE_brs/brs_FULL −6,210円、SINGLE_A/B/C −5,090円） |
| 2026-12-19 | 7 | C・MID・9頭・MID・一強 | P1:ROLE_P2_MISS（2着9は連7位で P2 に1つ届かず、◎8 も8着） | 紐付け SBO60・KCP_ABLATE_wda・AXIS2・EXACT_2HEAD（+1,620円、投資割れは変わらず） |
| 2026-12-19 | 8 | C・MID・9頭・MID・一強 | EXACT（三連単 4-3-9 を REDUNDANT-THIN-THIRD で削除。機械は P2:HIT_BUT_LOSS） | 紐付け SINGLE_B/C（+8,820円）、MKT_PLACE50・SBO60・CUTS_ALT・AUTO_SBO_SHARE_0.15・KCP_ABLATE_mpa/wda（+7,900円）。反例 13候補（−1,930円） |
| 2026-12-19 | 9 | B・MID・10頭・MID・混戦 | OK（見直し：機械は P1:XDI_FINISHER、2着は穴印で券内。三連単の2着列に入らず） | 紐付け PREV・NOMKT・MKT30・MKT30_PICKS・AUTO_MARKET_W_0.15・AUTO_PICKS_W_0.75（+33,350円）、SINGLE_A（+5,340円）。反例 KCP_ABLATE_wda（−7,230円） |
| 2026-12-19 | 10 | B・MID・10頭・MID・混戦 | P1:ROLE_P2_MISS（2着同着の1・10番とも P2 外。機械は P0:DEAD_HEAT＝記録の印） | NO-CHANGE（払戻の多い候補なし。PLACE の保存値を #792 の式で測り直し） |
| 2026-12-19 | 11 | A・MID・10頭・LATE・一強 | P1:ROLE_P2_MISS（2着6は連7位、◎7 も6着） | 紐付け EXACT_2HEAD（+5,250円）。A 限定の2頭軸の仮説は 13/20R |
| 2026-12-19 | 12 | オープン・MID・10頭・LATE・一強 | P1:COMPRESSION_LOSS（◎1頭軸 NOT_FORMED。◎は単勝 1.0倍の1番でなく6番） | 紐付け SINGLE_B/C（+3,860円）、EXACT_UNIV_FILL（+3,540円）、AXIS2・EXACT_2HEAD（+1,320円）、SINGLE_A（+320円） |
| 2026-12-20 | 1 | C・MID・9頭・EARLY・二強 | P1:ROLE_W_MISS（直前の人気低下で勝ち馬が W 外に。三連複は的中） | NO-CHANGE（払戻の多い候補なし。反例 MKT30 系・NOMKT・PREV −790円） |
| 2026-12-20 | 2 | D・2歳・MID・10頭・EARLY・混戦 | OK（Rev2 の◎の入れ替わりで三連複 5,000円） | NO-CHANGE（反例 SBO0・PICKS・SINGLE_B 等7候補 −5,000円） |
| 2026-12-20 | 3 | B・2歳・MID・10頭・EARLY・一強 | P1:COMPRESSION_LOSS（◎1頭軸 NOT_FORMED） | 紐付け AXIS2・EXACT_2HEAD・EXACT_UNIV_FILL・SINGLE_*（反例：どれも 0円） |
| 2026-12-20 | 4 | B・MID・10頭・EARLY・一強 | EXACT（○1着・◎2着・▲3着、頭を◎1頭に固定。機械は P2:HIT_BUT_LOSS） | 紐付け SINGLE_A/B/C（+8,500円）、EXACT_UNIV_FILL（+6,450円） |
| 2026-12-20 | 5 | B・MID・9頭・MID・一強 | P2:HIT_BUT_LOSS（三連複 510円）＋P0:CHECK10_MISSED | 修正の確認（地方側 a461eb7204）・反省の P0 の数え方を修正（#801） |
| 2026-12-20 | 6 | B・MID・10頭・MID・一強 | P1:ROLE_P3_MISS（1→4番人気に下がった3着馬が役割外。◎も6着） | 紐付け SINGLE_A（+3,290円） |
| 2026-12-20 | 7 | B・2歳・MID・10頭・MID・三強 | P1:ROLE_W_MISS（勝ち馬は勝8位、▲印で三連複は的中） | NO-CHANGE（反例 14候補 −1,160円） |
| 2026-12-20 | 8 | A・2歳・MID・10頭・MID・一強 | P2:HIT_BUT_LOSS（人気上位3頭で三連複 740円） | NO-CHANGE（A の仮説 14/20R、2歳の記録 4/30R。反例 AUTO_MARKET_W_0.15・NOMKT・PREV −740円） |
| 2026-12-20 | 9 | B・MID・9頭・MID・一強 | EXACT（○1着・◎2着・▲3着。機械は P2:HIT_BUT_LOSS） | 紐付け SINGLE_A/B/C（+2,790円）、EXACT_UNIV_FILL（+2,020円） |
| 2026-12-20 | 10 | B・MID・10頭・LATE・二強 | P1:ROLE_W_MISS（6番人気・印なしの勝ち、三連複 18,390円） | NO-CHANGE（全候補が外れ、公開の成分に手がかりなし） |
| 2026-12-20 | 11 | A・MID・10頭・LATE・一強 | P1:COMPRESSION_LOSS（◎1頭軸 NOT_FORMED、◎は9着） | 紐付け AXIS2・EXACT_UNIV_FILL・SINGLE_*（反例：どれも 0円）。A の仮説 15/20R |
| 2026-12-20 | 12 | オープン・MID・9頭・LATE・二強 | P1:ROLE_P2_MISS（2着は連7位。◎1着で三連複 3,430円） | NO-CHANGE（反例 11候補 −3,430円） |
| 2026-12-21 | 1 | C・MID・9頭・EARLY・一強 | OK（三連単 10,550円・PFS 434.8%） | NO-CHANGE（反例 SINGLE_A/B/C −7,720円、PREV・NOMKT 等 −10,550円） |
| 2026-12-21 | 2 | D・2歳・MID・9頭・EARLY・一強 | P1:COMPRESSION_LOSS（◎1頭軸 NOT_FORMED、◎は7着） | 紐付け AXIS2・EXACT_2HEAD・EXACT_UNIV_FILL（+1,620円）。2歳の記録 |
| 2026-12-21 | 3 | D・2歳・MID・9頭・EARLY・一強 | P1:ROLE_W_MISS（勝ち馬は人気だけで勝5位、◎は7着） | 紐付け AXIS2・EXACT_2HEAD・EXACT_UNIV_FILL（+1,730円）。2歳の記録 |
| 2026-12-21 | 4 | C・2歳・MID・10頭・EARLY・一強 | EXACT（頭を◎1頭に固定、三連複 760円。機械は P2:HIT_BUT_LOSS） | NO-CHANGE（35候補すべて 760円）。2歳の記録 |
| 2026-12-21 | 5 | C・MID・9頭・MID・一強 | OK（Rev2 で三連単 12,920円を追加） | NO-CHANGE（反例 SINGLE_A −10,810円ほか） |
| 2026-12-21 | 6 | C・MID・10頭・MID・混戦 | EXACT（勝1位の○が MOP で◎になれず頭を外す。機械は P2:HIT_BUT_LOSS） | 紐付け NOMKT・EXACT_UNIV_FILL（+16,410円）、SINGLE_A/B/C（+3,190円） |
| 2026-12-21 | 7 | B・MID・10頭・MID・一強 | OK（Rev2 で◎が入れ替わり三連単 3,340円） | 紐付け SINGLE_A/B/C（+1,260円）。B×MID の記録 |
| 2026-12-21 | 8 | A・2歳・MID・10頭・MID・混戦 | P1:ROLE_P2_MISS（2着は内部指数で最下位の無印） | NO-CHANGE（全候補 0円）。A の監視 16/20R・2歳の記録 |
| 2026-12-21 | 9 | B・MID・9頭・MID・二強 | P1:ROLE_W_MISS（8番人気の穴印が勝ち、◎5着） | NO-CHANGE（全候補 0円）。B×MID の記録 |
| 2026-12-21 | 10 | B・MID・10頭・LATE・一強 | P1:ROLE_P2_MISS（2着は無印8番人気、2頭軸で三連複 4,910円） | NO-CHANGE（反例 MKT30 系・NOMKT・PREV・SINGLE_* −4,910円）。B×MID の記録 |
| 2026-12-21 | 11 | A・MID・8頭・LATE・一強 | OK（◎1着・三連単 12,450円。5番が競走中止） | NO-CHANGE（反例 SINGLE_A −11,730円ほか）。A の監視 17/20R |
| 2026-12-21 | 12 | B・MID・10頭・LATE・二強 | P1:ROLE_W_MISS（10番人気の無印が勝ち、三連複 33,290円） | NO-CHANGE（全候補 0円）。B×MID の記録 |
| 2026-12-28 | 1 | C・WET・9頭・EARLY・一強 | P1:ROLE_W_MISS（勝ち順位5位の4番人気が勝ち、三連複 840円で投資割れ） | NO-CHANGE（払戻の多い候補なし。XDI の勝ち馬は SBO60・POS_NOBACK が比較中） |
| 2026-12-28 | 2 | D・2歳・WET・10頭・EARLY・二強 | OK（◎1着・三連単 3,280円） | 候補に紐付け SINGLE_B（+1,150円）。反例 EXACT_2HEAD −3,280円 |
| 2026-12-28 | 3 | C・2歳・WET・10頭・EARLY・混戦 | P1:ROLE_P2_MISS（2着は勝・連とも最下位の7番人気） | NO-CHANGE（全候補 0円）。2歳は EXACT_2HEAD の事前固定の比較中 |
| 2026-12-28 | 4 | C・WET・9頭・EARLY・一強 | P1:ROLE_P2_MISS（2着は穴印8番人気、穴の券に組なし） | 候補に紐付け BENTER_CL_RIDGE（+1,220円、12R 目） |
| 2026-12-28 | 5 | B・WET・10頭・EARLY・一強 | P1:COMPRESSION_LOSS（1〜3着は役割内、◎1頭軸で NOT_FORMED） | 候補に紐付け COMP_W_RIDGE・BENTER_CL 系・POS_NOBACK・PICKS・KCP_ABLATE_wda ほか（+6,720円） |
| 2026-12-28 | 6 | B・2歳・WET・10頭・MID・混戦 | P1:COMPRESSION_LOSS（◎1頭軸で NOT_FORMED、三連複 5,800円） | NO-CHANGE（全候補 0円。AXIS2_CLOSE・EXACT_2HEAD が同じ狙いで比較中） |
| 2026-12-28 | 7 | B・WET・10頭・MID・三強 | OK（◎1着・三連単 6,750円） | 候補に紐付け SINGLE_A・B・C（+1,610円） |
| 2026-12-28 | 8 | A・2歳・WET・10頭・MID・一強 | P1:ROLE_P2_MISS（2着は無印6番人気、三連複 2,480円で投資割れ） | 候補に紐付け COMP_W_RIDGE・BENTER_CL_RIDGE（+10,260円）。A の監視 18/20R |
| 2026-12-28 | 9 | B・WET・10頭・MID・一強 | OK（◎1着・三連複 3,140円、三連単は NOT_FORMED） | 候補に紐付け SINGLE_A（+3,730円） |
| 2026-12-28 | 10 | B・WET・10頭・MID・混戦 | P1:ROLE_P3_MISS（3着は穴印6番人気、穴の券に組なし） | 候補に紐付け EXACT_2HEAD・COMP_W_RIDGE・BENTER_CL_RIDGE（+3,360円） |
| 2026-12-28 | 11 | OTHER・WET・10頭・LATE・二強 | P1:ROLE_P3_MISS（◎○が入れ替わり、3着は無印4番人気。三連複 310円） | 候補に紐付け SINGLE_A・B・C（+330円） |
| 2026-12-28 | 12 | B・WET・9頭・LATE・二強 | P1:ROLE_W_MISS（勝ち順位5位の3番人気が勝ち） | 候補に紐付け TRACKFIT・SBO60・KCP_ABLATE_bta_FULL・EXACT_UNIV_FILL・EXACT_2HEAD（+2,550円） |
| 2026-12-29 | 1 | C・WET・10頭・EARLY・三強 | P1:ROLE_W_MISS（加点材料の無い5番人気が勝ち、◎は競走中止） | NO-CHANGE（全候補 0円）。クラス C は 30R の確認（29/30R） |
| 2026-12-29 | 2 | D・2歳・WET・10頭・EARLY・混戦 | P1:ROLE_W_MISS（tpi 首位の8番人気が人気の混合で勝5位、三連複 3,120円） | NO-CHANGE（払戻の多い候補なし）。2歳は EXACT_2HEAD の事前固定の比較中 |
| 2026-12-29 | 3 | C・2歳・WET・8-9頭・EARLY・一強 | OK（三連複 6,580円、三連単は頭が◎だけで EXACT） | 候補に紐付け COMP_W_RIDGE（+26,490円）・SINGLE_A（+2,060円） |
| 2026-12-29 | 4 | C・WET・8-9頭・EARLY・一強 | P1:ROLE_P2_MISS（2着は穴印8番人気、◎1頭軸に組なし） | 候補に紐付け AXIS2・MKT_PLACE50・COMP_W_RIDGE・BENTER_CL_RIDGE（+2,430円） |
| 2026-12-29 | 5 | B・2歳・WET・10頭・MID・混戦 | P1:ROLE_P2_MISS（2着は穴印8番人気、上位差 0.33） | 候補に紐付け EXACT_2HEAD・AXIS2_CLOSE・AXIS2・COMP_W_RIDGE（+6,700円） |
| 2026-12-29 | 6 | C・WET・8-9頭・MID・一強 | P1:ROLE_W_MISS（上位差 22 の◎が着外、6番人気が勝ち） | NO-CHANGE（全候補 0円） |
| 2026-12-29 | 7 | B・WET・10頭・MID・一強 | P1:ROLE_W_MISS（P0:CHECK10_MISSED はランナーの停止） | NO-CHANGE（全候補 0円）。#628 の記録・警告は正しく動いた |
| 2026-12-29 | 8 | （予想なし、17:55 発走） | P0:MISSED_DEADLINE（Mac のランナーが 16:57〜18:03 停止） | NO-CHANGE（コードでは直せない。報告に含める） |
| 2026-12-29 | 9 | B・WET・10頭・MID・一強 | P0:FEED_MISSING（GitHub のランナーで収集ファイル・NAR 台帳なし、参考扱い。◎1着・三連単 4,890円） | 修正 #915（欠落の記録・警告） |
| 2026-12-29 | 10 | B・WET・8-9頭・MID・混戦 | P0:FEED_MISSING（三連複 310円の投資割れ、三連単 4点で2着が落ちた） | 修正 #915・候補に紐付け SBO60・KCP_ABLATE_wda・COMP_W_RIDGE ほか（+660円） |
| 2026-12-29 | 11 | GRADED・2歳・WET・8-9頭・LATE・混戦 | P0:FEED_MISSING（重賞で情報なし、9番人気が勝ち。三連複 24,250円） | 修正 #915・候補に紐付け PREV・NOMKT・MKT30 系・SBO0・EXACT_UNIV_FILL（+24,250円） |
| 2026-12-29 | 12 | B・WET・10頭・LATE・一強 | P0:FEED_MISSING（Rev1 の三連複 9,680円を直前見直しで失った） | 修正 #915・候補に紐付け AXIS2・MKT_PLACE50・PREV・NOMKT（+9,680円） |
| 2026-12-30 | 1 | C・WET・8-9頭・EARLY・二強 | P0:FEED_MISSING（ランナー）／P1:ROLE_W_MISS（穴印6番人気が勝ち、◎着外） | 候補に紐付け PREV・NOMKT・AUTO_MARKET_W_0.15・AXIS2・AXIS2_CLOSE・EXACT_2HEAD・EXACT_UNIV_FILL（+3,820円） |
| 2026-12-30 | 2 | D・2歳・WET・8-9頭・EARLY・混戦 | P0:FEED_MISSING／P1:ROLE_W_MISS（9・5番人気の1-2着がともに役割外） | NO-CHANGE（全候補 0円）。2歳は EXACT_2HEAD の事前固定の比較（20/30R） |
| 2026-12-30 | 3 | D・2歳・WET・10頭・EARLY・一強 | P0:FEED_MISSING／P1:ROLE_P3_MISS（3着は xdi の8番人気） | 候補に紐付け MKT_PLACE50（+12,660円） |
| 2026-12-30 | 4 | C・2歳・WET・10頭・EARLY・混戦 | P0:FEED_MISSING／P1:ROLE_P2_MISS（2着は連8位の5番人気） | NO-CHANGE（全候補 0円） |
| 2026-12-30 | 5 | C・2歳・WET・10頭・MID・混戦 | P0:FEED_MISSING／P1:ROLE_W_MISS（三連複 1,640円の投資割れ） | NO-CHANGE（払戻の多い候補なし） |
| 2026-12-30 | 6 | C・WET・10頭・MID・一強 | P0:FEED_MISSING／P1:ROLE_W_MISS（3番人気が勝6位、三連複 1,200円の投資割れ） | NO-CHANGE（払戻の多い候補なし） |
| 2026-12-30 | 7 | C・WET・8-9頭・MID・混戦 | P0:FEED_MISSING／P1:ROLE_P2_MISS（◎1着、2着は穴印9番人気） | 候補に紐付け NOMKT・PREV・AUTO_MARKET_W_0.15・SBO60・BENTER_CL・EXACT_UNIV_FILL（+6,830円） |
| 2026-12-30 | 8 | B・WET・10頭・MID・一強 | P0:FEED_MISSING／P1:ROLE_W_MISS（5番人気が勝ち、3着10番人気） | NO-CHANGE（全候補 0円） |
| 2026-12-30 | 9 | B・WET・8-9頭・MID・混戦 | P0:FEED_MISSING・CHECK10_MISSED（ランナーの空き）／三連単の頭（◎3着、上位差 0.15） | 候補に紐付け SINGLE_A・B・C（+3,850円） |
| 2026-12-30 | 10 | B・WET・10頭・LATE・混戦 | P0:FEED_MISSING／三連単の頭（◎着外、勝ち馬は勝2位） | 候補に紐付け SINGLE_A・C（+1,510円） |
| 2026-12-30 | 11 | GRADED・3歳・WET・10頭・LATE・一強 | P0:FEED_MISSING（重賞 BG1 を情報なしで予想）／P1:ROLE_W_MISS | NO-CHANGE（全候補 0円） |
| 2026-12-30 | 12 | B・WET・10頭・LATE・混戦 | P0:FEED_MISSING／三連単の2着（1番人気が連5位）、直前見直しで三連複 2,370円を得た | 候補に紐付け SINGLE_A（+300円） |
| 2027-01-02 | 1 | C・WET・10頭・EARLY・一強 | P1:ROLE_P2_MISS（2着は穴印の7番人気・連7位。◎1着で三連複 4,000円） | NO-CHANGE（払戻の多い候補なし、反例17本 −4,000円） |
| 2027-01-02 | 2 | D・3歳・WET・10頭・EARLY・二強 | P1:COMPRESSION_LOSS（◎1頭軸 NOT_FORMED。Rev2 で◎4→9 になり Rev1 の三連複 1,130円を失った） | 紐付け AXIS2・AXIS2_CLOSE・EXACT_2HEAD・EXACT_UNIV_FILL・COMP_W_RIDGE・BENTER_CL 系（+1,130円）。Rev2 の悪化例は #928 で登録済み |
| 2027-01-02 | 3 | C・3歳・WET・10頭・EARLY・一強 | P1:COMPRESSION_LOSS（◎1番人気が着外、直前に大きく売れた2頭が1・3着） | 紐付け AXIS2・EXACT_2HEAD（+1,990円） |
| 2027-01-02 | 4 | C・3歳・WET・10頭・EARLY・混戦 | P1:ROLE_P2_MISS（実の原因は wda +10 の◎を三連単の頭に固定。三連複 2,790円は投資割れ） | 紐付け KCP_ABLATE_wda・COMP_W_RIDGE・BENTER_CL_RIDGE（+12,220円） |
| 2027-01-02 | 5 | C・WET・10頭・EARLY・一強 | P1:ROLE_W_MISS（6番人気・成分の加点なしの勝ち。三連複 2,320円は投資割れ） | NO-CHANGE（払戻の多い候補なし、公開の成分に手がかりなし） |
| 2027-01-02 | 6 | B・3歳・WET・10頭・EARLY・一強 | P1:ROLE_W_MISS（3番人気・印なしの勝ち、発走前 Red R2 が当たり） | 紐付け COMP_W_RIDGE（+5,830円） |
| 2027-01-02 | 7 | B・WET・10頭・MID・一強 | P1:COMPRESSION_LOSS（wda +10 の◎が着外、1番人気が1着） | 紐付け KCP_ABLATE_wda・COMP_W_RIDGE・BENTER_CL 系（+6,430円）、AXIS2・EXACT_*（+1,510円） |
| 2027-01-02 | 8 | GRADED・WET・7頭・MID・一強 | P1:ROLE_W_MISS（帯広記念。1.1倍の◎が2着、三連複 720円） | NO-CHANGE（全候補が同じ払戻、7頭立ての1レース） |
| 2027-01-02 | 9 | B・WET・10頭・MID・混戦 | P1:ROLE_P3_MISS（3着は9番人気・全順位で最下位） | 紐付け KCP_ABLATE_bta_FULL・KCP_ABLATE_brs(_FULL)・SBO60（+7,630円） |
| 2027-01-02 | 10 | B・MID・9頭・MID・一強 | P2:LOW_PAYOUT_STRUCTURE（◎○△で三連複・三連単的中、PFS 178.9%） | 紐付け SINGLE_A/B/C（+770円）。B×MID の事前固定の検証 7/20R |
| 2027-01-02 | 11 | B・MID・10頭・MID・一強 | P1:ROLE_W_MISS（bta −6 の3番人気が勝ち、2着も P2 外） | NO-CHANGE（全候補 0円）。B×MID の検証に数える |
| 2027-01-02 | 12 | B・MID・9頭・LATE・混戦 | P1:ROLE_W_MISS（上位差 0.22、穴印の7・6番人気で1・2着。発走前 Red P2 が当たり） | NO-CHANGE（全候補 0円、MKT50_CLOSE・SINGLE_C も 0円） |

## KCP・KIEP・KDP・KSP・KAP・KAG 較正台帳

月が変わった最初の反省会で前月を1段落にまとめる（12月の初回 12/04 で書き漏らしたため 12/05 に作成）。取得元の無い項目（発走後の位置・障害失敗・停止回数）は UNKNOWN。平地の係数・KRS は使わない。確率・EV は出さない。

- 2026-11（11/21〜11/30、6開催日・69R、締切超過 3R）：精算 PFS 81.2%（最高1本除き 63.4%）、三連複 28R・三連単 6R 的中、◎1着 20・3着内 40、勝ち馬∈W 49/69。KCP（3着内 AUC）：pop 0.682 に対し place_score 0.652・tpi 0.651・win_score 0.650（人気との差 約 −0.03）、bta 0.605・cci 0.561・isv 0.556・jbr 0.544・brs 0.523・lis 0.502・front 0.497・cpu 0.493・wda 0.485・mpa 0.474（100R 未満で KCP_ABLATE の自動登録なし）。KIEP：単調でない成分 brs・cpu・front_bonus・isv・lis・mpa・wda、欠損率は bsi・isv 0.482（月の前半の取得不足）、重複 wda~front_bonus 0.632、取得率 kintaro・keibabook・sbo 1.0・official 0.174。算式の版 3579c269394f（11/28 から1版）。KDP：一強 31R 138.7%・二強 11R 56.8%・混戦 18R 38.0%・三強 9R 0.0%。個別条件（11/29 の 12R が抜けた 57R 表示、11/30 に修正）：B 124.0%・D 143.7%・C 26.5%・A 5.9%、2歳 64.7%。KSP：回収 81.2%（3本除き 47.6%）、純損益 −36,730円、最大ドローダウン 65,050円（61R）、連続不的中 最長 8R。KAP：WAITING（69/72R）。KAG（Red 規則の倍率）：C1 36R 1.0・C3 33R 1.04・R2 15R 0.83・C2 4R 1.8・P1 6R 1.5・P2 3R 1.09（100R 未満）。Purple 裁定 36件：NO-CHANGE 15・SHADOW 8・EXISTING-RULE-ABSORBED 6・REGRESSION-ONLY 3・REJECT-WITH-REASON 3（EXACT_BY_W・AXIS2_EXACT_BY_W〔Owner 11/28〕・EXACT_UNIV〔自動〕）。個別レース反省（11/29 から 24R）の一番の問題：ROLE_W_MISS 8・ROLE_P2_MISS 5・OK 5・ROLE_P3_MISS 3・HIT_BUT_LOSS 2・COMPRESSION_LOSS 1。候補：登録 AUTO_* 5本（11/22）・MKT30_PICKS・EXACT_2HEAD・POS_NOBACK・NOMKT・SINGLE_A/B/C・EXACT_BY_W_FILL・EXACT_UNIV_FILL、不採用 3本、昇格・戻す・引退 0（最長 60R）。
- 2026-12（12/04〜12/30、12開催日・143R、締切超過 1R〔12/29 8R〕）：精算 PFS 69.3%（最高1本除き 62.1%）、三連複 57R・三連単 15R 的中、◎1着 30・3着内 76、勝ち馬∈W 95/143。参考扱い（情報源の欠落）16R（12/29 4R・12/30 12R）。KCP（12月のレースごとの 3着内 AUC の平均）：bsi 0.703・pop 0.699 に対し place_score 0.651・tpi 0.644・win_score 0.629（人気との差 約 −0.05）、isv 0.614・cci 0.596・bta 0.551・lis 0.542・jbr 0.542・cpu 0.539・front 0.533・mpa 0.515・wda 0.510・brs 0.476（12/06 に KCP_ABLATE_mpa・brs・wda を自動登録）。KIEP：単調でない成分 brs・dcr・jbr・lis・mpa・wda、欠損率は bsi・isv 0.125・bta・mpa・brs 0.11（12/29・30 の情報源の欠落）、重複 wda~front_bonus 0.62 前後、取得率 kintaro・keibabook 0.888・sbo 1.0・official 0.049。算式の版 705d64da8208（12/05）→ 4909fc6f4b94（12/28 記録、MKT50 の昇格後の版）。KDP：一強 71R 56.4%・二強 24R 50.9%・混戦 33R 75.8%・三強 15R 146.4%。個別条件：B 61R 74.0%・C 45R 83.0%・D 16R 52.3%・A 13R 54.5%・オープン 4R 29.1%、2歳 49R 36.5%、WET 107R 63.4%・MID 36R 86.6%。KSP（12月分）：純損益 −125,350円、最大ドローダウン 128,700円。KAP：12/29〜30 に FLAGGED（情報源の欠落）。KAG：12/14 に C1（107R・0.87）・C3（103R・1.07）を不採用、規則の版 2026-12-14T23:30。12/30 時点の倍率 E1/E5/E6 16R 1.31・C2 19R 1.84・P1 17R 1.58・P2 32R 1.11・R2 39R 1.00（100R 未満）。Purple 裁定 111件：NO-CHANGE 48・SHADOW 34・EXISTING-RULE-ABSORBED 12・ADOPT-BEFORE-FREEZE 7・REJECT-WITH-REASON 7・REGRESSION-ONLY 1・その他（確認待ち・報告）3。個別レース反省 143R の一番の問題：ROLE_W_MISS 41・ROLE_P2_MISS 20・OK 18・FEED_MISSING 16・COMPRESSION_LOSS 15・HIT_BUT_LOSS 14・ROLE_P3_MISS 10・XDI_FINISHER 7・DEAD_HEAT 2。候補：昇格 MKT50（12/12、108R）・PREV を自動で追加、登録 MKT50_CLOSE・MKT_PLACE50・FD_MAJORITY・AXIS2_CLOSE・KCP_ABLATE_mpa/brs/wda（自動）・KCP_ABLATE_brs_FULL・KCP_ABLATE_bta_FULL・SECOND_SPLIT・NEP_TRIM・HONMEI_NO_BAN・COMP_W_RIDGE・BENTER_CL・BENTER_CL_RIDGE、不採用 EXACT_BY_W_FILL（12/02）・FD_MAJORITY（12/05）・NEP_TRIM（12/14）・HONMEI_NO_BAN（12/30）、戻す・引退 0。発走後の位置・障害失敗・停止回数は UNKNOWN。

## 開催の無い日の作業台帳

Owner 2026-12-01 23:03「ばんえいが無い平日は遊んでるの？開催に向けて改善作業しないの？」。開催の無い日に、弱点の洗い出し（取り逃した払戻＝その型のレースで影の候補の最高払戻と本番の差の合計）→ 新しい候補（1日最大2つ、結果既知の参考値で本番より明らかに悪いものは登録しない）→ 仕組みの改善1つ（(a)〜(e) を順に）→ 次の開催日の準備の確認、を行う。参考値は前向きの比較・昇格に数えない。

| 日付 | 次の開催日 | 上位の弱点（取り逃した払戻・R） | 比較中の候補（前向きR → 判断まで） | 今日登録した候補（参考値、69R） | 仕組みの改善 |
|---|---|---|---|---|---|
| 2026-12-02 | 2026-12-04（金）1R 13:55 | ① 三連単・馬単の取り逃し（本番は三連複のみ・的中でも投資割れ）18R・182,000円（うち 11/29 11R の PICKS 1本 111,740円）②勝ち馬がW外（P1:ROLE_W_MISS）20R・35,860円（C・WET・10頭が中心、混戦18R 回収38%・三強9R 0%）③2着馬がP2外（P1:ROLE_P2_MISS）16R・24,080円（2着馬の複勝順位7位以下21R、10頭立て16R）。同着1R（26,790円）は精算の一件で弱点の型にしない | ① EXACT_2HEAD 36R→64R・SINGLE_A/B/C 12R→88R・EXACT_UNIV_FILL 12R→88R ② MKT30・MKT50・PICKS 60R→40R、MKT30_PICKS 36R→64R ③ 狙う候補なし（MKT50・SBO60・TRACKFIT が副次的） | MKT50_CLOSE（混戦・三強だけ人気50%：勝ち馬順位 3.58→3.36、3着内捕捉 2.116→2.116、三連複的中 27→31R、回収 153,360→165,130円、狙いの27R 19,500→31,270円）／MKT_PLACE50（複勝順位だけ人気50%：勝ち馬順位 不変、3着内捕捉 2.116→2.203、2着∈P2 48→49、三連複 27→29R、回収 153,360→158,690円、10頭立て40R 93,550→115,300円）。どちらも100Rで判断。EXACT_BY_W_FILL を Purple 自動裁定で不採用 | (a) 圧縮の記録：tickets.compression（券種ごとに役割の全組合せ・組み立て・圧縮で外した数（規則別）・買った数・全組合せのうち買った／外した／作られなかった数）を R*.json に。COMPRESSION_LOSS の証拠に経路（REMOVED:<規則>）と圧縮の記録、反省カードに「圧縮の記録」。券面・ticket_sha256 は不変。参考値の再計算（challengers.replay/reference：公開の凍結済み合成値から順位づけ以降と券面だけ。BASE の再計算は 69R 中 64R で凍結券面と一致） |
| 2026-12-03 | 2026-12-04（金）1R 13:55（楽天の出馬表で確認、12R） | 12/2 以降に開催が無く元データは同じ（69R・影あり60R）。再集計：① 本番は的中・順序券の取り逃し（OK／ORDERED_PAIR／HEAD）7R・175,010円 ② 勝ち馬がW外（ROLE_W_MISS＋ROLE_W）17R・35,860円（C・WET・10頭が中心）③ 2着馬がP2外（ROLE_P2_MISS）11R・18,400円（10頭立てが中心） | ① EXACT_2HEAD 36R→64R・SINGLE_A/B/C 12R→88R・EXACT_UNIV_FILL 12R→88R ② MKT30・MKT50・PICKS 60R→40R、MKT30_PICKS 36R→64R、MKT50_CLOSE 0R→100R ③ MKT_PLACE50 0R→100R | なし（3つとも狙いどおりの比較中の候補があり、12/4 から前向きに数える。30R 以上本番と同じ券のまま・30点になっていない候補は無く、Purple 自動裁定なし） | (b) 馬単の本番対応の準備：楽天の馬単の発走前オッズ（source.parse_odds_rank size=2、run.fetch_odds は馬単を買う券面のときだけ umatan を取得）、render の馬単の券面ツリー（買い目表記規格 第15項の順 馬単→三連複→三連単、丸数字なし、ticket_tree.roundtrip 一致）、精算（run.settle_race で EXACTA の払戻・取消の返還・同着の両方の並び）、FORMAL（tickets.exacta_gates：G-CAPITAL 30点・G-CONNECT・G-EXACTA を自動検査に含める）、review の馬単成分と odds_completeness。馬単のある券面は画像カードを出さず文字だけで配信。券面の指紋は馬単が無ければ従来と同じ。EXACTA_PRODUCTION_READY=True（本番は SINGLE_MODE=None のまま、昇格は registry の PROMOTE だけ）。次回は (c) |
| 2026-12-07 | 未確定（楽天の出馬表一覧：12/11 は該当レースなし、12/12 以降は読み取り制限で未確認。0418 は 12/04〜06） | 105R（11/21〜12/06）。① 本番は的中・順序券の取り逃し（OK）10R・105,210円（B×WET×10頭・一強が中心）② 勝ち馬がW外（ROLE_W_MISS）29R・48,230円（C・WET・10頭）③ 的中したが投資割れ（HIT_BUT_LOSS）11R・46,810円。次点 2着馬がP2外（ROLE_P2_MISS）20R・44,130円。primary の無い初期 12R（119,230円）は型にしない | ① EXACT_2HEAD 72R→28R・SINGLE_A/B/C 48R→52R・EXACT_UNIV_FILL 48R→52R ② MKT30・MKT50・PICKS 96R→4R（昇格は PROMOTE_SPREAD の水分帯2つも要る）、MKT30_PICKS 72R→28R、MKT50_CLOSE 36R→64R ③ AXIS2_CLOSE 12R→88R・SINGLE_A/B/C 48R→52R、次点 MKT_PLACE50 36R→64R | SECOND_SPLIT（(k) の候補、105R の参考値・前向きに数えない）：2着の列＝複勝順位＋人気の順位和、3着の列＝複勝順位＋人気0.5＋推奨の数0.5。勝ちの順位・P2 の人数（平均6.0頭）は不変。2着∈P2 74→81、3着∈P3 81→89（P3 平均 6.27→6.80頭、無作為 69.3→75.2）、三連複 38→43R、三連単 8→12R、回収 222,580→325,370円（投資 296,900→302,100円、最大30点）。MKT_PLACE50 の再計算（2着∈P2 80・3着∈P3 88・回収 319,870円）とほぼ同じ向きで、差は勝ちの順位を変えない点と3着の列の材料。Purple 自動裁定なし（30R 以上本番と同じ券のままの候補なし） | (k) 2着・3着の独立評価：(1) 105R のレース内順位（0＝最上位）の平均 1着/2着/3着/着外：複勝順位 .39/.48/.48/.60、人気 .36/.44/.49/.61、推奨の数 .41/.45/.47/.60。2着 vs 着外の AUC は人気 0.679・推奨の数 0.654・TPI 0.619・複勝順位 0.613、2着 vs 3着を分けるのは人気だけ（複勝順位は 2着と3着が同じ）。2着だけに効く自前の材料は無い（mpa は2着 .49 対 1着 .57 で弱く 2着寄りだが着外と差が小さい）。1着馬との交互作用も無い（2着が勝ち馬と同じ脚質 69R・期待 70.3、重量差 +1.2kg 対 他 +0.5kg）。(2) 勝ち馬を除いた条件付きの2着の順位（4位以内／6位以内）：複勝順位 62/83・勝ち順位 61/81・人気 73/92・複勝＋人気 71/87・＋推奨 70/89（無作為 49.5/74.3）。1・2着を除いた3着の順位（5位以内）：複勝順位 90・人気 83・複勝＋推奨 91・複勝＋人気＋推奨 92（無作為 70.2）。Harville・Henery 型は勝ちの強さの比なので並びを変えず、Head-local P2＝2着の順位から1着候補を除いたもの。(3) **P2 の識別力：本番 74/105（無作為 66.4）→ 候補 81/105**、P3：本番 81/105（無作為 69.3）→ 候補 89/105（無作為 75.2）。engine.SECOND_EVAL（本番 None）・tickets の2着/3着の列（second_rank/third_rank が無ければ複勝順位）、challengers の参考値に 3着∈P3。tests/test_banei_v4_second_split.py。次回は (c)、(k) は SECOND_SPLIT の前向き100Rで判断 |
| 2026-12-08 | 2026-12-12（土）（楽天の出馬表一覧：12/09〜11 は該当レースなし、12/12〜14 は帯広の1R の頁があり出馬表の公表待ち） | 12/06 以降に開催が無く元データは同じ（105R・11/21〜12/06）。12/07 の集計のまま：① 本番は的中・順序券の取り逃し（OK）10R・105,210円 ② 勝ち馬がW外（ROLE_W_MISS）29R・48,230円（C・WET・10頭）③ 的中したが投資割れ（HIT_BUT_LOSS）11R・46,810円。次点 2着馬がP2外 20R・44,130円 | ① EXACT_2HEAD 84R→16R・SINGLE_A/B/C 60R→40R・EXACT_UNIV_FILL 48R→52R ② MKT30・MKT50・PICKS 96R→4R、MKT30_PICKS 84R→16R、MKT50_CLOSE 36R→64R ③ AXIS2_CLOSE 12R→88R・SINGLE_A/B/C、次点 MKT_PLACE50 36R→64R・SECOND_SPLIT 0R→100R（影の記録の件数、registry の数え方では前向きの起点より後だけ） | NEP_TRIM（(l) の候補、105R の参考値・前向きに数えない）：コメントの否定の馬を順位の最下位へ・空いた役割を次の馬へ。勝ち馬順位 3.771→3.762、2着∈P2 74→75、3着∈P3 81→82、三連複 38→39R、回収 222,580→224,070円（投資 296,900→296,800円、最大30点）。狙いの14R：回収 26,260→27,750円。NEP_REWEIGHT（オッズの勝ち順位を土台に除外分を q で配り直す）は登録しない（q＝1 では残りの馬の並びがオッズ順と同じになり、本命・大穴の偏りの補正〔冪変換〕も並びを変えない。勝ち馬順位 オッズのみ 3.352→3.343 で、人気を混ぜる既存の候補 MKT30/MKT50/MKT_PLACE50 と同じ狙い）。Purple 自動裁定なし（比較中 30本は MAX_ACTIVE 16 を超えているが、queue の取り込みは上限の対象外。30R 以上ずっと本番と同じ券のままの候補は無い：最も近い AUTO_SCORE_win_brs0.0 で 84R 中 73R、BSI_EQ 96R 中 73R が同じ券。全候補が30点に届く） | (l) 来ない馬の識別（NEP）：(1) 105R・989頭（取消を除く）。基準：全馬の3着内率 31.9%、券外 18.9%（164頭中31、1着5・2着17・3着9。12/08 の司令の 17.4%＝149頭中26 とは券外の数え方〔直前見直しの券面〕の違い）、役割なし 20.4%。材料ごとの3着内率：障害 BTA −6 25.6%・−3 23.6%・0 28.1%・+3/+6 37.2%、障害の証拠 CONDITIONAL 28.1%・STABLE 36.1%、障害後失速 30.4%（なし 32.9%）、障害が不安定 26.4%、最重量との差 0kg 31.4%・21〜40kg 39.6%（WET で軽い馬は 42.1%＝重量は届かない理由にならない）、馬体重 −2%超の減 23.1%（13頭）、2歳 31.8%、NAR 出走 4〜10 31.2%、ISV 不安定 26.2%、連敗の信号 27.3%、軽重馬場 E 27.2%、**コメントの否定（cci<0＝comment_weak、16頭が完全に一致）0%**、人気9〜10 12.1%、複勝順位の最下位 9.7%。騎手の乗り替わりは公開の記録で全頭 False（材料が取れていない＝次の課題）。(2) 人気薄・複勝順位の最下位・少キャリアは「届かない理由」にしない（単独の規則にしない）。(3) 規則ごと（105R、結果既知の参考値）：R1 コメントの否定 16頭・誤除外 0%・q＝14/14・正解の組の保持 105/105・役割あり4頭／R2 最下位×(BTA≤−3 か ISV不安定) 93頭・8.6%（1着1・2着3・3着4）・q＝85/93／R3 下位2×人気7+×(BTA≤−3 か連敗) 88頭・10.2%・q＝64/73／R5 下位2×BTA≤−3×連敗 73頭・13.7%・q＝48/58／R6 最下位×連敗×人気7+ 43頭・4.7%・q＝41/43（役割あり0頭で券面が動かない）。R2〜R6 は複勝順位の最下位を含み、正方向の順位の反転に近いので独立の予測と呼ばない。前半・後半（11/21〜29／11/29〜12/06）で R1 は 6頭・10頭とも3着内0。(4) オッズを土台にした付け直し：勝ち馬順位 本番の勝ち順位 3.733・オッズのみ 3.352・オッズ＋R1 3.343・本番＋R1 3.724、2着∈上位6 本番 75・オッズ 83・オッズ＋R1 84。**誤除外率：本番の券外 18.9%（司令の数え方で 17.4%）→ 候補 0%（q＝1.000、14R）**、ただし 16頭で上側95%は約17%。engine.NEP_RULE（本番 None）・engine.nep_excluded・_nep_demote、challengers.REPLAYABLE に NEP_RULE。tests/test_banei_v4_nep_trim.py。次回は (c)。(l) は NEP_TRIM の前向き100Rで判断し、騎手の乗り替わり・障害で止まった回数（キンタローの集計値）を公開の記録に残す改修を次の材料にする |
| 2026-12-09 | 2026-12-12（土）（12/08 の楽天の出馬表一覧の確認による。今日の帯広の queue は空＝開催なし。今日の楽天の再確認は読み取りの許可待ちで未取得） | 12/06 以降に開催が無く元データは同じ（105R・11/21〜12/06）。12/07 の集計のまま：① 本番は的中・順序券の取り逃し（OK）10R・105,210円 ② 勝ち馬がW外（ROLE_W_MISS）29R・48,230円（C・WET・10頭）③ 的中したが投資割れ（HIT_BUT_LOSS）11R・46,810円。次点 2着馬がP2外 20R・44,130円 | registry の数え方（前向きの起点より後）：① EXACT_2HEAD 72R→28R・SINGLE_A/B/C 48R→52R・EXACT_UNIV_FILL 48R→52R ② MKT30・MKT50・PICKS 96R→4R、MKT30_PICKS 72R→28R、MKT50_CLOSE 36R→64R ③ AXIS2_CLOSE 12R→88R、次点 MKT_PLACE50 36R→64R・SECOND_SPLIT 0R→100R・NEP_TRIM 0R→100R | なし。12/08 に残った SECOND_SPLIT の同数の対照を作った：engine.SECOND_P3_SAME_COUNT（本番 False）で P3 の旗（BUY＋MONITOR）を本番の頭数にそろえると、105R の参考値で 3着∈P3 本番 81 → SECOND_SPLIT 89 → 同数 87（無作為 69.3）。券面は SECOND_SPLIT と 105R すべて同じ（MONITOR の旗は券に入らない）で、回収 325,370円も同じ。P3 の増加 8R のうち 2R が頭数の増加、6R が3着の列の並べ替え。券が同じなので候補には登録しない（参考値・前向きに数えない）。Purple 自動裁定なし | (c) 弱い条件の「同じ条件の直近の成績」を反省カードに：review.recent_same_condition・recent_condition_md・history_reviews。そのレースより前の反省だけ（前の開催日＋当日の前のレース）で、条件（クラス・世代・水分帯・頭数・レースの型・クラス×水分帯）ごとに累計と直近 20R（CARD_RECENT_N）の 勝ち馬∈W・2着∈P2・3着∈P3・三連複・PFS を出し、累計 PFS 80%（CARD_WEAK_PFS）未満・5R 以上の条件だけを「弱い条件」として R*.card.md の圧縮の記録の下に載せる。condition_ledger にレースの型（structure：一強 44R・103.8%／二強 18R・47.0%／三強 16R・37.2%／混戦 27R・69.0%）を追加。105R で当てはめると 84R に弱い条件が出る（2歳 30R・8〜9頭 29R・C 27R・混戦 20R・二強 13R・三強 11R）。ただし弱い条件が出たレースのその後の PFS は 81.9%、出なかった 21R は 47.3% で、過去の弱さはそのレースの成績を当てない（平均への回帰）。カードは反省会の材料（記録のみ）で、券面・指数は変えない。tests/test_banei_v4_recent_condition.py。次回は (d) 情報の取り込みの点検 |
| 2026-12-10 | 2026-12-12（土）（12/08 の楽天の出馬表一覧の確認による。今日の帯広の queue は空＝開催なし。今日の楽天の再確認は読み取りの許可待ちで未取得） | 12/06 以降に開催が無く元データは同じ（105R・11/21〜12/06）。12/07 の集計のまま：① 本番は的中・順序券の取り逃し（OK）10R・105,210円 ② 勝ち馬がW外（ROLE_W_MISS）29R・48,230円（C・WET・10頭）③ 的中したが投資割れ（HIT_BUT_LOSS）11R・46,810円。次点 2着馬がP2外 20R・44,130円 | 12/09 と同じ（improvement_status は 12/06 から更新なし）：① EXACT_2HEAD 72R→28R・SINGLE_A/B/C 48R→52R・EXACT_UNIV_FILL 48R→52R ② MKT30・MKT50・PICKS 96R→4R、MKT30_PICKS 72R→28R、MKT50_CLOSE 36R→64R ③ AXIS2_CLOSE 12R→88R、次点 MKT_PLACE50 36R→64R・SECOND_SPLIT 0R→100R・NEP_TRIM 0R→100R | なし（3つとも狙いどおりの比較中の候補があり、新しい結果が無い。Purple 自動裁定なし） | (d) 情報の取り込みの点検：`intake.py`（audit_race・audit_day・summarize・summary_md・main）。予想の記録（Mac の非公開キャッシュ R*.full.json があればそれ、無ければ公開の R*.json）で、出馬表・キンタロー・競馬ブック・SBO ごとに馬単位の欠け・0（馬体重・負担重量・SBO 指数・BSI・障害の平均秒）・読み違い（障害の証拠のラベル・印の文字・数値でない値）と、レース単位の FEED_ABSENT・ALL_BLANK（全馬が空：推奨の数・印・CCI）・SBO_COUNT（SBO の頭数と最大の馬番の差）・水分なしを数える。項目そのものが無い古い記録は失敗にせず schema_absent。件数だけで生の値は出さない。公開の記録 105R・1001頭（取消5）での結果：全馬成功 93R。12/04〜06 の 36R と 11/28〜29 の 24R は全情報源・全馬成功。不成功は 11/21 の人気の欠け 2R（12頭）・SBO_COUNT 1R、11/23 の騎手の欠け 7R（各1頭、11/28 以降は無い）・2歳戦 2R の CCI 全馬0（コメントなしの可能性）、11/30 10R の SBO_COUNT（最後の馬番の取消による見かけ）。キンタローは全 105R で欠け・0・読み違いなし。Mac の非公開キャッシュ（BSI・指数・障害の平均秒）は今回フォルダが接続されておらず未点検で、Mac で KM_BAN_CACHE・KM_BAN_OUT を付けて tests/test_banei_v4_intake_audit.py を走らせると直近の開催日を点検する（その他は合成データのテスト）。騎手の乗り替わり（前走の騎手との違い）は当日の特記事項の騎手変更しか取っておらず全頭なし＝材料の未取得（12/08 (l) の課題のまま）。券面・指数は不変。次回は (e) |
| 2026-12-11 | 2026-12-12（土）12R・1R 14:00（楽天の出馬表一覧で確認。第18回帯広 第4日） | 12/06 以降に開催が無く元データは同じ（105R・11/21〜12/06）。12/07 の集計のまま：① 本番は的中・順序券の取り逃し（OK）10R・105,210円 ② 勝ち馬がW外（ROLE_W_MISS）29R・48,230円（C・WET・10頭）③ 的中したが投資割れ（HIT_BUT_LOSS）11R・46,810円。次点 2着馬がP2外 20R・44,130円 | 12/10 と同じ：① EXACT_2HEAD 72R→28R・SINGLE_A/B/C 48R→52R・EXACT_UNIV_FILL 48R→52R ② MKT30・MKT50・PICKS 96R→4R、MKT30_PICKS 72R→28R、MKT50_CLOSE 36R→64R ③ AXIS2_CLOSE 12R→88R、次点 MKT_PLACE50 36R→64R・SECOND_SPLIT 0R→100R・NEP_TRIM 0R→100R。KCP_ABLATE_mpa・brs・wda（12/06 自動登録）0R→100R、queue の KCP_ABLATE_brs_FULL・bta_FULL は次の開催日の夜に取り込み | なし（弱点3つは狙いどおりの比較中の候補あり。(e) の front 単独・wda+front の除外は参考値で勝ち馬順位が悪化〔3.771→3.838・3.800〕するので登録しない。Purple 自動裁定なし） | (e) KIEP-BAN の単調でない成分・重複の原因（105R・989頭、公開の凍結済み記録）。**(1) 見かけの×（同値の多さ）**：dcr は 97.4% が 100（判定 4R）、cpu は 95.9% が 0（上位群 13頭）、lis は 87% が 0（下位群 17頭）で、3群に分けると片方の群が十数頭になる。lis>0 の3着内率 36.4% 対 0 の 31.2%（弱いが正の向き）、cpu<0 29.3% 対 32.0%。成分の欠陥ではなく判定の分け方の問題。**(2) 本当に情報が無い**：mpa（値の水準ごとの3着内率 −2:30.5%・0:35.5%・1.5:30.5%・3:31.3%・5:10%〔10頭〕）と brs（−2:32.0%・0:36.4%・+2:26.7%・+4:31.7%）は「変化なし（0）」が最も高い山なりで、前進の加点（キンタロー丸数字の仮の読み方）が3着内を当てていない。人気の層ごとでも brs>0 は 1〜3人気 39%（0 は 53%）・4〜6人気 24%（0 は 35%）と逆向き。レース内 AUC 前半/後半 mpa .481/.516・brs .515/.480、WET .499/.490・非WET .500/.549、2歳 .531/.482 で、どの条件でも 0.55 に届かない。人気との相関も mpa −0.02・brs −0.04 で人気と独立だが無情報。wda も同じ（AUC .498、WET の wda>0 31.6% 対 0 32.1%、MID 32.0% 対 31.2%＝軽量は水分帯によらず効いていない）。**(3) 重複 wda~front_bonus 0.619 は構造上**：engine.weight_terms で front_bonus の WDA 経路は wda>0 が条件、FLA 経路も最重量上位との差 10kg 以上（＝wda>0 と同じ条件）が条件なので、front_bonus>0 の馬は必ず wda>0。内訳：wda>0 だけ 196頭 29.1%、FLA（先行＋障害安定＋馬体安定）181頭 36.5%、WDA 経路の先行 62頭 25.8%、どちらも無し 550頭 32.0%。情報は重量ではなく FLA の「障害安定・馬体安定」側にある。**(4) 経路ごとと完全除外（結果既知の参考値、前向きに数えない）**：challengers.retune_tpi で COMP_W を再計算できるようにした（TPI＋Σ(新しい重み−凍結時の重み)×行の項、恒等の重みで 105R 全て券面一致）。本番 勝ち馬順位 3.771・回収率 75.0%（最高1本除く 62.7%）に対し、mpa（TPI）3.714・80.4%（68.1%）／brs（TPI のみ）3.800・83.7%（71.4%）／brs（win_brs のみ）3.752・73.4%／brs 完全除外 3.848・81.3%（69.0%）／mpa+brs 完全除外 3.781・79.9%（67.7%）／wda（TPI）3.648・58.4%（46.2%、後半 3.92 で前半だけの改善）／front（TPI）3.838・75.9%（63.6%）／wda+front 3.800・135.4%（最高 202,570円の1本、除くと 67.3%）／bta（TPI）3.676・81.3%／bta（win_bta）3.714／bta 完全除外 3.695・77.9%（64.0%、前半 104.5%・後半 51.8%＝12月の環境変化）。どれも前半・後半で向きがそろわず、既に比較中の KCP_ABLATE_mpa・brs・wda と queue の brs_FULL・bta_FULL の前向き 100R で判断する（新しい候補は作らない）。KCP の自動登録は上限3本で、front_bonus（AUC .511）・jbr（.537）は枠が空けば自動で入る。券面・指数・本番は不変。tests/test_banei_v4_kiep_ablation_ref.py。次回は (f) 独立した順位学習（NAR の過去成績が要る。Mac の ~/Downloads/km_nar が読めなければ到達点を書いて続ける） |
| 2026-12-15 | 推定 2026-12-19（土）（今日の帯広の queue は空＝開催なし。楽天の出馬表一覧は読み取りの許可待ちで未確認。12/04〜06・12/12〜14 の並びからの推定） | 141R（11/21〜12/14、一番の問題のある 129R）。① 本番は的中・順序券の取り逃し（OK）15R・134,880円（B×WET・一強が中心）② 圧縮で消えた勝ち筋（COMPRESSION_LOSS）13R・92,320円（12/13 2R の D・2歳・二強 37,790円が最大、経路は NOT_FORMED）③ 的中したが投資割れ（HIT_BUT_LOSS）13R・61,300円。次点 勝ち馬がW外（ROLE_W_MISS）42R・53,890円 | MKT50 の昇格（12/12）で比較は同じ本番のもとで数え直し、全候補 24R→76R：① SINGLE_A/B/C・EXACT_2HEAD（その15Rで SINGLE_B 151,540円 対 本番 156,680円＝まだ上回らない）② EXACT_UNIV_FILL（その13R中 10Rで 45,290円 対 本番 0円＝狙いどおり）・POS_NOBACK ③ SINGLE_A/B/C（その13R中 7Rで 50,030〜51,820円 対 本番 19,850円） | なし（3つとも狙いどおりの比較中の候補あり。(m) の案 REV2_HONMEI_ONLY は Rev2 と差が出たのが 1R だけで登録しない。Purple 自動裁定なし） | (m) 直前見直し（Rev2）で良くなる条件・悪くなる条件：`rev2_study.py`（compare・race_row・collect・summarize・keep_rev1_unless・summary_md）。Rev1・Rev2 の公開の記録から、変えた理由（◎の入れ替わり HONMEI・W/P2/P3 の集合・券面の型 SHAPE・取消・騎手・券だけ ODDS_ONLY）と、1〜3番人気の単勝オッズの最大 \|対数比\|（SMALL <0.25・MID <0.5・LARGE）を出し、反省の rev_audit の払戻と並べる。**MKT50 より前（11/21〜12/12、券面が変わった 56R）は Rev1 と Rev2 の払戻が全レースで同じ**（純収支の差 +400円は点数の違いだけ）＝見直しの効果が出ない設定。**MKT50 の本番（12/13〜14、券面が変わった 12R）：Rev2 で良くなった 5R・悪くなった 2R・同じ 5R、払戻 43,400→56,750円**。◎が入れ替わった 5R は 良4・悪1・+16,920円（12/14 4R・5R・6R・7R が良、12R が −100円）、◎が同じで券が変わった 7R は 良1・悪1・−3,470円（12/14 11R：◎は同じで◎が売れた〔対数比 −0.76〕ことで荒れ度 AKI 30→42、券面の型 SELECT→STANDARD に変わり Rev1 の的中 3,570円を失った）。オッズの動きの大きさ・2歳戦・レースの型では向きが分かれない（LARGE 8R +550円、2歳 4R +870円）。案「◎が入れ替わらないレースは Rev1 の券を残す」の結果既知の参考値（前向きに数えない）：MKT50 の 13R で Rev1 46,600円・Rev2 59,950円・案 63,520円だが、Rev2 と差が出るのは 12/14 11R の 1R だけで、候補には登録しない（run.check10 の判定を変える候補は challengers の設定で表せず、登録には影の Rev2 の記録の拡張が要る）。tests/test_banei_v4_rev2_study.py。券面・指数・本番・Rev2 の判定は不変。次回は (m) を MKT50 のもとで 30R 以上の見直しがたまってから再集計（◎が同じで型だけ変わるレースが 5R 以上で悪化が続けば、影の Rev2 の記録を拡張して候補にする）し、並行して (f) 独立した順位学習へ |
| 2026-12-16 | 2026-12-19（土）（楽天の出馬表一覧：12/19 は帯広の1R の頁があり出馬表の公表待ち、12/18 は該当レースなし。今日の帯広の queue は空＝開催なし） | 12/14 以降に開催が無く元データは同じ（141R）。12/15 の集計のまま：① 本番は的中・順序券の取り逃し（OK）15R・134,880円 ② 圧縮で消えた勝ち筋（COMPRESSION_LOSS）13R・92,320円 ③ 的中したが投資割れ（HIT_BUT_LOSS）13R・61,300円。次点 勝ち馬がW外 42R・53,890円 | 12/15 と同じ（MKT50 のもとで全候補 24R→あと76R で従来の判定。券面の候補 SINGLE_A/B/C・EXACT_2HEAD・EXACT_UNIV_FILL・AXIS2 系の目的別判定〔TICKET〕と SECOND_SPLIT・MKT_PLACE50〔PLACE〕は登録後0R→100R）：① SINGLE_A/B/C・EXACT_2HEAD ② EXACT_UNIV_FILL・POS_NOBACK ③ SINGLE_A/B/C | なし（3つとも狙いどおりの比較中の候補があり、新しい結果が無い。Purple 自動裁定なし） | (n) 昇格制度の反証（seqtest_sim.py、合成データ、下の節）：誤合格の確率（300R までのどこか、候補数 34 で割った今の規則）＝勝ち順位 0.3〜2.3%・PLACE 0.5〜1.0%・券面（TICKET）3.3〜8.5%・資金の安全弁 22〜41%。開催日ブロックの判定（TICKET・安全弁）に registry.SEQUENTIAL（12/16 21:30 登録、合格を厳しくする方向だけ）を入れ、補正後 TICKET 0.8〜2.8%・安全弁 1.0〜4.0%。目的別の公平性は合格の強さの中央値がそろう（0.26〜0.30）一方、券面が早く多く合格する偏り（中央 108R 対 156〜168R）があり、補正で 120R・合格率 0.79（PLACE 0.74・勝ち順位 0.68）に縮んだ。安全弁の前向きの記録は登録後0R。PR #739 の回帰は 12/19 の開催で確認 |
| 2026-12-17 | 2026-12-19（土）（12/16 の楽天の出馬表一覧の確認による。今日の帯広の queue は空＝開催なし。今日の楽天の再確認は読み取りの許可待ちで未取得） | 12/14 以降に開催が無く元データは同じ（141R）。12/15 の集計のまま：① 本番は的中・順序券の取り逃し（OK）15R・134,880円 ② 圧縮で消えた勝ち筋（COMPRESSION_LOSS）13R・92,320円 ③ 的中したが投資割れ（HIT_BUT_LOSS）13R・61,300円。次点 勝ち馬がW外 42R・53,890円 | 12/16 と同じ（MKT50 のもとで全候補 24R→あと76R で従来の判定。TICKET・PLACE の目的別判定は登録後0R→100R）：① SINGLE_A/B/C・EXACT_2HEAD ② EXACT_UNIV_FILL・POS_NOBACK ③ SINGLE_A/B/C | なし（3つとも狙いどおりの比較中の候補があり、新しい結果が無い。(o)(1) の較正で上位差は勝ちを表さないと分かったが、閾値を動かしても較正する先が無いので候補にしない。Purple 自動裁定なし） | (n) の残り（(3) 安全弁の前向きの記録・(4) PR #739 の回帰）は 12/19 の開催の後でないと進まないため、(o) KRSF-BAN の続きを行った（krsf_study.gap_calibration・gap_win_test・forward_by_scenario、下の節）：上位差（1位−2位）ごとの勝ち順位1位の勝率は 0〜2：24%・2〜4：16%・4〜8：23%・8〜：25%（141R、差は勝ちと無関係、並べ替え検定 p＝0.41）。1位の3着内率だけは 37%→56〜64% に上がる。同じレースの1番人気の勝率も 23%。シナリオ分岐（上位4頭の BTA の割れ）の有無で、AXIS2_CLOSE・EXACT_2HEAD・EXACT_UNIV_FILL の前向き 24R はどの層も本番の純収支を上回らない |
| 2026-12-18 | 2026-12-19（土）12R・1R 14:05（楽天の出馬表で確認。第19回帯広 第1日。12/18 は該当レースなし） | 12/14 以降に開催が無く元データは同じ（141R）。12/15 の集計のまま：① 本番は的中・順序券の取り逃し（OK）15R・134,880円 ② 圧縮で消えた勝ち筋（COMPRESSION_LOSS）13R・92,320円 ③ 的中したが投資割れ（HIT_BUT_LOSS）13R・61,300円。次点 勝ち馬がW外 42R・53,890円 | 12/17 と同じ（MKT50 のもとで全候補 24R→あと76R で従来の判定。TICKET・PLACE の目的別判定は登録後0R→100R）：① SINGLE_A/B/C・EXACT_2HEAD ② EXACT_UNIV_FILL・POS_NOBACK ③ SINGLE_A/B/C | なし（案 ADJ_EXACTA〔弱い三連複を隣どうしの馬番の馬単へ、同じ点数〕は NAR の数千Rでは改善したが、141R の参考値で本番を下回った〔凍結券面 308,770→302,880円、MKT50 の再計算 303,590→269,090円〕ので、決まりどおり登録しない。Purple 自動裁定なし） | (p) KSDF-BAN の母数を 141R→6,326R に（ksdf_nar.py・ksdf_adjacent.py、下の節）。定義どおりの判定で再現 4属性、診断のあとに残るのは 2属性：**隣どうしの馬番**（1.13・1.14・1.15 倍）と**前走が同じレース**（1.05・1.07・1.07 倍）。隣の組は配当にも織り込まれきっていない（馬単の回収率 隣あり 74.0% 対 隣なし 57.6%）が、単独で100%は超えない。(n)(3)(4) は 12/19 の開催の後 |
| 2026-12-22 | 2026-12-28（月）（楽天の出馬表一覧：12/23〜27 は該当レースなし、12/28・29・30 に帯広の1R の頁があり出馬表の公表待ち、12/31 は該当レースなし。今日の帯広の queue は空＝開催なし） | 11/21〜12/21 の review（影の候補の中の最高払戻−本番の払戻の合計、取り逃しのあったR）：① 本番は的中・順序券の取り逃し（OK）9R・136,140円（最高は SINGLE_C 5R・SINGLE_B 2R、ほぼ B×WET） ② 的中したが投資割れ（HIT_BUT_LOSS）14R・102,080円（SINGLE_C 8R、8〜9頭・一強が中心） ③ 圧縮で消えた勝ち筋（COMPRESSION_LOSS）11R・97,800円（SBO60・EXACT_UNIV_FILL、2歳 6R・55,000円）。直近の開催（12/19〜21）だけでは HIT_BUT_LOSS 6R・40,780円（全て MID、SINGLE_C 4R）・XDI_FINISHER 2R・37,980円（12/19 9R の PREV 33,350円） | MKT50 のもとで全候補 60R（STRICT）→ 従来の判定まであと 40R（12/28〜30 の 36R の後、その次の開催日の途中）。TICKET の目的別判定（逐次補正つき）は登録後 36R→100R まであと 64R：① SINGLE_A/B/C・EXACT_2HEAD（最高1本除き回収 70.2/65.9/65.0/58.0% 対 本番 82.3%） ② SINGLE_C・SINGLE_B ③ EXACT_UNIV_FILL（76.0%）・SBO60（70.7%）。どれも狙いの型で本番と違う券を出しており、ずれは無い | なし（3つの弱点とも同じ狙いの比較中の候補があり、判断まで 40R。新しい候補を足すと同じ比較を重ねるだけなので作らない。Purple 自動裁定なし） | (n)(3)(4) を 12/19〜21 の 36R で記録（seqtest_sim.money_guard_by_day・split_record_gaps・forward_record、下の節）：安全弁（PREV−本番）の純収支差 12/19 +33,820円・12/20 −6,220円・12/21 −18,600円（計 +9,000円、最高1本除き −24,450円、同額換算 +9,590円）。判定の下側 −55,800円・最高1本除き回収 PREV 57.6% 対 本番 72.6% で戻す条件には遠い。PR #739 の回帰：影の券 2,485行・review 1,260行で roles・second_order・third_order・place_split_metrics の欠け 0・error 0（12/20 の影の券が 23 本なのは 5R の直前見直しが無かったため） |
| 2026-12-23 | 2026-12-28（月）（ばんえい十勝の公式の月間開催日程：12/24〜27 はばんえいの開催なし、12/28・29・30 が開催。楽天の 12/26 の出馬表一覧は該当レースなし。今日の帯広の queue は空＝開催なし） | 12/21 以降に開催が無く元データは同じ。12/22 の集計のまま：① 本番は的中・順序券の取り逃し（OK）9R・136,140円 ② 的中したが投資割れ（HIT_BUT_LOSS）14R・102,080円 ③ 圧縮で消えた勝ち筋（COMPRESSION_LOSS）11R・97,800円 | 12/22 と同じ（MKT50 のもとで全候補 60R→あと 40R、12/28〜30 の 36R の後、その次の開催日の途中。TICKET の目的別判定は 36R→100R まであと 64R）：① SINGLE_A/B/C・EXACT_2HEAD ② SINGLE_C・SINGLE_B ③ EXACT_UNIV_FILL・SBO60。ずれは無い | なし（3つの弱点とも比較中の候補があり、判断まで 40R。順位学習の候補 LTR_RANK も、本番と同じレースで本番を上回らないので登録しない。Purple 自動裁定なし） | (f) 独立した順位学習（ltr_nar.py、下の節）：NAR 公式の帯広 6,326R（学習 2,106・検証 2,108・保留 2,112）。保留期間の勝ち馬の平均順位：発走前の材料だけの独立モデル FUND 3.67（LightGBM の lambdarank でも 3.59）・人気の順 2.93・FUND＋人気 2.96。本番と同じ 68R（11/21〜30）：本番の勝ち順位 3.60・FUND 3.62・人気 2.99。**独立モデルも本番も市場より弱く、両者は同じ程度＝算式・合成より情報の不足**。人気に足して残る情報は勝ち馬の対数尤度で +0.004（ほぼ無い）。来ない馬：専用の NOT3 は FUND の反転より誤除外が多い（下から2頭 14.7% 対 13.4%）、人気の下から2頭は 9.6%（q＝0.81）・本番の勝ち順位の下から2頭は 68R で 18.4%（q＝0.65） |
| 2026-12-24 | 2026-12-28（月）（12/23 に確かめたばんえい十勝の公式の月間開催日程による：12/24〜27 は開催なし、12/28・29・30 が開催。今日の帯広の queue は空＝races 0・meeting なし。楽天の再確認は読み取りの許可待ちで未取得） | 12/21 以降に開催が無く元データは同じ。12/22 の集計のまま：① 本番は的中・順序券の取り逃し（OK）9R・136,140円 ② 的中したが投資割れ（HIT_BUT_LOSS）14R・102,080円 ③ 圧縮で消えた勝ち筋（COMPRESSION_LOSS）11R・97,800円 | 12/23 と同じ（MKT50 のもとで全候補 60R→あと 40R、12/28〜30 の 36R の後、その次の開催日の途中。TICKET の目的別判定は 36R→100R まであと 64R）：① SINGLE_A/B/C・EXACT_2HEAD ② SINGLE_C・SINGLE_B ③ EXACT_UNIV_FILL・SBO60。ずれは無い | なし（3つの弱点とも比較中の候補があり、判断まで 40R。NEP の人気版 NEP_POP_TRIM も、参考値の改善が1レースだけによるので登録しない。Purple 自動裁定なし） | (l) NEP の人気版（nep_study.py、engine.NEP_RULE={'pop_bottom': k}、下の節）：本番（MKT50）の 177R で人気の下から2頭の誤除外率 14.8%（51/345、1着 11・2着 12・3着 28）・q＝0.72。そのうち 157頭が役割を持ち 235頭が本番の券に入っていた。最下位へ移して同じ30点で作り直すと回収 393,270→422,090円（+28,820円）だが、最高1本（11/23 7R +32,020円）を除くと −3,200円、MKT50 後の後半 −20,940円、勝ち馬順位 3.379→3.412・3着∈P3 147→137 で悪化 → **登録しない**。誤除外率：本番の券外 17.4% → 人気の下から2頭 14.8%（q＝0.72）、下から1頭 11.6%（q＝0.88、参考値 −4,510円） |
| 2026-12-25 | 2026-12-28（月）（12/23 に確かめたばんえい十勝の公式の月間開催日程による：12/24〜27 は開催なし、12/28・29・30 が開催。今日の帯広の queue は空＝races 0・meeting なし。楽天の再確認は読み取りの許可待ちで未取得） | 12/21 以降に開催が無く元データは同じ。12/22 の集計のまま：① 本番は的中・順序券の取り逃し（OK）9R・136,140円 ② 的中したが投資割れ（HIT_BUT_LOSS）14R・102,080円 ③ 圧縮で消えた勝ち筋（COMPRESSION_LOSS）11R・97,800円 | 12/24 と同じ（MKT50 のもとで全候補 60R→あと 40R、12/28〜30 の 36R の後、その次の開催日の途中。TICKET の目的別判定は 36R→100R まであと 64R）：① SINGLE_A/B/C・EXACT_2HEAD ② SINGLE_C・SINGLE_B ③ EXACT_UNIV_FILL・SBO60。ずれは無い | **COMP_W_RIDGE**（(g) の結果。弱点①〜③とは別の、勝ち順位の算式の候補）：成分の重みをリッジで推定した係数に固定（bta 0.15・mpa 0.3・brs 0・wda −0.2・front 0.45・jbr 0.4・adf 0・bwl 1.95・cci 1.65・cpu 2.1）。保留 60R（係数の推定に使っていない 12/13〜21）の参考値：勝ち馬順位 3.100→2.817・勝ち馬∈W 47→51・三連複 30→33R・回収 170,620→192,870円（最高1本除き −220円）。全 177R（学習期間を含む）で 3.379→3.249・393,270→444,380円。Purple 自動裁定なし（30R 以上本番と同じ券面の候補なし） | (g) 成分の多重共線性と正則化（comp_study.py、下の節）：VIF は全成分 2 未満（最大 mpa 1.99・bta 1.95）、最大の相関 bta−mpa −0.59・lis−isv 0.55・wda−front 0.53・mpa−brs −0.51＝強い多重共線性は無い。adf は 177R の全馬で 0（定数）。1〜3着の段の PL をリッジ（λ＝10、検証で選択）で推定すると、BSI 部分に対する重みは cci・bwl・cpu が本番（1.0）より大きく、bta・mpa・brs・wda・front・jbr は小さい（wda は負）。保留の対数尤度 リッジ −5.808・本番の TPI −5.995・無情報 −6.429 |
| 2026-12-26 | 2026-12-28（月）（12/23 に確かめたばんえい十勝の公式の月間開催日程による：12/24〜27 は開催なし、12/28・29・30 が開催。今日の帯広の queue は空＝races 0・meeting なし、19時台の発見も races 0。楽天の再確認は読み取りの許可待ちで未取得） | 12/21 以降に開催が無く元データは同じ。12/22 の集計のまま：① 本番は的中・順序券の取り逃し（OK）9R・136,140円 ② 的中したが投資割れ（HIT_BUT_LOSS）14R・102,080円 ③ 圧縮で消えた勝ち筋（COMPRESSION_LOSS）11R・97,800円 | 12/25 と同じ（MKT50 のもとで全候補 60R→あと 40R、12/28〜30 の 36R の後、その次の開催日の途中。TICKET の目的別判定は 36R→100R まであと 64R）：① SINGLE_A/B/C・EXACT_2HEAD ② SINGLE_C・SINGLE_B ③ EXACT_UNIV_FILL・SBO60。ずれは無い。影の候補 33本（MAX_ACTIVE 16 を超えるが、30R 以上本番と同じ券面のままの候補は無く Purple 自動裁定なし） | **BENTER_CL**・**BENTER_CL_RIDGE**（(h) の結果。弱点①〜③とは別の、勝ち順位の人気の混ぜ方の候補。目的は勝ち順位）：BENTER_CL＝効用 0.2×本番の win_score（標準化）＋0.69×log 正規化勝率、保留 60R で勝ち馬順位 3.100→2.867・回収差 −1,140円、全 177R 回収 +19,730円（最高1本除き −2,580円）。BENTER_CL_RIDGE＝COMP_W_RIDGE の点数で 0.32・0.6、保留で勝ち馬順位 2.717・回収差 +74,320円（最高1本除き +50,810円）、全 177R 393,270→544,260円・三連複 79→89R。どちらも 100R で判断（前向きは登録後から） | (h) 市場との統合（benter_study.py、下の節）：177R の条件付きロジット（PL3 を検証で選択）で独自の点数の係数 0.204（標準誤差 0.072）・市場 0.694。保留の勝ち馬の対数尤度 BENTER −1.833・市場だけ −1.846・無情報 −2.258。**人気に足して独自の点数に情報が残る**（12/23 の (f) の NAR の独立モデルでは残らなかった）。市場の係数が 1 未満＝オッズの差をそのまま信じると強すぎる。COMP_W_RIDGE の点数では係数 0.319 と大きく、保留の対数尤度 −1.796 |
| 2026-12-27 | 2026-12-28（月）（楽天の帯広の出馬表一覧で確認：12/27 は該当レースなし、12/28 は 12R・12/29 は 12R・12/30 は 7R、12/31・1/1 は該当レースなし、1/2・1/3 に7R。今日の帯広の queue は races 0・meeting なし） | 12/21 以降に開催が無く元データは同じ。12/22 の集計のまま：① 本番は的中・順序券の取り逃し（OK）9R・136,140円 ② 的中したが投資割れ（HIT_BUT_LOSS）14R・102,080円 ③ 圧縮で消えた勝ち筋（COMPRESSION_LOSS）11R・97,800円 | 12/26 と同じ（MKT50 のもとで全候補 60R→あと 40R、12/28〜30 の 31R の後、その次の開催日の途中。TICKET の目的別判定は 36R→100R まであと 64R）：① SINGLE_A/B/C・EXACT_2HEAD ② SINGLE_C・SINGLE_B ③ EXACT_UNIV_FILL・SBO60。ずれは無い。BENTER_CL・BENTER_CL_RIDGE は 12/28 から前向き 0R→100R。30R 以上本番と同じ券面のままの候補は無く Purple 自動裁定なし | なし（(i) の影の形 EXACT_COND は同じ30点の参考値で回収 393,270→364,400円＝−28,870円（保留 60R −35,080円、最高1本除き −56,240円）と本番より悪く、登録しない。元データが 12/21 から変わらず、他に弱点①〜③を新しく狙う候補の設計も無い） | (i) 条件付き着順の三連単・馬単（exact_cond_study.py、tickets.EXACT_COND、下の節）：同じ点数で三連単の組を条件付き着順（BENTER_CL の係数を段の割引 1・0.85・0.65 で、検証で STAGE 版より良く選択）で選び直すと、三連単の的中 177R で 20→24R・保留 10→11R だが払戻は 177,240→148,370円（人気寄りの組に寄る）。馬単は同じ6点の格子 49R→条件付き 55R（保留 20→22R）。2着・3着の段だけ別の係数（STAGE）は検証で劣り、2着の段の人気の係数は 1着の段より小さい（0.44 対 0.81）＝「2着は人気が効く」は条件付きの段では強まらない |
| 2027-01-01 | 2027-01-02（土）1R 12:45（楽天の帯広の出馬表一覧で確認：1/1 は該当レースなし、1/2 は 12R〔1R 12:45〜12R 19:05〕。今日の帯広の queue は races 0・meeting なし） | 直近3開催日 12/28〜30 の 35R（投資 100,500円・払戻 42,970円）。review の primary は 12/29 9R〜12/30 全R の 16R が P0:FEED_MISSING（Mac のランナー停止でキンタロー・競馬ブック無し、取り逃し 63,560円）で、これはランナーの問題で候補式の弱点ではないため、レースとしての型（chain.first）で並べた：① 三連単の頭（HEAD）3R・31,850円（12/29 3R 2歳・一強 26,490円を COMP_W_RIDGE、12/30 9・10R を SINGLE_C）② 勝ち馬がW外（ROLE_W）9R・30,620円（12/29 11R 重賞・2歳・混戦 24,250円を SBO0）③ 2着馬がP2外（ROLE_P2）5R・26,860円（B級・10頭・混戦が中心） | ① SINGLE_A/B/C・EXACT_2HEAD・EXACT_UNIV_FILL（95R→100R、あと5R）・COMP_W_RIDGE（35R→あと65R）② MKT50_CLOSE・SBO0・TRACKFIT（95R→あと5R）・BENTER_CL・BENTER_CL_RIDGE・COMP_W_RIDGE（35R→あと65R）③ MKT_PLACE50・SECOND_SPLIT（PLACE、95R→あと5R）。ずれは無い。30R 以上本番と同じ券面のままの新しい対象は無く Purple 自動裁定なし | なし（①〜③とも同じ狙いの候補が比較中。(j) の EB は保留で本番相当〔人気つき〕を上回らず、登録しない） | (j) 馬の潜在能力と不確実性（eb_nar.py、下の節）：相対着順の経験ベイズで σ²＝0.095・τ²＝0.0099（半分の重みに有効出走 約9.6回）。保留 2,112R で EB は単純平均より勝ち馬の順位 −0.11（有意）、次走の誤差は出走1〜2回で単純平均 0.409 対 EB 0.321（事前の平均だけ 0.323）＝少ない出走の結果はほぼ情報にならない。独立モデルに (m, log s) を足しても勝ち馬の順位 −0.003（2歳戦 507R で −0.036、区間 −0.081〜+0.014）、人気つきでは −0.007・対数尤度 −0.001＝**2歳戦の弱点に EB は効かない（情報が足りない）**。予測の幅は較正されている（予測の標準偏差 0.32 対 実際の RMSE 0.31〜0.33） |
| 2027-01-01（19時台、2回目） | 2027-01-02（土）1R 12:45（午前の確認のまま。今日の帯広の queue は races 0・meeting なし） | 午前（12:25）の集計のまま（12/30 以降に開催なし） | 午前のまま（あと5R で MKT50 のもとの従来候補の判定） | なし（1日の上限の残りはあるが、①〜③とも同じ狙いの候補が比較中） | (n)(3) 資金の安全弁の前向きの記録を 12/28〜30 まで追記し、正式（FORMAL）と参考（FEED_MISSING）に分けた記録を `seqtest_sim.money_guard_by_day(formality=)` に追加（記録のみ、判定は不変）：登録後 71R で PREV−本番 +26,510円、正式 55R では −6,920円・参考 16R では +33,430円。準備の確認で、**12/29 夕方から Mac のランナーが「Data branch（Mac の永続クローン）」の手順で毎回失敗**していることを確認（~/.km_local_data に 12/29 の地方 output の未反映の変更が残り、checkout -B が止まる）。これが 12/29 9R 以降の FEED_MISSING の直接の原因で、1/2 も GitHub のランナー（キンタロー・競馬ブック・NAR なし）で動く見込み。地方のワークフローなので触れず、Owner に報告 |

2026-12-08（Drive 精読 q-1147、司令部3 非開催日検収）：(1) `tickets.strict_structure` に集合差（set_mismatch・strict_only・compiler_only）を追加。件数一致だけでは同数・異内容を見落とすため（記録のみ）。(2) SECOND_SPLIT のように勝ち順位（win_rank）を変えない候補は、`registry.compare` の勝ち馬順位差が全件0で上側も0になり、今の昇格条件（上側<0）を構造的に満たせない（300R で引退になる）。判定は変えず `winner_rank_invariant` を記録し、improvement_status の昇格条件の欄に「勝ち順位不変（今の条件では昇格できない構造）」と出す。目的別（2・3着の捕捉／券面）の評価区分を設けるかは Owner 判断（OD-BAN-20261208-OBJECTIVE-CLASS）。(3) SECOND_SPLIT の説明「P2/P3 の人数は本番のまま」は P3 の BUY の人数のことで、MONITOR（穴順位6位以内）を含む P3 の旗の数は 105R の参考値で平均 6.27→6.80 頭に増える（engine の role_p3 は BUY を third_rank、MONITOR を hole_rank で決めるため重なりが変わる）。参考値の P3 捕捉増 81→89 の一部は頭数増による。候補は書き換えない（同じ頭数の対照は次の研究）。

2026-12-11（Drive 精読 q-1153、司令部3 非開催日の次開催 SOURCE 準備監査）：Freeze Receipt の指紋の作用域不足（司令部の新規 P0）。(A) `formula_sha` は `formula_ledger.constants()` の列挙分だけを覆い、SECOND_EVAL・SECOND_P3_SAME_COUNT・NEP_RULE・MARKET_W_PLACE・MARKET_W_CLOSE・SINGLE_MODE・SINGLE_BUDGET・FORCE_TRIO_AXIS_STRUCTS 等やコードの変更を見ない → `formula_ledger.build` に `constants_all_sha`（engine・derive・tickets の全大文字定数）・`constants_outside_formula_sha`・`implementation_sha`（engine・derive・tickets・source・challengers のソース）を追加。(B) `input_sha` は card・水分・当該Rの feed だけで NAR 履歴・騎手集計・race_name を見ない → `run.freeze_receipt` に `derived_input_sha`（本番設定で作った `source.build_horses` の出力）と `race_name` を追加。(D) `feeds_present` は日単位 → 当該Rの `feeds_present_race` を R*.json と shadow.json に記録し、`intake` の FEED_ABSENT はそれがある記録ではそちらで判定（古い記録は従来どおり）。いずれも記録のみ：`formula_sha`・`input_sha` の意味、`pair_receipt_reasons`・counts_forward・STRICT・昇格判定・券面・30点上限は不変。旧記録は事後補完しない。テスト tests/test_banei_v4_receipt_scope.py。

## 2026-12-14 元に戻す「資金の安全弁」と、直前見直しの効果の数え直し（ChatGPT 司令部の指摘を確認）
- 昇格前の本番（PREV）は、昇格と同じ条件（勝ち馬の順位の統計的な改善）でしか戻れず、回収で大きく上回っても戻らなかった（指摘どおり）。PREV だけに、開催日ごとの払戻の差を開催日の塊でブートストラップし、片側5%で上回り、最高1本を除いた回収でも上回り、100R・2開催期間・水分帯2つを満たすときに戻す条件（registry.ROLLBACK_MONEY・money_guard）を加えた。昇格の条件（PROMOTE）は変えていない。12/14 時点（MKT50 昇格後24R）は 2開催日・下限 −9,160円 で不成立。
- 直前見直しの累計（Rev1 232,130円 → Rev2 245,480円）の差 13,350円は、すべて 12/14 の分だった（12/13 までの96Rは Rev1 と Rev2 の払戻が全レースで同じ）。MKT50（人気を50%混ぜる）への昇格前は、直前のオッズの動きが順位をほとんど動かさず、見直しが払戻を変えていなかった。Rev2 の効果の研究（開催の無い日の (m)）は 12/13 以降の記録で行い、12/12 以前は「見直しの効果が出ない設定だった期間」として分ける。
- 2026-12-15 追補（ChatGPT 司令部の再検収）：money_guard が払戻の差で比べていたため、点数（投資）が多い候補が純収支で負けていても戻れる合成反例が示された（指摘どおり）。開催日ごとの純収支の差（払戻−投資）に直した。安全弁の登録（12/14 23:50）より後に発走したレース数を races_after_registration として別に数え、制度そのものの前向きの検証と、登録前のレースでの事後の研究を分ける（戻すかどうかの判定は昇格後の全レースで行う）。毎晩くり返して判定することによる偽陽性の増え方（逐次検定）は、開催日が10日を超えたところで改めて調べる。実データ（昇格後24R）：純収支の差 +39,040円、下限 −9,560円、不成立。

## 2026-12-16 司令部3の独立検収への対応（昇格制度の4点・Rev2 研究の期間・Authority 台帳）
- **P0-1 複数の合格候補の選び方**：事実（`step` は勝ち順位の平均差だけで並べていた）。`registry.SELECTION`（12/16 01:00 登録）：資金の安全弁の PREV を最優先 → 合格の強さ（主要評価の境界を越えた幅÷ブートストラップの標準偏差）→ 勝ち順位の平均差。選ばれなかった合格候補は `co_winners` に記録。合成 fixture で確認（勝ち順位 −0.30 の候補より券面で強く合格した候補を選ぶ、PREV は強さに関係なく先）
- **P0-2 PLACE の主要評価**：事実。SECOND_SPLIT は複勝順位（place_order）を変えないため、影の記録で top3_in_place5 が全レース本番と同じ＝PLACE の候補は構造的に昇格できなかった。影の券に役割の集合（W/P2/P3）と2着・3着の列を凍結し（challengers._summary）、`review.place_split_metrics` で 2着∈P2・3着∈P3・頭数・条件付き順位を候補ごとに記録。PLACE の主要評価を頭数で補正した `place_capture_excess`＝(2着∈P2 − |P2|/頭数)+(3着∈P3 − |P3|/頭数) に替えた（12/16 01:00 から数える。目的別の判定の登録から0R の時点の変更）。top3_in_place5 は −0.05 までの悪化しない条件に残す
- **P0-3 欠測と資金の安全弁**：回収率が計算できない比較は合格にしない（目的別・従来とも）。資金の安全弁の判定を登録（12/14 23:50）より後のレースだけにした（登録前の比較は安全弁を作るときに見えていたデータなので参考扱い）。同額換算の差・最高1本を除いた差を併記。実データ（MKT50 期の24R、参考）：純収支差 +39,040円（下限 −9,560円）、同額換算 +41,657円（下限 −9,375円）、**最高1本を除くと +1,150円**＝PREV の優位はほぼ1レースの高配当による。登録後は0R
- **P1-1 Rev2 研究の期間**：事実（日付で MKT50 期間と数えていた、'MKT50' の部分一致で MKT50_CLOSE も含む）。予想に凍結した `evaluation.ruleset_version` → shadow.json の production_version → 日付の順で本番の版ごとに分けるように直した。12/13 10R は shadow に版の記録が無かったが ruleset_version で MKT50 と確定。集計（MKT50 の12R：良5・悪2・同5、+13,450円）は変わらない。12/14 5R（成功）・11R（悪化）を `CONTROLS` として固定
- **P0-4 Authority**：AUTHORITY.md を新設。「自動検査6群」は正確には5つの自動 Gate＋キンタローの有無の6条件。11/24 A と 12/15「2a」は原文の一字一句を台帳に写せていない（所在のみ）
- 未完（次の開催の無い日の作業）：繰り返し評価による偽陽性（毎晩の判定を何度も見ることの補正）のシミュレーション、合格の強さの物差しの妥当性（目的の違う候補を同じ尺度で比べてよいか）の反証

## 2026-12-16 KRSF-BAN（レース構造の認識）の初回調査（ChatGPT 司令部 12/16 朝の指令、結果既知の事後研究・記録のみ）
- **既存資産（第2条）**：実装済み＝KDP 4分類（intel.race_structure、win_score の上位差 4.0、11/26 登録）・AKI・BTA・BRS・CHECK10（Rev2、rev2_study）。影で比較中＝SECOND_SPLIT（PRED-SECOND）・AXIS2・AXIS2_CLOSE（KDP を券面に接続）・EXACT_2HEAD・EXACT_UNIV_FILL・SINGLE_C（KDP で券種配分）・MKT50_CLOSE（KDP で人気の混ぜ方）・NEP_TRIM・KCP_ABLATE_brs/bta_FULL。不採用＝EXACT_BY_W・EXACT_BY_W_FILL・EXACT_UNIV・AXIS2_EXACT_BY_W・FD_MAJORITY。未実装＝Pair-local Third の独立評価・条件付き（ネットワーク）関係のモデル・B0〜B4 の段階別評価（当該レースの障害通過は発走前に無いので、過去走の区間秒（BTA・BRS の材料）からの推定に限られる）
- **8構造と KDP（第3条、krsf_study.py、141R）**：二本柱型＝KDP の TWO（23R 完全一致）、三強寡占型＝THREE（20R 完全一致）、ピラミッド型 41R は ONE 36・TWO 5、放射型 14R は全て ONE。台地型は1R、ダイヤモンド型（役割の数で代理）は0R、ネットワーク型は判定の材料が無く UNKNOWN。シナリオ分岐型（上位4頭の BTA が6以上割れる代理指標）は 60R で全ての KDP 型にまたがる。＝8分類の大半は KDP の言い換えで、新しく識別できるのはシナリオ分岐の代理指標だけ
- **構造の識別力**：勝ち馬が勝ち順位1位だったのは全体 32/141（23%）、KDP の一強（ONE）でも 16/67（24%）。勝ち馬の平均勝ち順位は型によらず 3.6〜4.1。今の win_score の上位差は「本当に抜けているか」を表しておらず、構造の分類の前に点数の差の較正が問題
- **回帰対象（第6条）**：失敗6R はすべて 1〜3着が役割内で、勝ち馬の勝ち順位が 3〜6位（◎以外の W が勝った）。KDP の型はばらばら（MIXED2・THREE2・ONE2）で、共通するのは型ではなく「◎が勝たず券が◎に寄っていた」こと。成功7R は5R で勝ち馬が勝ち順位1位
- **既存候補での救済**：失敗6R で EXACT_2HEAD 11,010円・EXACT_UNIV_FILL 10,090円（本番0）、成功7R では本番 97,450円に対し EXACT_2HEAD 18,430円・EXACT_UNIV_FILL 61,660円。失敗を救う券面は成功で大きく失う。対照は結果で選んだレースなので、ここから規則を作らない（registry の 100R 判定に任せる）
- **方針**：新しい分類や候補は登録しない（重複開発をしない）。次の研究は (1) win_score の差の較正（上位差と「1位が勝つ割合」の関係）、(2) シナリオ分岐の代理指標が券面の保持に効くかを既存の AXIS2_CLOSE・EXACT_2HEAD の前向きの成績で層別して見る、(3) Pair-local Third の独立評価（PR #739 の place_split_metrics で前向きに測り始めた）

## 2026-12-16 KSDF-BAN（自律構造発見）の最初の探索（ChatGPT 司令部 12/16 の KSDF 指令、探索仮説・記録のみ）
- **問い**：1〜3着の組合せに、各馬の強さ（単勝オッズ）だけでは説明できない依存関係があるか（指令 第4条「個体の積だけで表せない依存」）
- **方法**（ksdf_probe.py、定義 12/16 10:30 固定）：各レースで単勝オッズの逆数を強さとする Plackett-Luce で1〜3着を2,000回引き、発走前の組の属性ごとに「2頭とも3着以内」の実数と期待数を比べる。141R を時間順に前半70R（探索）・後半71R（確認）に分ける
- **結果**：どの属性も |z| < 1.6 で、前後半で向きがそろったのは「2頭とも BTA が正」（比 1.16→1.06）・「1番人気と7番人気以下」（1.25→1.09）・積載重量差（≒1.0）だけ。勝ち順位上位3頭どうし・BTA の正負が逆・同じ脚質は前後半で向きが反転。**141R では、オッズの強さの積を超える組の依存は検出できない**（あっても小さい）
- **検出力**：比 1.15 を z=2 で見分けるには、その属性の期待数が約180組要る（今の前後半は各30〜65組）。ばんえいの組の研究は、発走前のオッズ・人気がある NAR の過去成績（Mac の帯広数年分）で母数を数千Rに増やして行うのが次の一歩
- **方針**：新しい候補・指数・モジュールは作らない。ここで向きがそろった2属性は探索仮説として記録するだけ（多重比較のため採用・登録に使わない）

## 2026-12-16 (n) 昇格制度の反証（開催の無い日、司令部3 PR #739 の検収を受けた研究。合成データ・前向きの成績ではない）
- **方法**（runtime/banei_autopilot/seqtest_sim.py）：registry の判定（compare の勝ち順位、objective_eval の TICKET・PLACE、money_guard）を numpy に写し、registry の関数と同じ合否になることをテストで確かめた（tests/test_banei_v4_seqtest.py）。1開催日12R・6開催日で1開催期間・水分帯は開催日ごとに無作為。step は開催日ごとに1回、100R を越えた夜から 300R に達した夜まで17回判定する。払戻は的中30%・配当は裾の重い対数正規。本番と候補は6割のレースで同じ結果。「本当の差が0」＝勝ち順位の差の期待値0・place_capture_excess の差0・純収支の差の期待値0（点数の違う候補は払戻を k 倍して純収支の期待値をそろえる）。1シナリオ 400 回
- **(1) 繰り返し検定の誤合格（300R までのどこかで合格する割合、今の規則、候補数 34 で割る）**：勝ち順位 2.3%（点数の違い 0.3%・高配当1本の混入 0.8%）、PLACE 0.5%（0.5%・1.0%）、**券面 TICKET 3.3%（点数 2,400円 8.5%・高配当混入 7.5%）**、**資金の安全弁 22%（点数の違い 28%・高配当混入 41%）**。候補数で割らない場合（候補1本）は勝ち順位 13%・PLACE 9%・TICKET 20%。最初の判定（100R 付近）1回だけでも TICKET 0.7〜4.8%・安全弁 9〜20% で、名目（TICKET 0.15%・安全弁 5%）を大きく超える＝見る回数の多さだけでなく、**開催日ブロックのブートストラップ（100R で9開催日しか塊が無く、払戻の裾が重い）の下側が甘い**ことが主因。点数を減らした候補は「平時は節約で勝ち、まれな高配当を取り逃す」形で、塊の少ないブートストラップがその負けを見落とす
- **補正（registry.SEQUENTIAL、2026-12-16T21:30 登録、合格を厳しくする方向だけ）**：TICKET の目的別判定と資金の安全弁に、(a) 有意水準を判定の回数 17 で割る、(b) 最高1本（本番・候補の払戻の大きい方が最大のレース）を除いた純収支の差でも下側 > 0、(c) 同額換算の差でも下側 > 0。登録時刻より後に発走したレースを含む判定から当てる。TICKET の目的別判定（12/15 23:00 以降）と安全弁（12/14 23:50 以降）が数えるレースはこの時点で0R なので、結果を見た後で当てる補正ではない。勝ち順位・PLACE は5%を大きく下回るので変えない。昇格条件（PROMOTE）・100R・広がりの条件・30点上限は不変
- **補正後の誤合格**：TICKET 1.8%（点数 2,400円 0.8%・3,600円 0.5%・高配当混入 2.8%・候補1本 5.3%）、安全弁 4.0%（1.0%・1.3%・4.0%）。(a) だけでは安全弁の点数の違いが 13%・高配当混入 7.8% 残り、(b)+(a) でも点数の違いが 8.8% 残った（同額換算の条件 (c) で解消）
- **検出力の代償**：300R で主要評価の z＝4 になる本当の改善の合格率は TICKET 86%→79%（z＝5：95%→87%）
- **(2) 目的別判定の公平性**：同じ程度の本当の改善（300R での主要評価の z をそろえる）で、最初に合格した夜の「合格の強さ」の中央値は 勝ち順位 0.28・PLACE 0.30・TICKET 0.26（z＝4）とほぼそろい、SELECTION の物差しの大きな偏りは見られない。一方、**合格のしやすさと早さに偏り**：今の規則では TICKET 86%・中央 108R（最初の判定）、PLACE 74%・156R、勝ち順位 68%・168R で、券面の候補が早く多く合格する（開催日ブロックの甘さ）。補正後は TICKET 79%・120R に縮んだ。残る差は記録し、これ以上は直さない（勝ち順位は3着内捕捉・回収率の条件が加わるため低い）。注意：補正後の TICKET の強さは厳しくした境界からの幅で、他の目的と境界の厳しさが違う（同じ夜に並んだときは TICKET がやや不利な側）
- **(3) 資金の安全弁の前向きの記録**：登録（12/14 23:50）後のレースは0R（12/14 の12R は登録前、12/15〜18 は開催なし）。参考（登録前を含む MKT50 期の24R・2開催日）：純収支差 +39,040円・同額換算 +41,657円・最高1本除き +1,150円。12/19 から開催ごとに追記する
- **(4) PR #739 の回帰**：影の券の roles・second_order・third_order と review の place_split_metrics は、#739 の後に開催が無いため未確認。12/19 の開催の後の開催の無い日（または反省会）で、全レース・全候補の欠けの数を数える
- **次にやること**：(n)(3)(4) を 12/19 以降の開催ごとに続け、終わったら (o) へ。逐次補正の見直しは、開催日が 25 日を超えて塊の数が増えたところで、同じシミュレーションを実データの払戻の分布で回し直して行う（補正を緩める変更は新しい登録時刻つきで、合成データで5%以内を確かめてから）

| 判定 | 今の規則（シナリオ：差0／点数2,400円／高配当混入） | 補正後（registry.SEQUENTIAL） |
|---|---|---|
| 勝ち順位（候補数で割る） | 2.3%／0.3%／0.8% | 変えない |
| PLACE | 0.5%／0.5%／1.0% | 変えない |
| TICKET | 3.3%／8.5%／7.5% | 1.8%／0.8%／2.8% |
| 資金の安全弁（PREV） | 22%／28%／41% | 4.0%／1.0%／4.0% |


## 2026-12-17 (o) KRSF-BAN の続き（開催の無い日。結果既知の事後研究・記録のみ。前向きの比較・昇格には数えない）
- (n) の残り（(3) 資金の安全弁の前向きの記録、(4) PR #739 の回帰）は 12/14 以降に開催が無く数えるレースが0R のため、12/19 の開催の後に続ける。今日は (o) を進めた
- **(1) win_score の上位差の較正**（krsf_study.gap_calibration・gap_win_test、定義 12/17 19:40 固定、幅は KDP の閾値 4.0 を境に 0〜2・2〜4・4〜8・8〜、141R）：

| 上位差 | 幅 | R | 勝ち順位1位が勝つ | 1位が3着内 | 上位2頭とも3着内 | 上位3頭＝1〜3着 | 同じレースの1番人気が勝つ |
|---|---|---|---|---|---|---|---|
| 1位−2位 | 0〜2 | 49 | 12（24%） | 37% | 6（12%） | 3 | 29% |
| 1位−2位 | 2〜4 | 25 | 4（16%） | 64% | 3（12%） | 1 | 16% |
| 1位−2位 | 4〜8 | 43 | 10（23%） | 56% | 8（19%） | 2 | 23% |
| 1位−2位 | 8〜 | 24 | 6（25%） | 62% | 6（25%） | 2 | 21% |
| 2位−3位 | 0〜2 | 57 | 10（18%） | 46% | 7（12%） | 2 | 16% |
| 2位−3位 | 4〜8 | 29 | 7（24%） | 59% | 7（24%） | 3 | 28% |
| 2位−3位 | 8〜 | 13 | 4（31%） | 77% | 4（31%） | 3 | 31% |

  - 勝ち順位1位の勝率は上位差によらず 16〜25%（1位が勝ったレースと負けたレースの 1位−2位 の差の平均の差 0.21、並べ替え検定の片側 p＝0.41）。**KDP の閾値 4.0 は「1位が勝つ力の差」を表していない**。差が 2 以上なら1位の3着内率が 37%→56〜64% に上がり、2位−3位の差が大きいと上位2頭がそろって3着内に来やすい（12%→24〜31%）＝上位差は「上位が3着内に残るか」には弱く効くが「誰が勝つか」には効かない
  - 市場の基準：同じレースの1番人気の勝率も全体 23%（上位差の幅によらず 16〜29%）。ばんえいの1着は人気でも本命でも2割強しか当たらず、勝ちの較正の余地は小さい。閾値を動かしても較正する先が無いので、新しい候補は登録しない（KDP を使う AXIS2_CLOSE・MKT50_CLOSE・SINGLE_C の判定は registry の 100R に任せる）
  - 示唆（次の研究）：上位差は1着ではなく3着内の構造として使う方が筋がよい。(k) の 2・3着の独立評価で、2位−3位・3位−4位の差を条件にした P2/P3 の頭数の調整を参考値で確かめる
- **(2) シナリオ分岐の代理指標（上位4頭の BTA が 6 以上割れる）ごとの既存候補の前向きの成績**（krsf_study.forward_by_scenario、registry._pairs・counts_forward と同じ数え方で登録 12/12 20:13 より後の 24R だけ）：

| 候補 | 上位4頭の BTA | R | 券が本番と違う | 本番 純収支 | 候補 純収支 | 三連複的中 本番→候補 |
|---|---|---|---|---|---|---|
| AXIS2_CLOSE | 割れる | 13 | 2 | −27,490円 | −27,890円 | 4→4 |
| AXIS2_CLOSE | 割れない | 11 | 8 | +39,930円 | +19,030円 | 6→7 |
| EXACT_2HEAD | 割れる | 13 | 12 | −27,490円 | −30,490円 | 4→5 |
| EXACT_2HEAD | 割れない | 11 | 11 | +39,930円 | +1,400円 | 6→9 |
| EXACT_UNIV_FILL | 割れる | 13 | 13 | −27,490円 | −30,490円 | 4→5 |
| EXACT_UNIV_FILL | 割れない | 11 | 11 | +39,930円 | +33,850円 | 6→7 |

  - 本番は BTA が割れるレースで負け、割れないレースで勝っている（24R のみ）。3候補とも、どちらの層でも本番の純収支を上回らない。AXIS2_CLOSE は割れるレースの多くが一強（本番のまま）で、券が違ったのは 2R だけ。母数が小さく層の比較に意味はまだ無い。開催ごとに追記し、各層 30R を超えたら改めて見る
- **(3) 回帰対象**（krsf_study.CONTROLS、上の上位差と並べた）：失敗6R の 1位−2位 の差は 1.11・3.36・11.62・3.91・2.23・5.40、成功7R は 2.20・0.79・3.55・1.38・15.27・1.81・12.24、CHECK10 悪化 4.62。失敗にも成功にも差の大きいレース・小さいレースがあり、上位差では分けられない。対照は結果で選んだレースなので規則にしない
- **次にやること**：12/19 の開催の後の開催の無い日に (n)(3)(4) を行い、(o)(2) の層別を追記する。(o) の残りは無し（(1) の示唆は (k) で扱う）。その後 (p)（NAR の過去成績での組の依存）へ

## 2026-12-18 (p) KSDF-BAN の続き：NAR 公式の過去成績で組の依存を調べる（開催の無い日。結果既知の事後研究・記録のみ）
- **元データ**：Owner が置いた NAR 公式の月次 ZIP（非公開リポジトリの nar_official、2023-01〜2026-11、SHA256SUMS と全て一致）。Mac のフォルダの許可が無くても読めるので、(f)(g)(j) の研究もこれで進められる。帯広 6,912R のうち、助走（2023-01〜03）・2026-11-21 以降（141R の探索で使った期間）・同着などを除く **6,326R**（探索 2,106・確認 2,108・保留 2,112、開催日の境目で時間順に3等分）。オッズは無いので強さは人気から出した
- **定義は集計の前に固定**（コミット 331356d、19:24）：対称な組の属性 11・方向つき 4＝15検定。基準 B0＝人気だけの Plackett-Luce、B1＝人気＋その馬だけの属性（重量・乗り替わり・牝・枠・前走着順・初出走・休み明け）＋2・3着の段の割引（探索期間だけで推定、λ2＝0.85・λ3＝0.65）。判定は B1：探索で向きを決め、確認で BH（FDR 5%）、通ったものだけ保留で片側 5%÷本数

| 組の属性（B1、比と z） | 探索 | 確認 | 保留 | 定義どおりの判定 | 期間ごとに基準を推定し直す診断（事後） |
|---|---|---|---|---|---|
| 隣どうしの馬番 | 1.126（+6.3） | 1.139（+6.8） | 1.151（+7.3） | 再現 | 残る（1.13・1.14・1.15） |
| 前走が同じレース | 1.054（+2.5） | 1.071（+3.3） | 1.068（+3.1） | 再現 | 残る（1.05・1.08・1.09） |
| 1番人気と7番人気以下 | 0.886（−2.7） | 0.878（−3.0） | 0.897（−2.5） | 再現 | B0 では逆向き（1.05〜1.08）＝割引の入れ方しだいで、依存とは言えない |
| 2頭とも軽量 | 1.019（+1.0） | 1.059（+2.9） | 1.110（+5.3） | 再現 | 消える（1.02・1.02・1.04）＝軽い馬ひとりずつの効き方の年ごとの変化 |
| 2頭とも3番人気以内 | 1.054（+2.3） | 1.078（+3.4） | 1.020（+0.9） | 保留で不通過 | − |
| 重量差20以上・同じ重量・同じ厩舎・馬主・父・2頭とも乗り替わり、方向つき4属性 | − | − | − | 確認で不通過 | − |

- **方向つき（着順の非対称）は4属性とも再現しない**（重い→軽い・1番人気→人気薄・内→外の隣・継続騎乗→乗り替わり）。同じ父は確認だけ 1.20（z＋3.3）で、探索・保留では出ない
- **隣どうしの中身（事後の診断）**：1着−2着が隣 1.26 倍（z＋11）・2着−3着 1.13 倍（＋5.5）・1着−3着 1.02 倍（＋0.9）。馬番の差が2以上では期待並みか下回る。DRY 1.12・MID 1.15・WET 1.16 と水分によらない。馬番ひとつずつの3着内は期待の 0.94〜1.06 倍で、同じ日のレースの間で内外の有利が続く傾向も無い（隣のレースとの積の z ＋0.8・＋0.8・−1.6）＝その日の走路の偏りでは説明できない。競り合い・障害での並びなど、そのレースだけの要因と考えるのが自然だが、原因は確かめられていない（UNKNOWN）
- **配当に織り込まれているか**（ksdf_adjacent.payout_study、組を全部買ったときの回収率）：

| 券種（6,326R） | 隣あり | 隣なし | 人気6位以内だけ 隣あり | 同 隣なし |
|---|---|---|---|---|
| 馬複 | 74.0% | 58.3% | 87.3% | 68.4% |
| 馬単 | 74.0% | 57.6% | 87.4% | 67.5% |
| 三連複 | 60.6% | 47.8% | 75.1% | 62.5% |
| 三連単 | 70.5% | 52.9% | 85.9% | 64.3% |

  - 3期間のすべて・4券種のすべてで隣ありが上。市場は織り込みきっていない。ただし**どれも100%に届かない**＝損を減らす材料であって、単独で勝てる買い方ではない。保留期間の人気6位以内の馬単 95.7%・三連単 98.8% は3期間で一番良い値で、期待値として読まない
- **券面への変換**（点数は同じ、人気順を順位の代わりにした本番の型での計算）：探索期間で3案を比べた。(1) 三連複・三連単の中で隣の組へ入れ替え＝STANDARD はほぼ同じ・UPSET-GUARD は悪化 (2) 三連単だけ＝同じく型で向きが割れる (3) 弱い三連複（支える三連単ごと）を外して隣どうしの馬単（W→P2、最大6点）へ＝両方の型で改善。(3) だけを確認・保留で1回検証

| 型・期間 | 本番の型 → 入れ替え後 | 純収支の差（90%区間） | 対照（隣を見ず順位順の馬単へ） |
|---|---|---|---|
| STANDARD 確認 | 72.1%→74.7% | ＋148,120円（−15,097〜＋298,553） | 74.0% |
| STANDARD 保留 | 72.7%→76.0% | ＋184,070円（＋20,706〜＋335,511） | 74.4% |
| UPSET-GUARD 確認 | 68.6%→72.1% | ＋219,750円（＋90,495〜＋351,852） | 72.2% |
| UPSET-GUARD 保留 | 67.5%→73.1% | ＋353,060円（＋232,499〜＋472,459） | 72.3% |

  - 改善の一部は「弱い三連複を馬単に替える」こと自体の効果で（対照も改善する）、隣の条件の上乗せは −0.1〜＋1.6 ポイント。馬単の点だけの回収率は隣 85〜88%・対照 75〜79%
- **候補 ADJ_EXACTA は登録しない**：141R の参考値（本番の凍結券面に当てる）で 308,770→302,880円（12/13 10R の −31,340円が最大）、MKT50 で再計算した券面では 303,590→269,090円。「同じ30点で本番より良い参考値が出たときだけ」の決まりに届かない。本番のレースでの隣の組は実数95・期待90.7（1.05 倍、z＋0.6）で、母数が小さく NAR の 1.14 倍とも 1.0 倍とも矛盾しない
- **前向きの記録**：隣どうしの馬番の実数/期待数と、K＝6 に固定した入れ替えの収支を、12/19 以降の本番のレースで数える（`python3 runtime/banei_autopilot/ksdf_adjacent.py output_ban`、production_study の since＝2026-12-19。12/18 時点 0R）。登録した影の候補ではないので、昇格の判定には数えない。「前走が同じレース」は公開の記録に前走のレースが無いため、NAR の月次 ZIP が足されたときに数える
- **次にやること**：(1) 開催ごとに上の前向きの記録を追記 (2) 隣の条件を使わない「弱い三連複→馬単」の効果は比較中の SINGLE_A/B/C と重なるので、その結果を先に見る (3) NAR のデータで (f) 独立した順位学習へ（同じ期間の分割を使い、保留期間は隣の組の検証で一度見ていることを明記する）。教師なしのレースの分け方は、基準より良くなる見込みが無ければ行わない

## 2026-12-22 (n) の続き：資金の安全弁の前向きの記録と PR #739 の回帰（開催の無い日。前向きの記録・判定には使わない）
- **方法**：`seqtest_sim.forward_record(output_ban, 日付)`。安全弁は登録（12/14 23:50）より後に発走したレースだけを開催日ごとに足す（`money_guard_by_day`、合計は registry.money_guard と一致することをテストで確認）。回帰は R*.shadow.json・R*.rev2.shadow.json の全候補の行と review の shadow 行の欠けを数える（`split_record_gaps`）
- **(3) 資金の安全弁（PREV−本番）**：

| 開催日 | R | 純収支差 | 同額換算差 | 最高1本 | 最高1本を除いた差 |
|---|---|---|---|---|---|
| 2026-12-19 | 12 | +33,820円 | +35,069円 | 9R（払戻 40,580円） | +370円 |
| 2026-12-20 | 12 | −6,220円 | −6,156円 | 2R（5,000円） | −6,220円 |
| 2026-12-21 | 12 | −18,600円 | −19,324円 | 5R（16,560円） | −18,500円 |
| 計 | 36 | +9,000円 | +9,590円 | — | −24,450円（36R の最高1本＝12/19 9R を除く） |

  registry.money_guard（逐次補正つき、alpha 0.05/17）：下側 −55,800円・同額換算の下側 −57,971円・最高1本除き回収 PREV 57.6% 対 本番 72.6%・1開催期間（0419）・100R 未満。戻す条件のどれにも届いていない。登録前を含む MKT50 期の 60R では +48,040円・最高1本除き +14,590円（参考）。12/19 の +33,820円はほぼ 9R の三連単1本（RED-2 で REBUT 済み）
- **(4) PR #739 の回帰**：12/19 影の券 840行（24本×35候補）・12/20 805行（23本、5R の Rev2 なし）・12/21 840行、review 各 420行（12R×35候補）。roles・second_order・third_order・place_split_metrics（2着∈P2・3着∈P3・頭数・条件付き順位・place_capture_excess）の欠け 0、error 0。直す原因なし
- **(n) の状態**：(1)(2) は 12/16 に完了、(4) は今回で完了（今後は反省会の記録で見る）。(3) は判定に達するまで開催の無い日ごとに表へ追記する。次の開催の無い日は (3) の追記と、(k) 2着・3着の独立評価（SECOND_SPLIT の前向き 60R の place_split を含む）へ進む

## 2026-12-23 (f) 独立した順位学習（LTR-BAN）：NAR 公式の過去成績で、発走前の材料だけの順位モデル（開催の無い日。結果既知の事後研究・記録のみ。前向きの比較・昇格には数えない）
- **元データと分割**：非公開リポジトリ nar_official の月次 ZIP（帯広、2023-01〜2026-11）。(p) と同じ 2023-04-01〜2026-11-20 の 6,326R を開催日の境目で時間順に3等分（学習 2,106・検証 2,108・保留 2,112）。正則化は検証で1回だけ選び（勝ち馬の対数尤度。3案とも差はごく小さく 0.3）、学習＋検証で推定し直して保留で1回だけ評価した。保留期間は (p) の隣の組の検証で一度見ている（順位学習としては初めて）。2026-11-21〜30 の 71R（うち本番の記録と馬番がそろう 68R）は本番の記録と並べる比較に使う
- **定義は集計の前に固定**（ltr_nar.DEFINED_AT 19:55）：特徴量 22（負担重量の最重量との差・前走からの増減、馬体重の差・増減、2歳・牝・馬番、出走数・初出走、前走の着順・直近5走・直近10走の3着内率・通算勝率〔縮小〕、前走・直近3走の勝ち馬とのタイム差、間隔・休み明け、騎手・調教師の直近365日の3着内率〔縮小〕、乗り替わり、水分×重量・水分×馬体重）。前走などはそのレースの日より厳密に前の日の結果だけ。人気・タイム・着差などそのレースの結果・発走後の値は入れない。モデルは 1〜3着の段の Plackett-Luce（リッジ、numpy だけ）。人気だけの PL（POPPL）は結果を見た後に足した対照で、事後の診断と明記する

| 保留 2,112R | 勝ち馬の平均順位 | 1位が勝つ | 勝ち馬が上位3頭 | 1〜3着のうち上位5頭 | 1着を除いた上位4頭に2着 | 下から2頭の誤除外（q） |
|---|---|---|---|---|---|---|
| 人気の順（POP） | 2.93 | 35.6% | 67.8% | 2.34 | 75.6% | 9.6%（0.81） |
| 独立モデル（FUND） | 3.67 | 25.2% | 55.5% | 2.11 | 67.3% | 13.4%（0.74） |
| FUND＋人気（MKT） | 2.96 | 35.4% | 67.4% | 2.34 | 75.9% | 9.5%（0.81） |
| 来ないモデル（NOT3） | 3.77 | 22.7% | 53.5% | 2.08 | 66.1% | 14.7%（0.72） |

- **差の区間（レース単位のブートストラップ 90%）**：FUND−POP の勝ち馬の順位 +0.74（+0.66〜+0.82）、MKT−POP +0.02（+0.01〜+0.04、人気だけより僅かに悪い）、MKT−POP の上位5頭の捕捉 −0.00（−0.01〜+0.01）、NOT3−FUND の下から2頭の誤除外 +0.026頭（+0.012〜+0.038）
- **勝ち馬の対数尤度（保留、事後の診断）**：FUND −2.052・人気だけの PL −1.863・MKT −1.860。独立モデルは無作為（約 −2.25）より情報があるが市場に遠く、**市場に足して残る独自の情報は +0.004（ほぼ無い）**
- **非線形でも同じ**（事後の診断、リポジトリには入れない）：LightGBM の lambdarank（葉の数を検証で選ぶ）で FUND の材料だけ 3.59・人気つき 2.94。線形より僅かに良いだけで、結論は変わらない
- **本番と同じレース（11/21〜30 の 68R、MKT50 より前の本番＝内部の指数だけ）**：

| 68R | 勝ち馬の平均順位 | 1位が勝つ | 1〜3着のうち上位5頭 | 1着を除いた上位4頭に2着 | 下から2頭の誤除外（q） |
|---|---|---|---|---|---|
| 本番の勝ち順位 | 3.60 | 18R | 2.02 | 39R | 18.4%（0.65） |
| 本番の複勝順位 | 3.57 | 15R | 2.10 | 40R | 18.4%（0.65） |
| 人気の順 | 2.99 | 24R | 2.27 | 50R | 8.8%（0.82） |
| 独立モデル（FUND） | 3.62 | 19R | 1.97 | 41R | 21.3%（0.59） |
| FUND＋人気（MKT） | 3.01 | 24R | 2.22 | 49R | 9.6%（0.81） |

- **切り分け**：独立モデル（公開の公式成績だけ）と本番の指数（キンタロー・競馬ブック・水分ボンバーを使う）は同じ程度で、どちらも市場の人気より勝ち馬の順位で約 0.6 位悪い。**「独立モデルも本番も弱い」＝算式・合成の問題より、発走前の材料の情報が市場に届いていない（情報の不足）**。12/20 の市場人気との比較（本番の内部評価は単独では市場より弱く、足して残る情報は小さい）と同じ向きで、今の本番が勝ち順位に人気を 50% 混ぜている形（MKT50）とも合う
- **来ない馬（(l) との関係）**：3着以内に来ないことを専用に学習した NOT3 は、正方向の FUND の反転より誤除外が多い（保留で有意）＝(l) の「反転しただけのものは独立の予測と呼ばない」の裏返しで、このデータでは独立の「来ない」予測は反転を上回らない。人気の下から2頭は誤除外 9.6%・q＝0.81（保留）、8.8%・q＝0.82（本番の 68R）で、(l) の目安 15% 未満を満たす。本番の勝ち順位の下から2頭（18.4%）より少ない
- **候補 LTR_RANK は登録しない**：本番と同じ 68R で勝ち馬の順位 3.62 対 3.60（本番を上回らない）。MKT も人気の順と同じで、MKT50 の本番を上回る見込みが無い。モデルの指紋（特徴量・学習期間・標準化と係数）は `python3 runtime/banei_autopilot/ltr_nar.py <nar_official> output_ban` の fingerprint で再現できる（学習し直さない。使うときは新しい候補として登録）
- **次にやること**：(1) 人気の下から2頭を外す（NEP の人気版）が本番の券面で何点・どの役割に当たっていたかを、公開の記録 177R で数える（(l) の続き。同じ30点で空いた点を W/P2/P3 に回したときの参考値が本番より良ければ NEP_POP_TRIM として登録を検討） (2) (g) 成分の多重共線性と正則化（本番の記録の成分で VIF とリッジ） (3) (h) は本番の記録が 177R になったので、12/28〜30 の後に条件付きロジットで MKT50 と比べる


## 2026-12-24 (l) の続き：NEP の人気版（人気の下から k 頭を外す）を本番の券面で数える（開催の無い日。結果既知の事後研究・記録のみ。前向きの比較・昇格には数えない）
- **方法**：`python3 runtime/banei_autopilot/nep_study.py output_ban`。公開の凍結済み記録 177R（11/21〜12/21、直前見直しが効いたレースは Rev2 の券面）を本番の設定（MKT50）で計算し直す。外す馬は `engine.nep_pop_bottom`（全頭の人気がそろい、頭数が k+3 以上のときだけ。k 頭目の境目に同じ人気が並ぶときは外さない）。影の設定 `NEP_RULE={'pop_bottom': k}` はその馬を勝ち・複勝・穴の順位の最下位へ移し、役割の人数・30点上限は本番と同じ（本番は None のまま）。人気は発走前の値（凍結時の pop）
- **(1) 外した馬の着順と本番での扱い**：

| 外す規則 | R | 外す頭数 | 3着以内（1着・2着・3着） | 誤除外率 | q（全頭4着以下のR） | 役割を持っていた | 本番の券に入っていた |
|---|---|---|---|---|---|---|---|
| 人気の下から1頭 | 172 | 172 | 20（5・4・11） | 11.6% | 0.88 | 68 | 105 |
| 人気の下から2頭 | 175 | 345 | 51（11・12・28） | 14.8% | 0.72 | 157 | 235 |
| 人気の下から3頭 | 175 | 519 | 84（16・23・45） | 16.2% | 0.55 | 257 | 370 |

  12/08 の本番の券外の誤除外率 17.4% より低いが、NAR の保留（12/23 の (f)：下から2頭 9.6%・q＝0.81）よりかなり高い（本番の記録の 177R は人気薄の3着が多い）。下から3頭は目安 15% を超える
- **(2) 同じ30点で作り直した参考値（本番 MKT50 対 候補）**：

| 177R | 勝ち馬の平均順位 | 勝ち馬∈W | 2着∈P2 | 3着∈P3 | 三連複的中 | 三連単的中 | 回収（投資 約 506,000円） | 最高1本を除いた差 | 前半／後半（開催日） | 開催日単位のブートストラップ 90% |
|---|---|---|---|---|---|---|---|---|---|---|
| 本番 | 3.379 | 130 | 140 | 147 | 79 | 20 | 393,270円 | — | — | — |
| 下から1頭 | 3.384 | 131 | 142 | 141 | 81 | 19 | 388,760円（−4,510） | −10,440円 | +1,020／−5,530 | −33,070〜+21,470 |
| 下から2頭 | 3.412 | 130 | 145 | 137 | 83 | 21 | 422,090円（+28,820） | −3,200円 | +49,760／−20,940 | −51,380〜+110,350 |

- **判断**：下から2頭の +28,820円は 11/23 7R の1本（+32,020円）でほぼ全部で、それを除くと −3,200円、MKT50 昇格後の後半は −20,940円（12/13 10R −31,340円）。払戻が変わったのは 11R だけ（増 8・減 3）。勝ち馬順位（+0.033）と 3着∈P3（−10）は悪化し、2着∈P2（+5）だけ良い。「外す頭数だけが多く正解を失う規則」に近く、同じ30点で本番より回収が良いとは言えないので、**NEP_POP_TRIM は登録しない**。下から1頭も参考値が本番を下回るので登録しない
- **分かったこと**：本番（MKT50）では人気の下から2頭のうち 157頭（45%）がまだ役割を持ち、235頭（68%）が券に入っている。そこから3着以内に来るのは 51頭で、外すと P3 の捕捉が落ちる（3着の 28頭）。人気薄の馬の券を減らす余地はあるが、空いた点を上位に回しても回収が上がる証拠は無い。2着∈P2 の +5 は (k) の 2着の識別の弱さ（P2 が複勝順位から作られる）と同じ向き
- **次にやること**：(g) 成分の多重共線性と正則化（本番の記録の成分で VIF とリッジ）。(h) は 12/28〜30 の後（本番の記録が 213R になったら）条件付きロジットで MKT50 と比べる。(n)(3) の安全弁の表は 12/28〜30 の後に追記する

## 2026-12-25 (g) 成分の多重共線性と正則化（開催の無い日。結果既知の事後研究。候補 COMP_W_RIDGE を登録、前向きは登録後から）
- **方法**（runtime/banei_autopilot/comp_study.py、定義 2026-12-25 19:20 台に固定。初版の 19:40 は書き誤り）：公開の凍結済み記録 177R（11/21〜12/21、直前見直しが効いたレースは Rev2）の行の TPI の各項（bta・mpa・brs・wda・front_bonus・jbr・adf・bwl・cci・cpu）と BSI 部分（tpi − 項の和。公開記録に bsi が無いので差で出す。値は出力しない）。None は 0、TPI の無い馬はレース平均（engine と同じ中立）。相関・VIF はレース内で平均を引いてプール（1,692頭）。推定は 1〜3着の段の Plackett-Luce（段の割引 0.85・0.65 は ltr_nar と同じ）のリッジ。開催日の境目で時間順に3等分（学習 57R：11/21〜29・検証 60R：11/30〜12/12・保留 60R：12/13〜21）、λ は検証の対数尤度で1回だけ選び（0.1・1・10・100 → 10）、学習＋検証で推定し直して保留で1回だけ評価した
- **(1) 多重共線性**：VIF bsi 1.37・bta 1.95・mpa 1.99・brs 1.44・wda 1.42・front 1.49・jbr 1.04・bwl 1.01・cci 1.10・cpu 1.04（参考 lis 1.45・isv 1.63）。相関の上位は bta−mpa −0.59・lis−isv 0.55・wda−front 0.53・mpa−brs −0.51・bsi−bta 0.38。**正則化が要るほどの多重共線性は無い**（11/28 の KIEP で見た wda と front_bonus の重複 0.60 は 0.53 で残る）。adf は 177R の全馬で 0（成分として効いていない。原因は (e) の続きで、凍結の行に入る前に 0 になっているかを確かめる）
- **(2) 係数（標準化、BSI 部分＝0.527）と COMP_W の物差しへの換算（BSI 部分の生の係数を 1 とした比、0.05 刻み）**：bta 0.15・mpa 0.3・brs 0・wda −0.2・front 0.45・jbr 0.4・adf 0・bwl 1.95・cci 1.65・cpu 2.1（本番は全て 1.0）。経路の注意（registry.KCP_DIRECT_SCORE）：この重みは TPI の経路だけ。勝ち点数への直接の経路 SCORE['win_bta']・['win_brs']（各 0.5）は残しているので、bta・brs の勝ち点数での実効の重みは 0.65・0.5
- **(3) 保留 60R（12/13〜21、係数の推定に使っていない）**：

| 保留 60R | 勝ち馬の平均順位 | 上位5頭の3着内 | 勝ち馬∈W | 2着∈P2 | 3着∈P3 | 三連複的中 | 回収（投資） |
|---|---|---|---|---|---|---|---|
| 本番の TPI（人気を混ぜる前） | 3.667 | 2.017 | — | — | — | — | — |
| リッジ（人気を混ぜる前） | 3.033 | 2.233 | — | — | — | — | — |
| 本番 MKT50 | 3.100 | 2.233 | 47 | 51 | 51 | 30 | 170,620円（172,000円） |
| 本番 MKT50＋COMP_W_RIDGE | 2.817 | — | 51 | 52 | 52 | 33 | 192,870円（172,100円） |

  保留の対数尤度（1レースあたり）：リッジ −5.808・本番の TPI −5.995・無情報 −6.429。回収の差 +22,250円は 12/20 の 1本でほぼ全部で、最高1本を除くと −220円（増 7R・減 4R）。**勝ち順位の改善は保留でも出たが、回収の改善は1本に頼る**
- **全 177R（学習・検証期間を含む＝結果既知）**：勝ち馬順位 3.379→3.249、勝ち馬∈W 130→136、2着∈P2 140→147、3着∈P3 147→151、三連複 79→87R、三連単 20→24R、回収 393,270→444,380円（+51,110円、最高1本除き +28,640円、前半 +23,280・後半 +27,830円、開催日ブートストラップ 90% −16,950〜+126,170円）。同額群 85R は −7,430円、券種の配分が変わった 92R で +58,540円
- **判断**：「良ければ係数を固定した影の候補として登録」に当たるので **COMP_W_RIDGE を登録**（queue、係数は登録後に推定し直さない。推定し直すときは新しい候補）。目的は勝ち順位（WINNER_RANK）で、MKT50 の上に重ねて同じ30点・毎レースで比べる。参考値は前向きの比較・昇格に数えない。保留の回収は最高1本を除くと差が無いので、昇格の判断は前向き 100R の勝ち順位・3着内捕捉・回収の条件に任せる
- **分かったこと**：本番の TPI は人気を混ぜる前の単独で勝ち順位 3.67（保留）と弱いが、同じ材料の重みを付け直すだけで 3.03 と、人気（MKT50）並みになった。12/23 の (f) の「独立モデルも本番も市場より弱い＝情報の不足」に加えて、**本番の材料の合成（全成分 1.0）にも改善の余地がある**（cci・bwl・cpu のような否定・肯定の信号が過小、障害・位置取りの項が過大）。母数 117R での推定なので係数の幅は大きい
- **次にやること**：(h) 市場との統合（12/28〜30 の後、本番の記録 213R で条件付きロジット）。その中で COMP_W_RIDGE の点数と log オッズの2変数も並べる。(n)(3) の安全弁の表は 12/28〜30 の後に追記。adf が全馬 0 の原因は (e) の続きとして確かめる

## 2026-12-26 (h) 市場との統合（Benter 型）：独自の点数と単勝オッズの条件付きロジット（開催の無い日。結果既知の事後研究。候補 BENTER_CL・BENTER_CL_RIDGE を登録、前向きは登録後から）
- **方法**（runtime/banei_autopilot/benter_study.py、定義 2026-12-26 19:20 固定）：公開の凍結済み記録 177R（11/21〜12/21、直前見直しが効いたレースは Rev2）の発走前の単勝オッズと、本番の設定で計算し直した win_score（人気を混ぜる前）。own＝レース内で標準化した win_score、mkt＝log(1/オッズを全馬で正規化した勝率)。全馬にオッズのある 177R すべてが対象。分割は comp_study と同じ開催日の境目の時間順3等分（学習 57R：11/21〜29・検証 60R：11/30〜12/12・保留 60R：12/13〜21）。勝ち馬だけの条件付きロジット（CL1、Benter 1994 の第2段）と1〜3着の段（PL3、割引 0.85・0.65）を検証の勝ち馬の対数尤度で1回だけ選び（CL1 −2.033・PL3 −2.020 → PL3）、学習＋検証で推定し直して保留で1回だけ評価した。確率・EV は出さず、効用は順位にだけ使う
- **版**：PROD（本番の win_score）と RIDGE（COMP_W_RIDGE の重みの win_score。12/25 の「次にやること」で予定していた比較。計算に足したのは PROD の保留の結果を見た後の 19:24）。保留の結果でどちらかを選ばず、両方を影の候補にした

| 保留 60R（12/13〜21） | 独自の係数（SE） | 市場の係数（SE） | 勝ち馬の対数尤度 | 勝ち馬の平均順位 | 回収の差（本番 MKT50 比、同じ30点） |
|---|---|---|---|---|---|
| 市場だけ（人気の順） | — | 0.795 | −1.846 | 3.050 | — |
| 本番 MKT50（順位の平均） | — | — | — | 3.100 | 0 |
| BENTER（PROD） | 0.204（0.072） | 0.694（0.088） | −1.833 | 2.867 | −1,140円（最高1本除き −7,360円） |
| COMP_W_RIDGE＋MKT50 | — | — | — | 2.817 | +22,250円（12/25） |
| BENTER（RIDGE） | 0.319（0.079） | 0.602（0.093） | −1.796 | 2.717 | +74,320円（最高1本除き +50,810円） |

  無情報の勝ち馬の対数尤度は −2.258。独自の点数だけの勝ち馬の平均順位は PROD 3.667・RIDGE 3.117
- **全 177R（学習・検証期間を含む＝結果既知）**：BENTER_CL：勝ち馬順位 3.379→3.243・勝ち馬∈W 130→137・2着∈P2／3着∈P3 不変（複勝順位は変えない）・三連複 79→83R・三連単 20→21R・回収 393,270→413,000円（最高1本除き −2,580円）・券面の違う 52R。BENTER_CL_RIDGE：勝ち馬順位 3.198・勝ち馬∈W 136・2着∈P2 147・3着∈P3 151・三連複 89R・三連単 26R・回収 544,260円（最高1本除き +124,290円）・券面の違う 166R。COMP_W_RIDGE だけとの差は 34R で +99,880円（保留 +52,070円、最高1本除き +28,560円）。投資は全て 30点以内・毎レース
- **分かったこと**：(1) 人気（log オッズ）に足しても独自の点数の係数は 0 から 2.8 標準誤差離れていて、**本番の点数には市場に無い情報が少し残る**（12/23 の (f) の NAR 公式の材料だけの独立モデルでは残らなかったのと違い、キンタロー・競馬ブック等の材料の分）。(2) 市場の係数は 0.6〜0.7（1 未満）で、オッズの差をそのまま信じると強すぎる（本命・大穴の偏りの補正を兼ねる）。(3) 今の順位の平均（MKT50）より、点数とオッズの効用の順の方が勝ち順位は良いが、本番の点数のままでは回収は変わらない。点数を COMP_W_RIDGE にすると回収も良いが、COMP_W_RIDGE の重みも同じ期間から推定したもので、保留は 60R・高配当数本に寄る
- **判断**：「係数を固定した影の候補として登録」に当たるので **BENTER_CL と BENTER_CL_RIDGE を登録**（queue、係数は登録後に推定し直さない）。目的は勝ち順位（WINNER_RANK）。MKT50 の上で同じ30点・毎レースで比べ、昇格の判断は前向き 100R に任せる。参考値は前向きの比較・昇格に数えない
- **次にやること**：(i) 条件付き着順の三連単・馬単（(k) の条件付きの2着・3着評価で組を作る影の候補）。12/28〜30 の後、本番の記録 213R で (h) を同じ定義で再計算し、係数の安定（推定し直した値は記録だけ、候補は変えない）を台帳に書く。(n)(3) の安全弁の表も 12/28〜30 の後に追記

## 2026-12-27 (i) 条件付き着順の三連単・馬単（開催の無い日。結果既知の事後研究・記録のみ。前向きの比較・昇格には数えない）
- **方法**（runtime/banei_autopilot/exact_cond_study.py、定義 2026-12-27 19:45 固定）：今の三連単は「1着の列（W）×2着の列×3着の列」の格子で、2着・3着の列は1着が誰でも同じ並び。1着を決めた後に残りの馬で2着、1・2着の後に3着を選ぶ条件付きの着順（Plackett-Luce＝Harville の一般形、段ごとの効用 a_k·own＋b_k·mkt。own＝標準化した win_score、mkt＝log 正規化勝率）で組の強さを付ける。版は SHARED＝12/26 登録の BENTER_CL の係数（0.2・0.69）を段の割引 1・0.85・0.65 で（新しい推定なし）と、STAGE＝1着の段と2・3着の段で別の係数（学習で推定）。開催日の境目で時間順3等分（学習 57R・検証 60R・保留 60R、benter_study と同じ）、検証の1〜3着の対数尤度で1回だけ選ぶ（SHARED −5.990・STAGE −6.064 → SHARED）。確率・EV は出さず、組の並びにだけ使う
- **影の形**（tickets.EXACT_COND、本番 None）：圧縮の後に、三連単の点数・三連複はそのまま、三連単の組を「買う三連複の中の役割の組（W×P2×P3）＋本番の三連単」から強い順に選び直す（閉包 G-CONNECT・30点上限・毎レース購入は本番のまま＝同じ30点）。19:55 に、圧縮の前に役割の全組から選ぶ最初の形では閉包で入る三連複が減り、投資 506,400→427,300円・三連複 79→63R と同じ30点にならないと分かり、今の形に直した（最初の形の回収は 325,020円）

| 177R（保留 60R：12/13〜21） | 三連単の的中 | 三連単の払戻 | 馬単（同じ6点）の1・2着の捕捉 |
|---|---|---|---|
| 本番の格子（MKT50） | 20R（保留 10R） | 177,240円（保留 100,380円） | 49R（保留 20R） |
| SHARED（BENTER_CL の係数） | 24R（保留 11R） | 148,370円（保留 65,300円） | 55R（保留 22R） |
| STAGE（段ごとの係数 1着 0.20・0.81／2・3着 0.17・0.44） | 21R（保留 11R） | 137,880円（保留 74,340円） | 48R（保留 19R） |

  1〜3着の正解が役割の組に入るのは 176R 中 82R、そのうち買う三連複の中にあるのは 59R（同じ三連複の中で選び直せる上限）
- **同じ30点の参考値（challengers.reference、本番 MKT50 の上）**：券面の違う 176R、三連複 79→79R・三連単 20→24R・投資 506,400円（同じ）・回収 393,270→364,400円（−28,870円、最高1本除き −50,030円）、保留 60R で −35,080円（最高1本除き −56,240円）。勝ち順位・役割の捕捉は不変
- **分かったこと**：(1) 条件付き着順で選ぶと三連単の当たる回数は増えるが、人気寄りの組に寄って1本の払戻が小さく、同じ30点では回収が下がる（今の格子は当たる回数は少ないが高い組を拾う）。(2) 2・3着の段の係数を別にすると、2着の段の人気の係数は1着の段より小さく（0.44 対 0.81）、検証の尤度も悪い＝(k) の「2着は人気が効く」は、1着を条件にした段では人気を強める方向にならない（段の割引 0.85 の SHARED で十分）。(3) 馬単は同じ6点で条件付きの方が1・2着の捕捉が多い（55 対 49R）が、本番は馬単を買わず（SINGLE_A/B/C の影だけ）、払戻の比較はしていない
- **判断**：参考値で本番より回収が明らかに悪いので **候補には登録しない**（tickets.EXACT_COND の影の形と研究のスクリプトだけを残す）。本番は不変
- **次にやること**：(j) 馬の潜在能力と不確実性（NAR の過去成績で縮小推定、2歳戦・転入馬の評価の幅）。12/28〜30 の後、本番の記録で (h) の係数の安定と (n)(3) の安全弁の表を追記。馬単の条件付き6点は、SINGLE_A/B/C の影の前向きの記録がたまったら（馬単の払戻つきで）同じ定義で比べる

## 2027-01-01 (j) 馬の潜在能力と不確実性（EB-BAN）：出走数で縮小した能力の推定（開催の無い日。結果既知の事後研究・記録のみ。前向きの比較・昇格には数えない）
- **元データと分割**：(f) と同じ非公開リポジトリ nar_official の月次 ZIP（帯広）と同じ分割（2023-04-01〜2026-11-20 の 6,326R を開催日の境目で時間順に3等分：学習 2,106・検証 2,108・保留 2,112）。事前分布（群ごとの平均・σ²・τ²）は学習の期間だけで推定し、リッジは検証で1回だけ選び、保留で1回だけ評価した（保留は (p)(f) で一度見ている）。このリポジトリには集計の数だけを書く
- **定義は集計の前に固定**（eb_nar.DEFINED_AT 12:40）：観測は相対着順 y＝0.5−(着順−1)/(頭数−1)、同じ日より前の出走だけ。半減期 180 日の時間の減衰（調整しない）。事前の平均は群（2歳か・このデータでの初出走か）ごと。σ²（馬の中）・τ²（馬の間）は積率法。事後の平均 m と標準偏差 s を FUND（(f) の 22 材料）に足した FUNDEB、人気つきの MKTEB を作る
- **事前分布**：σ²＝0.0952、τ²＝0.0099（τ²/σ²≒0.10＝能力の差はレースごとのばらつきの約1/10。半分の重みになるのに有効出走 約9.6回）。事前の平均（学習期間）：3歳以上の既出走 +0.003・3歳以上のこのデータでの初出走（転入など）+0.107・2歳の初出走 +0.021・2歳の既出走 +0.004。保留の期間の初出走は 2歳の 311頭だけで、3歳以上の初出走の値は保留では確かめられていない

| 保留 | 勝ち馬の平均順位（全 2,112R） | 1〜3着のうち上位5頭 | 1着を除いた上位4頭に2着 | 勝ち馬の対数尤度 | 勝ち馬の平均順位（2歳戦 507R） | 1着を除いた上位4頭に2着（2歳戦） |
|---|---|---|---|---|---|---|
| 人気の順（POP） | 2.93 | 2.34 | 75.6% | — | 3.25 | 69.4% |
| 過去の単純平均（RAW） | 4.26 | 1.95 | 62.0% | — | 4.42 | 59.0% |
| 縮小推定（EB） | 4.15 | 1.98 | 63.7% | — | 4.42 | 61.1% |
| 独立モデル（FUND） | 3.67 | 2.11 | 67.3% | −2.052 | 4.04 | 63.7% |
| FUND＋EB（FUNDEB） | 3.67 | 2.14 | 68.3% | −2.049 | 4.00 | 66.3% |
| FUND＋人気（MKT） | 2.96 | 2.34 | 75.9% | −1.860 | 3.27 | 70.6% |
| MKT＋EB（MKTEB） | 2.95 | 2.35 | 76.3% | −1.861 | 3.27 | 71.2% |

- **差の区間（レース単位のブートストラップ 90%）**：EB−RAW の勝ち馬の順位 −0.109（−0.168〜−0.049、縮小は効く）。FUNDEB−FUND −0.003（−0.034〜+0.027）、対数尤度 +0.003（−0.001〜+0.007）。MKTEB−MKT −0.007（−0.018〜+0.006）、対数尤度 −0.001（−0.004〜+0.002）。2歳戦：FUNDEB−FUND −0.036（−0.081〜+0.014）、MKTEB−MKT −0.002（−0.020〜+0.018）、EB−RAW −0.004（−0.079〜+0.073）
- **出走数ごとの次走の誤差（保留、y の RMSE。事前の平均だけ／単純平均／EB、能力の幅 s の平均・予測の標準偏差）**：0回 0.321／—／0.321（s 0.100・予測 0.324）、1〜2回 0.323／0.409／0.321（s 0.093・0.322）、3〜5回 0.327／0.347／0.322（0.086・0.320）、6〜10回 0.316／0.321／0.310（0.078・0.318）、11回以上 0.319／0.316／0.312（0.064・0.315）。**出走の少ない馬の過去の着順は、事前の平均を上回る情報をほとんど持たない**（1〜2回で単純平均は事前の平均より悪い）。予測の幅（s と σ² を合わせた予測の標準偏差）は実際の誤差とほぼ一致し、較正されている。能力の幅そのもの（s 0.06〜0.10）はレースのばらつき（σ 0.31）より十分小さい
- **切り分け**：縮小推定は過去の着順の使い方としては単純平均より良いが、(f) の独立モデル（直近5走の縮小平均・10走の3着内率の縮小値などを既に含む）にも、人気にも足して残る情報が無い。2歳戦の弱点は「評価の幅の扱い」ではなく、(f) と同じく**発走前の公式成績の情報が足りない**（市場より約 0.7 位悪い）。2歳戦の取り逃し（12/29 3R の三連単の頭など）は、比較中の COMP_W_RIDGE・SINGLE_C で前向きに数える
- **候補 EB_RANK は登録しない**：保留で人気つき（本番の MKT50 に相当）を上回らず、同じ30点の券で本番より良い参考値が出る見込みが無い。事前分布の指紋は `python3 runtime/banei_autopilot/eb_nar.py <nar_official>` の fingerprint で再現できる（σ²・τ²・群の平均・学習期間 2023-04-01〜2024-06-15・半減期）
- **次にやること**：(a)〜(p) は一巡した。次の開催の無い日からは、(f)〜(p) の候補・研究の前向きの成績の確認に移る：(1) MKT50 のもとの従来候補は 1/2 の開催で 100R に達し、registry の判定が始まる（SINGLE_A/B/C・EXACT_2HEAD・EXACT_UNIV_FILL・MKT50_CLOSE・MKT_PLACE50・SECOND_SPLIT など）。判定の結果と、30R 以上本番と同じ券のままの候補の整理 (2) COMP_W_RIDGE・BENTER_CL・BENTER_CL_RIDGE（35R）の途中経過 (3) (n)(3) 資金の安全弁の前向きの記録を 12/28〜30・1/2 以降の分まで追記 (4) 情報が欠けた日（FEED_MISSING）の影の比較を、情報のそろった日と分けて数える（#919 の FORMAL/REFERENCE の分けた集計を候補の判定の記録にも並べる）

## 2027-01-01（19時台）(n)(3) の追記：資金の安全弁の前向きの記録（12/28〜30）と、正式・参考の分けた記録（開催の無い日。記録のみ、判定には使わない）
- **方法**：`seqtest_sim.forward_record(output_ban, 日付)`。今回から `money_guard_by_day(P3, formality='FORMAL'|'REFERENCE')` で、正式（FORMAL）と正式でないレース（FEED_MISSING などの REFERENCE、区分の欠測も REFERENCE）を分けて数える（合計は全レースの記録と一致することをテストで確認）。判定の registry.money_guard は全レースのまま変えない
- **(3) 資金の安全弁（PREV−本番、登録 12/14 23:50 より後）**：

| 開催日 | R | 純収支差 | 同額換算差 | 最高1本 | 最高1本を除いた差 |
|---|---|---|---|---|---|
| 2026-12-19〜21 | 36 | +9,000円 | +9,590円 | 12/19 9R（40,580円） | −24,450円（12/22 の記録のまま） |
| 2026-12-28 | 12 | −8,840円 | −9,247円 | 7R（7,710円） | −1,990円 |
| 2026-12-29 | 11 | +20,310円 | +20,602円 | 11R（24,250円） | −3,940円 |
| 2026-12-30 | 12 | +6,040円 | +5,440円 | 7R（6,830円） | −790円 |
| 計 | 71 | +26,510円 | +26,384円 | — | −6,940円（71R の最高1本を除く） |

  正式・参考の分け方：正式 55R（12/19〜21・12/28・12/29 1〜7R）−6,920円（同額換算 −6,446円）、参考 16R（12/29 9〜12R・12/30 全R）+33,430円（同 +32,830円、うち 12/29 11R の1本 +24,250円）。**PREV が上回って見える分は、ほぼ情報の欠けた日の1本**。registry.money_guard（逐次補正つき）：下側 −86,840円・同額換算の下側 −81,102円・最高1本除き回収 PREV 58.8% 対 本番 57.7%・100R 未満。戻す条件のどれにも届いていない
- **(4) PR #739 の回帰**：12/28 影の券 936行・review 468行、12/29 819行・429行、12/30 897行・468行。欠け 0・error 0
- **準備の確認で見つけたこと（コードの欠陥ではなく、地方のワークフローの Mac の手順）**：12/29 17:54 以降、Mac のランナーのジョブは「Data branch (Mac, persistent clone)」で失敗している（1/1 19:14 の schedule も同じ）。~/.km_local_data に 12/29 の地方の output（KOC_07 など）の未反映の変更・未追跡のファイルが残り、`git checkout -B` が reset --hard より前に止まる。その後は GitHub のランナーで動くため、ばんえいはキンタロー・競馬ブック・NAR 台帳なしで予想している（12/30 反省会の「Mac のランナーの停止」の正体）。地方のワークフローなのでここでは直さない。Mac で ~/.km_local_data の未反映の変更を片付ける（または手順の checkout に -f を足す）まで、1/2 以降も参考扱い（REFERENCE）の見込み
- **次にやること**：(n)(3) は判定に達するまで開催の無い日ごとに追記し、正式・参考の両方を並べる。午前の節の「次にやること」(1)〜(4) を続ける

## 2026-12-19 開催の検収（ChatGPT 司令部 12/19 全12R総括への対応）
- **数字の照合**：12R 投資 34,300円・払戻 18,900円・PFS 55.1%（review.json 合計、司令部と一致）。CHECK10 は 12/12R で実行（11R は KEEP_REVISION_1、他は REVISION_2）、予想の凍結は全レース発走前。#776（ばんえいの締切の保護）後の最初の開催で、直前見直しの抜けは0
- **#739 の前向きの記録**：影の券 840 件（Rev1＋Rev2）すべてに roles・second_order・third_order を凍結。review の影の行 420 件すべてに place_capture_excess が入った（欠け0）。PLACE の目的別判定は 12/19 から数え始め
- **三連単オッズの欠け（1R 6組・3R 7組・4R 9組）**：取得の失敗ではない。HTML は完全（tbody・html とも閉じている）で、一覧の 714・713・711 行は全部読めているが、楽天の一覧に行の無い組がある（例：1R は3番を含む組が中心）。以前は「一覧の行数＜組数」を INCOMPLETE（取得の欠け）にしていたので、UNLISTED（一覧に無い組）として分けた。精算・券面への影響なし（三連単のオッズは券の選択に使っていない）
- **10R の2着同着（4-1-10・4-10-1）**：精算は払戻表の全組を見るので正しい（三連複 1-4-10・三連単2通りとも券に無く0円）。反省の断線（ffl_by_order）も着順ごとに記録済み。ただし新しい PLACE の物差し（place_split_metrics）が1つの着順（4-1-10）だけで測り、2着の10番を3着として数えていた → 成立した着順ごとに測って平均するように直した（place_split_dead_heat）
- **強制の引き継ぎと直前見直しの重なり**：ワークフローの引き継ぎの条件文をそのまま bash で評価する回帰試験を追加（ばんえいの窓が25分以内なら 300〜315分は待つ、315分を超えたら必ず引き継ぐ）
- **Rev2 の対照**：12/19 3R・4R（悪化）、6R・8R・9R（改善）を rev2_study.CONTROLS に追加。12/19 は Rev1 27.8% → 実効 55.1%（+9,640円）
- **既知の構造（新しい不具合ではない）**：本番の三連単は1着を◎1頭に固定している（11/22 Owner 決定で、頭の決め方は影の候補 EXACT_2HEAD 等の前向きの比較と自動昇格に任せる）。8R の正しい三連単 4-3-9 は REDUNDANT-THIN-THIRD の規則で削除（圧縮の監査対象、影の候補 POS_NOBACK・EXACT_UNIV_FILL が比較中）

## 2026-12-20 開催の検収と市場人気との比較（ChatGPT 司令部 12/20 指令、結果既知の事後研究）
- **数字の照合**：12R 投資 34,900円・払戻 13,230円・PFS 37.9%（司令部と一致）。2日間24R で 46.4%
- **5R の直前見直しの抜け（MISSED_WINDOW）**：地方の処理の中の累積集計（15:58:31〜16:04:20）がばんえいの窓（16:00〜16:04）に重なった。#776 の保護は地方の処理の「後」の補完・引き継ぎだけで、地方の処理の中の長い集計は対象外だった。地方版担当の修正 a461eb7（12/20 18:25、main 反映済み）で、ばんえいの窓が近いときは累積集計を後回しにする。次の開催で全Rの窓を確認する
- **10R の8番 競走中止**：精算は出走扱い・返還なし（did_not_finish に記録）。反省の役割・PLACE 評価・昇格判定は1〜3着と勝ち馬だけを使うので、中止馬の着順は影響しない
- **三連単の一覧に無い組（計28組）**：#792 の分類で UNLISTED（取得の欠けではない）。価格は補完していない
- **市場人気との比較（market_study.py、165R＝11/21〜12/20）**：
  - 勝ち馬：市場（単勝オッズ）だけの条件付きロジットの係数 1.00（市場はよく較正されている）。win_score だけでは市場より大幅に悪い（負の対数尤度 349.9 対 318.3）
  - 市場に place_score を足すと、全期間では係数 0.26（SE 0.09）・1〜3着の順では 0.23（SE 0.05）で有意に見えるが、時間順に前半で推定し後半で比べると、勝ち馬 164.2→163.9、1〜3着の順 488.3→487.0 とわずかな改善しかない。win_score を足すと後半は悪化（166.2・491.5）
  - **結論：今の内部評価は単独では市場人気より弱く、市場に足して残る独自の情報は小さい（place_score に少しある可能性）**。本番の勝ち順位に人気を 50% 混ぜている今の形（MKT50）はこの結果と合う。人気の混ぜ方を推定する候補（(h) Benter 型）は、後半での改善が小さいので今は登録しない。勝ち順位の改善は「市場に無い情報」（キンタローの区間秒・水分ボンバー・重量）を個別に検証する方向で続ける

## 2026-12-21 開催の検収（ChatGPT 司令部 12/21 指令）
- **数字の照合**：12R 投資 34,300円・払戻 57,550円・PFS 167.8%（司令部と一致）。CHECK10 12/12R、締切超過0
- **P0-4 勝ち順位1位と◎の相違（6R・9R・10R）**：3R とも勝ち順位1位の馬に本命禁止（5-2 強制降格・MOP・POF・ADF）が付き、
  規則どおり次の馬が◎になった（不具合ではない）。6R・10R は禁止された1位が勝った。11/21〜12/21 の◎≠1位 16R では、
  禁止された1位の勝ち 4・代わりの◎の勝ち 3、3着内 7 対 8（理由：MOP 7・強制降格 5・POF 4）。規則が効いている証拠も
  外れている証拠も無いので、影の候補 HONMEI_NO_BAN（禁止を◎選びに使わない、engine.NO_HONMEI_IGNORE_ALL）を登録して
  前向きに比べる。結果既知の参考値（177R）：券面が変わる 13R、三連複 62→63R・三連単 18→19R、回収 +1,970円
- **影の候補の1日の成績**（司令部の集計）：本番 167.8% は NOMKT・SBO60・KCP_ABLATE_bta_FULL（169%台）とほぼ同じ。1日では変えない

### 2026-12-22 12時台（Drive 精読 HQ3_BAN_CP015）
- **十進同点の計測状態**：`decimal_tie_status` を差なしでも必ず残す（CHECKED_NONE・NO_MARKET・INPUT_MISSING）。旧記録は `blend_ties.record_status` で PRE_FEATURE／NO_DIFF_LEGACY に読み分け。記録のみ
- **同額群の分解**：`challengers.reference` に same_stake／stake_changed、`same_stake_bridge` で片側だけ同額・両側共通を分ける。同額群の符号の逆転を予測力の差と読まないため。記録のみ

## 2027-01-02 開催の検収と単一軸の検証（ChatGPT 司令部 1/2 指令、結果既知の事後集計）
- **数字の照合**：12R 投資 33,900円・払戻 14,840円・PFS 43.8%、影の候補の1日の成績とも司令部と一致。FORMAL 12/12R、CHECK10 12/12R
- **正解が作られなかった 2・3・7R**：圧縮で削除されたのではなく、◎が3着以内に来なかったため、◎を必ず含む三連複では作られない（removed に正解なし）。
  今の本番の 107R（12/13〜1/2）では、1〜3着が W・P2・P3 にそろったのに不的中が 15R あり、**15R すべてが◎の4着以下**。取り逃した三連複の払戻は計 56,890円
- **ただし軸を増やす券面は累計で本番を上回っていない**（同じ 107R、本番 74.6%・正式 91R では 82.2%）：AXIS2 72.2%（正式 74.5%）、AXIS2_CLOSE 72.5%（78.3%）、
  EXACT_2HEAD 57.4%（60.6%）、EXACT_UNIV_FILL 77.7%（74.9%）、SECOND_SPLIT 67.3%（73.7%、本番を上回った開催日 0/9）。
  軸を分けて拾う分を、◎が来たレースで失っている。15R は「直すべき不具合」ではなく券面の配り方の代償。比較は続ける
- **COMP_W_RIDGE（12/25 登録）**：47R・4開催日で純収支の差 +66,900円、最高1本を除いても +40,410円、回収 92.9% 対 43.0%、本番を上回った開催日 3/4。勝ち順位の平均差 −0.447。
  開催日が4日しかないので塊の区間推定は当てにしない。昇格条件の 100R まであと 53R
- **KCP_ABLATE_wda**：1/2 は 90.6% だが、107R の累計は 71.5% で本番 74.6% を下回る（1日の成績）
- **市場との比較**（正式 91R、同じ頭数の人気順）：勝ち馬∈W 67 対 72、2着∈P2 73 対 75、3着∈P3 79 対 76。1/2 の1日の差（25ポイント）ほどではないが、W は人気順に及ばない
- **XDI は否定の判定ではない**（12/30 の訂正と同じ）：1/2 は付いた5頭のうち3頭が3着以内（6R 7番 2着・11R 1番 3着・12R 6番 1着）。全開催日の累計は 44/131（33.6%）、付かない馬 601/1,928（31.2%）。順位・役割・券面に使っていないので「偽除外」は起きない
- **3R の三連単オッズ 719/720**：UNLISTED（HTML は完全で、楽天の一覧に行の無い組が1つ）。取得の欠けではない
- **2R の◎ 4→9番**：勝ち順位は Rev1・Rev2 とも9番が1位。Rev1 では MOP（人気先行）の本命禁止で4番が◎、単勝 2.3→3.8倍で禁止が外れて9番が◎。規則どおり。rev2_study.CONTROLS に 2R（悪化）・4R（改善）を追加
- **年またぎの不具合（修正済み）**：rev2_study.collect が `2026-*` の日付だけを読んでいたため、1/2 の開催が Rev2 の研究から黙って抜けていた。全部の年を読むように直し、
  日付の型に年を書き込まない回帰テストを追加（test_banei_v4_year_rollover.py）。昇格判定（registry）・精算・反省は影響なし（1/2 を含む 107R で数えている）

