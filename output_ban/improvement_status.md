# ばんえい 改善の状況（自動）

- 本番: KM-BAN-v4.0-static-r1+MKT50@20261212（MKT50、2026-12-12から）
- 昇格条件（2026-11-21T22:50+09:00 登録・固定）: 同じ本番のもとで 100R 以上、勝ち馬の評価順位が片側5%（候補数で割る）で本番より良い、3着内馬の捕捉が 0.05 以上悪くない、最高1本を除いた回収率が 5.0 ポイント以上悪くない、比較に入ったレースが 2 開催期間以上かつ水分帯 2 つ以上（Owner 2026-12-07 決定8：「2場以上」の読み替え。開催期間＝楽天の開催コードの開催回、水分帯＝DRY/MID/WET）。満たせば自動昇格、PREV が勝てば自動で戻す。300R で昇格しない候補は引退。

| 候補 | 内容 | R | 順位差(平均) | 上側 | 3着内捕捉差 | 回収率(最高1本除く) 本番→候補 | 開催期間・水分帯 | 昇格条件 |
|---|---|---|---|---|---|---|---|---|
| AUTO_MARKET_W_0.15 | 本番の近傍: MARKET_W=0.15 | 96 | -0.062 | 0.01 | 0 | 50.7→45.8 | 2期間・MID/WET |  |
| AUTO_PICKS_W_0.75 | 本番の近傍: PICKS_W=0.75 | 96 | -0.031 | 0.052 | 0.021 | 50.7→55.0 | 2期間・MID/WET |  |
| AUTO_SBO_SHARE_0.15 | 本番の近傍: SBO_SHARE=0.15 | 96 | 0.021 | 0.167 | -0.031 | 50.7→48.2 | 2期間・MID/WET |  |
| AUTO_SBO_SHARE_0.45 | 本番の近傍: SBO_SHARE=0.45 | 96 | 0 | 0.177 | 0.021 | 50.7→54.0 | 2期間・MID/WET |  |
| AUTO_SCORE_win_brs0.0 | 本番の近傍: SCORE={"win_brs": 0.0, "win_bta": 0.5, "unconfirmed_pen": 2.0, "place_stable": 2.0, "hole_longshot": 3.0, "longshot_pop": 7, "isv": {"VERY_STABLE": 4, "STABLE": 2, "STANDARD": 0, "UNSTABLE": -2, "UNKNOWN": 0}} | 96 | -0.073 | 0.146 | 0 | 50.7→51.0 | 2期間・MID/WET |  |
| AXIS2 | 三連複を◎○2頭軸＋◎抜き○ライン（同じ30点上限）。本命1頭集中の代替構成 | 108 | 0 | 0 | 0 | 52.1→46.3 | 2期間・MID/WET | 勝ち順位不変（今の条件では昇格できない構造） |
| AXIS2_CLOSE | 三連複の軸を、一強以外（二強・三強・混戦）のレースだけ◎○2頭軸＋◎抜き○ラインにする（一強は本番のまま◎1頭軸）。同じ30点上限・毎レース | 24 | 0 | 0 | 0 | 10.5→11.2 | 1期間・WET | 勝ち順位不変（今の条件では昇格できない構造） |
| BSI_EQ | BSI 3指数を等重み（1/3ずつ） | 108 | -0.009 | 0.083 | -0.009 | 52.1→55.1 | 2期間・MID/WET |  |
| BSI_REC | BSI 近走重視 0.50/0.30/0.20 | 108 | 0.028 | 0.139 | -0.028 | 52.1→52.0 | 2期間・MID/WET |  |
| CUTS_ALT | 仮の基準の別案（Hペース=逃げ3頭以上、障害巧者=上位15%） | 108 | -0.056 | 0.12 | -0.009 | 52.1→61.5 | 2期間・MID/WET |  |
| EXACT_2HEAD | 三連単を常に上位W2頭を頭に 2-3-4（同じ30点上限） | 84 | 0 | 0 | 0 | 50.2→67.7 | 2期間・WET | 勝ち順位不変（今の条件では昇格できない構造） |
| EXACT_UNIV_FILL | EXACT_UNIV の券面を同じ上限30点で：三連単は W×P2×P3 の全組合せから強い順に本番と同じ点数、余りは役割の全組合せ（W×P2×P3、尽きたら役割馬3頭の組）の三連複を強い順に足す | 60 | 0 | 0 | 0 | 44.8→69.7 | 2期間・WET | 勝ち順位不変（今の条件では昇格できない構造） |
| KCP_ABLATE_brs | KCP-BAN: 成分 brs の重みを0（103R で 3着内 AUC 0.496） | 12 | -0.5 | 0.417 | 0.167 | 2.7→2.7 | 1期間・WET |  |
| KCP_ABLATE_brs_FULL | BRS（障害後の再加速）を TPI と勝ち点数（win_brs）の両方から外す完全除外 | 12 | -0.5 | 0.417 | 0.167 | 2.7→2.7 | 1期間・WET |  |
| KCP_ABLATE_bta_FULL | BTA（第2障害の区間の評価）を TPI と勝ち点数（win_bta）の両方から外す完全除外（12月の環境変化の切り分け） | 12 | -0.917 | 0.75 | 0.083 | 2.7→7.2 | 1期間・WET |  |
| KCP_ABLATE_mpa | KCP-BAN: 成分 mpa の重みを0（103R で 3着内 AUC 0.5） | 12 | 0 | 0.5 | 0 | 2.7→0.0 | 1期間・WET |  |
| KCP_ABLATE_wda | KCP-BAN: 成分 wda の重みを0（103R で 3着内 AUC 0.498） | 12 | 0.083 | 0.5 | 0 | 2.7→0.0 | 1期間・WET |  |
| MKT30 | 人気を順位に30%混ぜる | 108 | -0.315 | -0.083 | 0.037 | 52.1→60.5 | 2期間・MID/WET | 満たす |
| MKT30_PICKS | 人気を順位に30%混ぜる＋キンタロー推奨ボックスの入った数×1.5をTPIに足す（MKT30とPICKSの組合せ） | 84 | -0.488 | -0.155 | 0.119 | 50.2→53.5 | 2期間・WET |  |
| MKT50 | 人気を順位に50%混ぜる | 108 | -0.565 | -0.093 | 0.139 | 52.1→62.0 | 2期間・MID/WET | 満たす |
| MKT50_CLOSE | 混戦・三強のレース（人気を混ぜる前の1着の点の上位差で intel.race_structure が MIXED/THREE）だけ、人気を勝ち・複勝の順位に50%混ぜる（一強・二強は本番のまま、同じ30点） | 48 | -0.208 | 0.292 | 0.021 | 34.4→34.7 | 1期間・WET |  |
| MKT_PLACE50 | 人気を複勝順位（2・3着の列・P2/P3）だけに50%混ぜる。勝ちの順位（◎・W・三連単の頭）は本番のまま（同じ30点） | 48 | 0 | 0 | 0.188 | 34.4→70.6 | 1期間・WET | 勝ち順位不変（今の条件では昇格できない構造） |
| NEP_TRIM | 来ない馬の識別（NEP、逆方向の予測）：厩舎・公式コメントが否定的（cci<0 または BWL 信号 comment_weak）の馬を勝ち・複勝・穴の順位の最下位へ移し、空いた役割（W/P2/P3）を次の馬へ回す。役割の人数・30点上限・毎レース購入・三連複/三連単は本番のまま。情報不足・人気薄・総合指数下位だけでは外さない | 12 | -0.083 | 0 | 0 | 2.7→2.7 | 1期間・WET |  |
| NOMKT | 第1段階の競走予測で人気・オッズを一切使わない（穴の加点・POF/MOP/PHV・AKIの人気・オッズ判定を外す） | 72 | 0 | 0 | 0 | 52.8→56.0 | 2期間・WET | 勝ち順位不変（今の条件では昇格できない構造） |
| NOPOS | キンタロー丸数字（仮の読み方）を使わない＝MPA/BRSなし | 108 | -0.102 | 0.306 | -0.065 | 52.1→54.4 | 2期間・MID/WET |  |
| PICKS | キンタロー推奨ボックス（COM・記者2名）の入った数×1.5をTPIに足す（新聞の見立て） | 108 | -0.194 | -0.028 | 0.074 | 52.1→55.6 | 2期間・MID/WET | 満たす |
| POS_NOBACK | キンタロー丸数字の「後退」減点をなくす（MPA_BACK=0・BRS_BACK=0、前進側の加点はそのまま） | 72 | -0.097 | 0.194 | -0.042 | 52.8→60.0 | 2期間・WET |  |
| SBO0 | 水分ボンバー比率 0%（自前指数のみ） | 108 | 0.093 | 0.278 | -0.028 | 52.1→47.4 | 2期間・MID/WET |  |
| SBO60 | 水分ボンバー比率 60% | 108 | -0.019 | 0.213 | -0.019 | 52.1→54.0 | 2期間・MID/WET |  |
| SECOND_SPLIT | 2着・3着の独立評価（PRED-SECOND）：2着の列（P2・三連複2列目・三連単2着）は複勝順位と人気のレース内順位の和、3着の列（P3・3列目）は複勝順位＋人気0.5＋キンタロー推奨の数0.5で並べる。1着候補ごとの2着は1着候補を除いた順。勝ちの順位（◎・W・三連単の頭）・P2/P3 の人数・30点上限・毎レース購入は本番のまま | 12 | 0 | 0 | 0 | 2.7→2.7 | 1期間・WET | 勝ち順位不変（今の条件では昇格できない構造） |
| SINGLE_A | 馬単重点：同じ30点を 馬単12・三連単8・三連複10（保険）に。1着候補は W 全頭（◎固定にしない） | 60 | 0 | 0 | 0 | 44.8→56.0 | 2期間・WET | 勝ち順位不変（今の条件では昇格できない構造） |
| SINGLE_B | 三連単重点：同じ30点を 馬単6・三連単16・三連複8（保険）に。1着候補は W 全頭 | 60 | 0 | 0 | 0 | 44.8→57.7 | 2期間・WET | 勝ち順位不変（今の条件では昇格できない構造） |
| SINGLE_C | レースの型で配分：一強→三連単重点、二強・三強→馬単重点、混戦→保護（馬単8・三連単8・三連複14） | 60 | 0 | 0 | 0 | 44.8→56.6 | 2期間・WET | 勝ち順位不変（今の条件では昇格できない構造） |
| TRACKFIT | キンタローの軽馬場/重馬場評価を当日の水分帯で TPI に反映（A+3/B+1.5/D-1.5/E-3） | 108 | -0.102 | 0.176 | -0.028 | 52.1→44.4 | 2期間・MID/WET |  |

## 事前登録の時刻（B5、証拠のみ）

queue＝candidates_queue.json に入った main の commit 時刻。registry 取り込みは夜の反省会の後になることがあり、事前登録の時刻としては読まない。前向き比較は「前向きの起点」（queue の commit 時刻、不明なら最初の影の凍結）より後に凍結した影だけを数える。凍結時刻の無い古い記録は従来の規則（設定の指紋の一致、指紋も無ければ登録より後に発走したレース）で数える。

| 候補 | queue（main commit） | registry 取り込み | 最初の影の凍結 | 前向きの起点 | 凍結時刻なしの記録 |
|---|---|---|---|---|---|
| AUTO_MARKET_W_0.15 | 不明 | 2026-12-12T20:13+09:00（影の凍結より後） | 2026-11-30T13:41:21+09:00 | 2026-11-30T13:41:21+09:00 | 36 |
| AUTO_PICKS_W_0.75 | 不明 | 2026-12-12T20:13+09:00（影の凍結より後） | 2026-11-30T13:41:21+09:00 | 2026-11-30T13:41:21+09:00 | 36 |
| AUTO_SBO_SHARE_0.15 | 不明 | 2026-12-12T20:13+09:00（影の凍結より後） | 2026-11-30T13:41:21+09:00 | 2026-11-30T13:41:21+09:00 | 36 |
| AUTO_SBO_SHARE_0.45 | 不明 | 2026-12-12T20:13+09:00（影の凍結より後） | 2026-11-30T13:41:21+09:00 | 2026-11-30T13:41:21+09:00 | 36 |
| AUTO_SCORE_win_brs0.0 | 不明 | 2026-12-12T20:13+09:00（影の凍結より後） | 2026-11-30T13:41:21+09:00 | 2026-11-30T13:41:21+09:00 | 36 |
| AXIS2 | 不明 | 2026-12-12T20:13+09:00（影の凍結より後） | 2026-11-30T13:41:21+09:00 | 2026-11-30T13:41:21+09:00 | 48 |
| AXIS2_CLOSE | 2026-12-05T23:26:19+09:00 0bca1f8 | 2026-12-12T20:13+09:00（影の凍結より後） | 2026-12-06T13:46:42+09:00 | 2026-12-05T23:26:19+09:00 | 0 |
| BSI_EQ | 不明 | 2026-12-12T20:13+09:00（影の凍結より後） | 2026-11-30T13:41:21+09:00 | 2026-11-30T13:41:21+09:00 | 48 |
| BSI_REC | 不明 | 2026-12-12T20:13+09:00（影の凍結より後） | 2026-11-30T13:41:21+09:00 | 2026-11-30T13:41:21+09:00 | 48 |
| CUTS_ALT | 不明 | 2026-12-12T20:13+09:00（影の凍結より後） | 2026-11-30T13:41:21+09:00 | 2026-11-30T13:41:21+09:00 | 48 |
| EXACT_2HEAD | 2026-11-22T21:44:11+09:00 b42bd43 | 2026-12-12T20:13+09:00（影の凍結より後） | 2026-11-30T13:41:21+09:00 | 2026-11-22T21:44:11+09:00 | 36 |
| EXACT_UNIV_FILL | 2026-11-29T23:00:29+09:00 ab4f9d7 | 2026-12-12T20:13+09:00（影の凍結より後） | 2026-11-30T13:41:21+09:00 | 2026-11-29T23:00:29+09:00 | 0 |
| KCP_ABLATE_brs | 不明 | 2026-12-12T20:13+09:00（影の凍結より後） | 2026-12-12T13:50:10+09:00 | 2026-12-12T13:50:10+09:00 | 0 |
| KCP_ABLATE_brs_FULL | 2026-12-06T21:22:04+09:00 bf6e848 | 2026-12-12T20:13+09:00（影の凍結より後） | 2026-12-12T13:50:10+09:00 | 2026-12-06T21:22:04+09:00 | 0 |
| KCP_ABLATE_bta_FULL | 2026-12-06T22:54:42+09:00 bad3c8b | 2026-12-12T20:13+09:00（影の凍結より後） | 2026-12-12T13:50:10+09:00 | 2026-12-06T22:54:42+09:00 | 0 |
| KCP_ABLATE_mpa | 不明 | 2026-12-12T20:13+09:00（影の凍結より後） | 2026-12-12T13:50:10+09:00 | 2026-12-12T13:50:10+09:00 | 0 |
| KCP_ABLATE_wda | 不明 | 2026-12-12T20:13+09:00（影の凍結より後） | 2026-12-12T13:50:10+09:00 | 2026-12-12T13:50:10+09:00 | 0 |
| MKT30 | 不明 | 2026-12-12T20:13+09:00（影の凍結より後） | 2026-11-30T13:41:21+09:00 | 2026-11-30T13:41:21+09:00 | 48 |
| MKT30_PICKS | 2026-11-22T22:48:51+09:00 9df05a2 | 2026-12-12T20:13+09:00（影の凍結より後） | 2026-11-30T13:41:21+09:00 | 2026-11-22T22:48:51+09:00 | 36 |
| MKT50 | 不明 | 2026-11-21T20:30+09:00 | 2026-11-30T13:41:21+09:00 | 2026-11-30T13:41:21+09:00 | 48 |
| MKT50_CLOSE | 2026-12-02T19:33:06+09:00 516a56f | 2026-12-12T20:13+09:00（影の凍結より後） | 2026-12-04T13:22:30+09:00 | 2026-12-02T19:33:06+09:00 | 0 |
| MKT_PLACE50 | 2026-12-02T19:33:06+09:00 516a56f | 2026-12-12T20:13+09:00（影の凍結より後） | 2026-12-04T13:22:30+09:00 | 2026-12-02T19:33:06+09:00 | 0 |
| NEP_TRIM | 2026-12-08T19:29:38+09:00 6ff76b0 | 2026-12-12T20:13+09:00（影の凍結より後） | 2026-12-12T13:50:10+09:00 | 2026-12-08T19:29:38+09:00 | 0 |
| NOMKT | 2026-11-25T21:58:24+09:00 94c826d | 2026-12-12T20:13+09:00（影の凍結より後） | 2026-11-30T13:41:21+09:00 | 2026-11-25T21:58:24+09:00 | 24 |
| NOPOS | 不明 | 2026-12-12T20:13+09:00（影の凍結より後） | 2026-11-30T13:41:21+09:00 | 2026-11-30T13:41:21+09:00 | 48 |
| PICKS | 不明 | 2026-12-12T20:13+09:00（影の凍結より後） | 2026-11-30T13:41:21+09:00 | 2026-11-30T13:41:21+09:00 | 48 |
| POS_NOBACK | 2026-11-23T22:53:08+09:00 e563adf | 2026-12-12T20:13+09:00（影の凍結より後） | 2026-11-30T13:41:21+09:00 | 2026-11-23T22:53:08+09:00 | 24 |
| SBO0 | 不明 | 2026-12-12T20:13+09:00（影の凍結より後） | 2026-11-30T13:41:21+09:00 | 2026-11-30T13:41:21+09:00 | 48 |
| SBO60 | 不明 | 2026-12-12T20:13+09:00（影の凍結より後） | 2026-11-30T13:41:21+09:00 | 2026-11-30T13:41:21+09:00 | 48 |
| SECOND_SPLIT | 2026-12-07T19:27:54+09:00 bd24335 | 2026-12-12T20:13+09:00（影の凍結より後） | 2026-12-12T13:50:10+09:00 | 2026-12-07T19:27:54+09:00 | 0 |
| SINGLE_A | 2026-11-28T21:55:25+09:00 a5098fa | 2026-12-12T20:13+09:00（影の凍結より後） | 2026-11-30T13:41:21+09:00 | 2026-11-28T21:55:25+09:00 | 12 |
| SINGLE_B | 2026-11-28T21:55:25+09:00 a5098fa | 2026-12-12T20:13+09:00（影の凍結より後） | 2026-11-30T13:41:21+09:00 | 2026-11-28T21:55:25+09:00 | 12 |
| SINGLE_C | 2026-11-28T21:55:25+09:00 a5098fa | 2026-12-12T20:13+09:00（影の凍結より後） | 2026-11-30T13:41:21+09:00 | 2026-11-28T21:55:25+09:00 | 12 |
| TRACKFIT | 不明 | 2026-12-12T20:13+09:00（影の凍結より後） | 2026-11-30T13:41:21+09:00 | 2026-11-30T13:41:21+09:00 | 48 |

## 厳密な前向き比較の検収（司令部3 2026-12-09 §3、記録のみ）

上の R（従来の数え方、昇格判定に使う）のうち、事前登録（queue の commit 時刻、無ければ registry 登録）≤ 凍結 < 発走 をオフセット付きの日時で満たし、候補・本番とも設定の指紋が一致するレースを STRICT、足りないものを LEGACY とする。昇格判定は変えない（厳密な数え方への切り替えは Owner 判断 OD-BAN-20261209-STRICT-FORWARD）。STRICT は時刻と指紋の整合だけで、Git 履歴・原本署名の認証ではない。

| 候補 | R | STRICT | LEGACY | LEGACY の理由（件数） |
|---|---|---|---|---|
| AUTO_MARKET_W_0.15 | 96 | 60 | 36 | base:no_frozen_at 36、base:no_row_sha 36、cand:no_frozen_at 36、cand:no_row_sha 36 |
| AUTO_PICKS_W_0.75 | 96 | 60 | 36 | base:no_frozen_at 36、base:no_row_sha 36、cand:no_frozen_at 36、cand:no_row_sha 36 |
| AUTO_SBO_SHARE_0.15 | 96 | 60 | 36 | base:no_frozen_at 36、base:no_row_sha 36、cand:no_frozen_at 36、cand:no_row_sha 36 |
| AUTO_SBO_SHARE_0.45 | 96 | 60 | 36 | base:no_frozen_at 36、base:no_row_sha 36、cand:no_frozen_at 36、cand:no_row_sha 36 |
| AUTO_SCORE_win_brs0.0 | 96 | 60 | 36 | base:no_frozen_at 36、base:no_row_sha 36、cand:no_frozen_at 36、cand:no_row_sha 36 |
| AXIS2 | 108 | 60 | 48 | base:no_frozen_at 48、base:no_row_sha 48、cand:no_frozen_at 48、cand:no_row_sha 48 |
| AXIS2_CLOSE | 24 | 24 | 0 | — |
| BSI_EQ | 108 | 60 | 48 | base:no_frozen_at 48、base:no_row_sha 48、cand:no_frozen_at 48、cand:no_row_sha 48 |
| BSI_REC | 108 | 60 | 48 | base:no_frozen_at 48、base:no_row_sha 48、cand:no_frozen_at 48、cand:no_row_sha 48 |
| CUTS_ALT | 108 | 60 | 48 | base:no_frozen_at 48、base:no_row_sha 48、cand:no_frozen_at 48、cand:no_row_sha 48 |
| EXACT_2HEAD | 84 | 60 | 24 | base:no_frozen_at 24、base:no_row_sha 24、cand:no_frozen_at 24、cand:no_row_sha 24 |
| EXACT_UNIV_FILL | 60 | 60 | 0 | — |
| KCP_ABLATE_brs | 12 | 12 | 0 | — |
| KCP_ABLATE_brs_FULL | 12 | 12 | 0 | — |
| KCP_ABLATE_bta_FULL | 12 | 12 | 0 | — |
| KCP_ABLATE_mpa | 12 | 12 | 0 | — |
| KCP_ABLATE_wda | 12 | 12 | 0 | — |
| MKT30 | 108 | 60 | 48 | base:no_frozen_at 48、base:no_row_sha 48、cand:no_frozen_at 48、cand:no_row_sha 48 |
| MKT30_PICKS | 84 | 60 | 24 | base:no_frozen_at 24、base:no_row_sha 24、cand:no_frozen_at 24、cand:no_row_sha 24 |
| MKT50 | 108 | 60 | 48 | base:no_frozen_at 48、base:no_row_sha 48、cand:no_frozen_at 48、cand:no_row_sha 48 |
| MKT50_CLOSE | 48 | 48 | 0 | — |
| MKT_PLACE50 | 48 | 48 | 0 | — |
| NEP_TRIM | 12 | 12 | 0 | — |
| NOMKT | 72 | 60 | 12 | base:no_frozen_at 12、base:no_row_sha 12、cand:no_frozen_at 12、cand:no_row_sha 12 |
| NOPOS | 108 | 60 | 48 | base:no_frozen_at 48、base:no_row_sha 48、cand:no_frozen_at 48、cand:no_row_sha 48 |
| PICKS | 108 | 60 | 48 | base:no_frozen_at 48、base:no_row_sha 48、cand:no_frozen_at 48、cand:no_row_sha 48 |
| POS_NOBACK | 72 | 60 | 12 | base:no_frozen_at 12、base:no_row_sha 12、cand:no_frozen_at 12、cand:no_row_sha 12 |
| SBO0 | 108 | 60 | 48 | base:no_frozen_at 48、base:no_row_sha 48、cand:no_frozen_at 48、cand:no_row_sha 48 |
| SBO60 | 108 | 60 | 48 | base:no_frozen_at 48、base:no_row_sha 48、cand:no_frozen_at 48、cand:no_row_sha 48 |
| SECOND_SPLIT | 12 | 12 | 0 | — |
| SINGLE_A | 60 | 60 | 0 | — |
| SINGLE_B | 60 | 60 | 0 | — |
| SINGLE_C | 60 | 60 | 0 | — |
| TRACKFIT | 108 | 60 | 48 | base:no_frozen_at 48、base:no_row_sha 48、cand:no_frozen_at 48、cand:no_row_sha 48 |

### 対の Receipt（司令部3 2026-12-10 §5、記録のみ）

STRICT のうち、BASE と候補の対が同じレース・同じ有効Rev・同じ凍結時刻・同じ算式の版・同じ発走前入力の指紋で結ばれ、重複がないもの。原本・Git 履歴・署名の認証ではない。2026-12-10 以前の影には算式・入力の指紋が無いため未認証になる。

| 候補 | STRICT | 対の Receipt 整合 | 未認証の理由（件数） |
|---|---|---|---|
| AUTO_MARKET_W_0.15 | 60 | 12 | no_formula_sha 48、no_input_sha 48、no_race_binding 48、no_rev_binding 48 |
| AUTO_PICKS_W_0.75 | 60 | 12 | no_formula_sha 48、no_input_sha 48、no_race_binding 48、no_rev_binding 48 |
| AUTO_SBO_SHARE_0.15 | 60 | 12 | no_formula_sha 48、no_input_sha 48、no_race_binding 48、no_rev_binding 48 |
| AUTO_SBO_SHARE_0.45 | 60 | 12 | no_formula_sha 48、no_input_sha 48、no_race_binding 48、no_rev_binding 48 |
| AUTO_SCORE_win_brs0.0 | 60 | 12 | no_formula_sha 48、no_input_sha 48、no_race_binding 48、no_rev_binding 48 |
| AXIS2 | 60 | 12 | no_formula_sha 48、no_input_sha 48、no_race_binding 48、no_rev_binding 48 |
| AXIS2_CLOSE | 24 | 12 | no_formula_sha 12、no_input_sha 12、no_race_binding 12、no_rev_binding 12 |
| BSI_EQ | 60 | 12 | no_formula_sha 48、no_input_sha 48、no_race_binding 48、no_rev_binding 48 |
| BSI_REC | 60 | 12 | no_formula_sha 48、no_input_sha 48、no_race_binding 48、no_rev_binding 48 |
| CUTS_ALT | 60 | 12 | no_formula_sha 48、no_input_sha 48、no_race_binding 48、no_rev_binding 48 |
| EXACT_2HEAD | 60 | 12 | no_formula_sha 48、no_input_sha 48、no_race_binding 48、no_rev_binding 48 |
| EXACT_UNIV_FILL | 60 | 12 | no_formula_sha 48、no_input_sha 48、no_race_binding 48、no_rev_binding 48 |
| KCP_ABLATE_brs | 12 | 12 | — |
| KCP_ABLATE_brs_FULL | 12 | 12 | — |
| KCP_ABLATE_bta_FULL | 12 | 12 | — |
| KCP_ABLATE_mpa | 12 | 12 | — |
| KCP_ABLATE_wda | 12 | 12 | — |
| MKT30 | 60 | 12 | no_formula_sha 48、no_input_sha 48、no_race_binding 48、no_rev_binding 48 |
| MKT30_PICKS | 60 | 12 | no_formula_sha 48、no_input_sha 48、no_race_binding 48、no_rev_binding 48 |
| MKT50 | 60 | 12 | no_formula_sha 48、no_input_sha 48、no_race_binding 48、no_rev_binding 48 |
| MKT50_CLOSE | 48 | 12 | no_formula_sha 36、no_input_sha 36、no_race_binding 36、no_rev_binding 36 |
| MKT_PLACE50 | 48 | 12 | no_formula_sha 36、no_input_sha 36、no_race_binding 36、no_rev_binding 36 |
| NEP_TRIM | 12 | 12 | — |
| NOMKT | 60 | 12 | no_formula_sha 48、no_input_sha 48、no_race_binding 48、no_rev_binding 48 |
| NOPOS | 60 | 12 | no_formula_sha 48、no_input_sha 48、no_race_binding 48、no_rev_binding 48 |
| PICKS | 60 | 12 | no_formula_sha 48、no_input_sha 48、no_race_binding 48、no_rev_binding 48 |
| POS_NOBACK | 60 | 12 | no_formula_sha 48、no_input_sha 48、no_race_binding 48、no_rev_binding 48 |
| SBO0 | 60 | 12 | no_formula_sha 48、no_input_sha 48、no_race_binding 48、no_rev_binding 48 |
| SBO60 | 60 | 12 | no_formula_sha 48、no_input_sha 48、no_race_binding 48、no_rev_binding 48 |
| SECOND_SPLIT | 12 | 12 | — |
| SINGLE_A | 60 | 12 | no_formula_sha 48、no_input_sha 48、no_race_binding 48、no_rev_binding 48 |
| SINGLE_B | 60 | 12 | no_formula_sha 48、no_input_sha 48、no_race_binding 48、no_rev_binding 48 |
| SINGLE_C | 60 | 12 | no_formula_sha 48、no_input_sha 48、no_race_binding 48、no_rev_binding 48 |
| TRACKFIT | 60 | 12 | no_formula_sha 48、no_input_sha 48、no_race_binding 48、no_rev_binding 48 |

## KCP-BAN 指数の成分の識別力（毎晩更新）

0.5＝識別なし。100R 以上で 3着内 AUC が 0.55 未満の成分は、重みを0にする影の候補（KCP_ABLATE_*）を自動登録（同時に最大3本）。pop は人気の基準線。

| 成分 | R | 3着内 AUC | 1着 AUC |
|---|---|---|---|
| pop | 116 | 0.672 | 0.707 |
| bsi | 84 | 0.662 | 0.64 |
| place_score | 117 | 0.64 | 0.662 |
| tpi | 117 | 0.637 | 0.658 |
| win_score | 117 | 0.627 | 0.649 |
| isv | 84 | 0.579 | 0.584 |
| bta | 117 | 0.564 | 0.573 |
| cci | 115 | 0.563 | 0.582 |
| bwl | 8 | 0.556 | 0.496 |
| jbr | 114 | 0.532 | 0.518 |
| cpu | 26 | 0.525 | 0.52 |
| lis | 62 | 0.524 | 0.522 |
| front_bonus | 106 | 0.523 | 0.561 |
| mpa | 115 | 0.506 | 0.488 |
| wda | 115 | 0.505 | 0.507 |
| brs | 115 | 0.488 | 0.518 |
| dcr | 4 | 0.482 | 0.253 |

## KIEP-BAN 成分の健康診断（毎晩更新）

117R。単調性＝レース内で上位・中位・下位の3群に分けた3着内率（上位≥中位≥下位なら単調）。欠損率＝値の無い馬の割合。

| 成分 | 判定R | 欠損率 | 上位 | 中位 | 下位 | 単調 |
|---|---|---|---|---|---|---|
| brs | 115 | 0.0 | 0.316 | 0.29 | 0.346 | × |
| bsi | 84 | 0.0 | 0.452 | 0.281 | 0.176 | ○ |
| bta | 117 | 0.0 | 0.374 | 0.299 | 0.253 | ○ |
| bwl | 8 | 0.0 | None | 0.348 | 0.111 |  |
| cci | 115 | 0.0 | 0.377 | 0.294 | 0.25 | ○ |
| cpu | 26 | 0.0 | 0.3 | 0.326 | 0.237 | × |
| dcr | 4 | 0.0 | 0.353 | 0.25 | 0.364 | × |
| front_bonus | 106 | 0.0 | 0.348 | 0.3 | 0.308 | × |
| isv | 84 | 0.0 | 0.364 | 0.333 | 0.233 | ○ |
| jbr | 114 | 0.0 | 0.363 | 0.296 | 0.281 | ○ |
| lis | 62 | 0.0 | 0.351 | 0.293 | 0.455 | × |
| mpa | 115 | 0.0 | 0.314 | 0.331 | 0.293 | × |
| place_score | 117 | 0.0 | 0.434 | 0.281 | 0.199 | ○ |
| pop | 115 | 0.011 | 0.478 | 0.25 | 0.176 | ○ |
| tpi | 117 | 0.0 | 0.427 | 0.299 | 0.19 | ○ |
| wda | 115 | 0.0 | 0.313 | 0.322 | 0.301 | × |
| win_score | 117 | 0.0 | 0.41 | 0.299 | 0.211 | ○ |

- 重複（平均順位相関 |0.6| 以上）: wda~front_bonus 0.614
- 情報源の取得率: keibabook 1.0、kintaro 1.0、official 0.103、sbo 1.0

## KDP・KSP・KAP（毎晩更新、証拠のみ）

KDP レースの型（1着の点の上位差 4 以上で区切る、11/26 事前固定）

| 型 | R | 勝ち馬W内 | ◎1着 | 三連複 | 三連単 | 回収率 |
|---|---|---|---|---|---|---|
| 混戦 | 28 | 19 | 5 | 8 | 1 | 66.5% |
| 一強 | 53 | 35 | 14 | 24 | 4 | 89.7% |
| 三強 | 17 | 11 | 4 | 2 | 1 | 35.1% |
| 二強 | 19 | 10 | 4 | 6 | 2 | 44.4% |

KSP 仮想精算（117R・10開催日）: 回収率 68.8%（最高1本除く 57.8%・3本除く 46.2%）、純損益 -103,170円、最大ドローダウン 126,930円（109R）、連続不的中 最長 8R、的中赤字 19/40R
- 過去10開催日の日次損益を復元抽出した仮想の分布（予測ではない）：仮想資金 100,000円で 30開催日 → 損益の中央値 -312,440円、5% VaR 430,940円、CVaR 459,418円、途中で資金が尽きる割合 0.998

KAP 環境変化の検知: FLAGGED（直近36R 対 それ以前81R、回収率 81.7%→39.8%、検知: CONCEPT:brs 0.521→0.416、CONCEPT:bta 0.605→0.47、CONCEPT:bwl 0.534→0.621、CONCEPT:mpa 0.472→0.58、CONCEPT:tpi 0.664→0.575、CONCEPT:win_score 0.659→0.555）

## KAG-BAN 三チーム統治（Blue・Red・Purple、毎晩更新）

発走前に凍結した記録だけで Red が機械反証（LEVEL-1、規則は 11/27 事前固定）。結果後に、その指摘が実際の最初の断線と同じ層だったか（当たり）を数える。本番は変えない。ChatGPT による独立反証（LEVEL-3）は Drive の記録を使い、応答と Owner 判断は改善の記録に残す。

| 指摘 | 層 | 件数 | 当たり | 当たり率 | 基準率 | 倍率 |
|---|---|---|---|---|---|---|
| C1_MULTI_W_SINGLE_HEAD | RED-4 | 83 | 17 | 0.205 | 0.202 | 1.01 |
| C2_HEAVY_COMPRESSION | RED-4 | 4 | 2 | 0.5 | 0.202 | 2.48 |
| C3_HUB_ALL_TRIO | RED-4 | 80 | 60 | 0.75 | 0.738 | 1.02 |
| P1_FAVORITE_OUT_OF_W | RED-2 | 16 | 9 | 0.562 | 0.405 | 1.39 |
| P2_LOW_DISCRIMINATION | RED-2 | 14 | 8 | 0.571 | 0.607 | 0.94 |
| R2_MARKET_TOP3_NO_ROLE | RED-3 | 36 | 24 | 0.667 | 0.738 | 0.9 |

倍率＝当たり率÷基準率（指摘の有無に関係なく、その層で断線したレースの割合）。1前後の指摘は見分ける力が無く、100R 以上でそうなら RED-5 で REJECT-WITH-REASON の候補（規則を変えるときは新しい版として登録）。

- 指摘のあったレースの断線率 0.94（83R） 対 指摘の無いレース 1.0（1R）
- RED-5 Meta: 影の候補 34本、30R 以上本番と同じ券面のままの候補 なし、同じ設定の重複 なし
- 算式の版（formula_ledger.json）: 705d64da8208（2026-12-05 から、記録 2 版）

## 履歴

- 2026-11-22T20:27+09:00 REGISTERED AUTO_SBO_SHARE_0.15
- 2026-11-22T20:27+09:00 REGISTERED AUTO_SBO_SHARE_0.45
- 2026-11-22T20:27+09:00 REGISTERED AUTO_MARKET_W_0.15
- 2026-11-22T20:27+09:00 REGISTERED AUTO_PICKS_W_0.75
- 2026-11-22T20:27+09:00 REGISTERED AUTO_SCORE_win_brs0.0
- 2026-11-28T23:10+09:00 OWNER_REJECTED EXACT_BY_W
- 2026-11-28T23:10+09:00 OWNER_REJECTED AXIS2_EXACT_BY_W
- 2026-11-29T23:30+09:00 OWNER_REJECTED EXACT_UNIV
- 2026-12-02T19:30+09:00 OWNER_REJECTED EXACT_BY_W_FILL
- 2026-12-05T00:30+09:00 OWNER_REJECTED FD_MAJORITY
- 2026-12-06T20:13+09:00 REGISTERED KCP_ABLATE_mpa
- 2026-12-06T20:13+09:00 REGISTERED KCP_ABLATE_brs
- 2026-12-06T20:13+09:00 REGISTERED KCP_ABLATE_wda
- 2026-12-12T20:13+09:00 PROMOTED MKT50

引退・不採用の候補も registry に残す。新しい候補は本番の近傍から自動で、P1仮説からは毎晩の作業で登録する。
