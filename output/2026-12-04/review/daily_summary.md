# 地方版 2026-12-04 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 30／PAPER PFS 54.6%／正式推薦 PFS 201.4%
- 第一失敗：{'CAPITAL_EFFICIENCY': 13, 'PREDICTION_ROLE_W': 11, 'NONE': 6}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 12 | 52.2 | 119.7 | {'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_W': 4, 'NONE': 1} |
| OHI | 6 | 12.2 | 138.5 | {'PREDICTION_ROLE_W': 2, 'NONE': 2, 'CAPITAL_EFFICIENCY': 2} |
| SON | 12 | 82.7 | 314.5 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 4, 'NONE': 3} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 31／正式試行 31・発走前送信 31（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 31／Signed FINAL 31／KRS5000 31／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 54.6%／正式推薦 201.4%／実購入なし
5. Learning：RESULT署名検証 30／学習状態保存 30／前Raceの学習状態を結合した正式Race 31（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 30 | 30.0% | 63.3% | 30.0% | 20.0% | 26.7% | 6.7% | 33.3% | 1.83 |
| 正式推薦 | 30 | 30.0% | 63.3% | 63.3% | 86.7% | 100.0% | 76.7% | 43.3% | 1.67 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中30.0%（無作為10.3%、差+19.7）／P2 平均1.0頭 的中20.0%（無作為10.3%、差+9.7）／P3 平均1.0頭 的中26.7%（無作為10.3%、差+16.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中63.3%（無作為31.0%、差+32.3）／P2 平均5.97頭 的中86.7%（無作為61.4%、差+25.2）／P3 平均10.1頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.0/40（選択性補正込み）・能力順位 14.21/20（30R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.32/40（選択性補正込み）・能力順位 13.74/20（30R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（7.5%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）10R・着順まで的中 0R／的中 15R のうち的中赤字 11R／損益分岐の倍率 平均 8.0倍／同じ点数を無作為に選んだ場合の期待PFS 67.4%（同じ30Rの実績 54.6%）／券種別 EXACTA 13点 PFS 53.1%／TRIFECTA 24点 PFS 0.0%／TRIO 152点 PFS 62.2%／WIDE 49点 PFS 60.4%／WIN 2点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 14R PFS 88.3% 的中赤字 4/7／OPEN 2R PFS 0.0% 的中赤字 0/0／SOLID 12R PFS 30.5% 的中赤字 6/7／UNKNOWN 2R PFS 47.0% 的中赤字 1/1／市場ミラーとの差 28R：実績 55.4% − ミラー 58.3% = Δ -2.9pt（95%区間 -71.2〜67.5、最高1R除き -27.7pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（30R）／組だけ的中（三連単は外れ）8R・着順まで的中 13R／的中 23R のうち的中赤字 15R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 103.5%（同じ30Rの実績 201.4%）／券種別 EXACTA 561点 PFS 187.2%／TRIFECTA 1239点 PFS 207.8%／荒れ度（発走前・1番人気オッズ）MID 14R PFS 118.5% 的中赤字 6/11／OPEN 2R PFS 1546.5% 的中赤字 0/1／SOLID 12R PFS 104.6% 的中赤字 8/10／UNKNOWN 2R PFS 17.5% 的中赤字 1/1／市場ミラーとの差 27R：実績 221.2% − ミラー 44.2% = Δ 177.0pt（95%区間 9.6〜455.9、最高1R除き 64.8pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、30R×3券種）：購入 12／予算で削除 0／予想で除外 26／未生成・券種なし 52／役割馬の行き先 {'PURCHASED': 90}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、30R×3券種）：購入 33／予算で削除 9／予想で除外 18／未生成・券種なし 30／役割馬の行き先 {'PURCHASED': 227, 'BUDGET_COMPRESSED': 76}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 21R、2着が P2 役割 3R）：STATIC 3/9（平均2.33位）／STYLE_COND 4/9（平均2.33位） 救済1・喪失0／MARKET_COND 3/8（平均2.88位） 救済2・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 19R／W外 11R、2着が P2 役割 19R）：STATIC 19/19（平均2.58位）／STYLE_COND 19/19（平均2.58位） 救済0・喪失0／MARKET_COND 16/18（平均3.0位） 救済0・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 15 | 64,050 | RECURRING |
| P1:ROLE_W_MISS | P1 | 11 | 51,620 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 30 | 106,050 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 3 | 9,690 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
