# 地方版 2027-01-02 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 32／PAPER PFS 28.8%／正式推薦 PFS 57.2%
- 第一失敗：{'CAPITAL_EFFICIENCY': 14, 'NONE': 3, 'PREDICTION_ROLE_W': 13, 'TICKET_SELECTION': 2}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：4R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 11 | 40.9 | 111.0 | {'CAPITAL_EFFICIENCY': 2, 'NONE': 3, 'PREDICTION_ROLE_W': 6} |
| NGY | 9 | 24.7 | 35.4 | {'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 4, 'TICKET_SELECTION': 2} |
| SON | 12 | 19.9 | 24.2 | {'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_W': 4} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 34／正式試行 34・発走前送信 34（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 34／Signed FINAL 34／KRS5000 34／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 28.8%／正式推薦 57.2%／実購入なし
5. Learning：RESULT署名検証 33／学習状態保存 33／前Raceの学習状態を結合した正式Race 34（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 32 | 25.0% | 59.4% | 25.0% | 18.8% | 21.9% | 0.0% | 21.9% | 1.53 |
| 正式推薦 | 32 | 28.1% | 59.4% | 59.4% | 87.5% | 100.0% | 81.2% | 28.1% | 1.59 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中25.0%（無作為8.7%、差+16.3）／P2 平均1.0頭 的中18.8%（無作為8.7%、差+10.0）／P3 平均1.0頭 的中21.9%（無作為8.7%、差+13.2）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中59.4%（無作為26.2%、差+33.2）／P2 平均6.0頭 的中87.5%（無作為52.3%、差+35.2）／P3 平均11.62頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.81/40（選択性補正込み）・能力順位 14.17/20（32R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.94/40（選択性補正込み）・能力順位 14.73/20（32R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（2.4%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）7R・着順まで的中 0R／的中 7R のうち的中赤字 1R／損益分岐の倍率 平均 7.7倍／同じ点数を無作為に選んだ場合の期待PFS 41.0%（同じ32Rの実績 28.8%）／券種別 EXACTA 7点 PFS 0.0%／TRIFECTA 8点 PFS 0.0%／TRIO 172点 PFS 31.9%／WIDE 58点 PFS 28.1%／WIN 2点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 21R PFS 32.8% 的中赤字 0/4／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 9R PFS 22.4% 的中赤字 0/2／UNKNOWN 1R PFS 35.7% 的中赤字 1/1／市場ミラーとの差 31R：実績 28.6% − ミラー 16.6% = Δ 12.0pt（95%区間 -8.9〜37.5、最高1R除き 5.7pt）／市場ミラー対象外 1/32R（2027-01-02:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）32R：COMPUTED 1R・PARTIAL 31R、Q_min 平均 0.0・回収割れの決着を含む 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 2R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 19R、NO_PRE_RACE_ODDS_WIDE 29R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（32R）／組だけ的中（三連単は外れ）6R・着順まで的中 9R／的中 21R のうち的中赤字 18R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 36.4%（同じ32Rの実績 57.2%）／券種別 EXACTA 606点 PFS 68.0%／TRIFECTA 1314点 PFS 52.2%／荒れ度（発走前・1番人気オッズ）MID 21R PFS 74.9% 的中赤字 10/13／OPEN 1R PFS 22.7% 的中赤字 1/1／SOLID 9R PFS 25.0% 的中赤字 6/6／UNKNOWN 1R PFS 9.8% 的中赤字 1/1／市場ミラーとの差 31R：実績 58.7% − ミラー 38.8% = Δ 19.8pt（95%区間 -35.1〜95.0、最高1R除き -10.8pt）／市場ミラー対象外 1/32R（2027-01-02:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）32R：COMPUTED 10R・PARTIAL 15R・UNKNOWN 7R、Q_min 平均 0.009・回収割れの決着を含む 10R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 22R、NO_PRE_RACE_ODDS_TRIFECTA 14R）
- PAPER 実着順の組の行き先（B1・証拠のみ、32R×3券種）：購入 7／予算で削除 0／予想で除外 29／未生成・券種なし 60／役割馬の行き先 {'PURCHASED': 96}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、32R×3券種）：購入 30／予算で削除 15／予想で除外 21／未生成・券種なし 30／役割馬の行き先 {'PURCHASED': 260, 'BUDGET_COMPRESSED': 112}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 24R、2着が P2 役割 2R）：STATIC 2/8（平均2.88位）／STYLE_COND 2/8（平均3.12位） 救済0・喪失0／MARKET_COND 0/7（平均4.0位） 救済0・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 19R／W外 13R、2着が P2 役割 19R）：STATIC 19/19（平均2.0位）／STYLE_COND 19/19（平均2.26位） 救済0・喪失0／MARKET_COND 16/18（平均3.17位） 救済0・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 18 | 66,850 | RECURRING |
| P1:ROLE_W_MISS | P1 | 13 | 68,580 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 2 | 12,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 32 | 132,850 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
