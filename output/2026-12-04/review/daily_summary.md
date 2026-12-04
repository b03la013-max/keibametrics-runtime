# 地方版 2026-12-04 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 31／PAPER PFS 57.6%／正式推薦 PFS 197.4%
- 第一失敗：{'CAPITAL_EFFICIENCY': 14, 'PREDICTION_ROLE_W': 11, 'NONE': 6}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 12 | 52.2 | 119.7 | {'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_W': 4, 'NONE': 1} |
| OHI | 7 | 29.3 | 129.7 | {'PREDICTION_ROLE_W': 2, 'NONE': 2, 'CAPITAL_EFFICIENCY': 3} |
| SON | 12 | 82.7 | 314.5 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 4, 'NONE': 3} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 32／正式試行 32・発走前送信 32（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 32／Signed FINAL 32／KRS5000 32／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 57.6%／正式推薦 197.4%／実購入なし
5. Learning：RESULT署名検証 31／学習状態保存 31／前Raceの学習状態を結合した正式Race 32（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 31 | 29.0% | 64.5% | 29.0% | 19.4% | 25.8% | 6.5% | 35.5% | 1.84 |
| 正式推薦 | 31 | 32.3% | 64.5% | 64.5% | 87.1% | 100.0% | 77.4% | 45.2% | 1.65 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中29.0%（無作為10.7%、差+18.4）／P2 平均1.0頭 的中19.4%（無作為10.7%、差+8.7）／P3 平均1.0頭 的中25.8%（無作為10.7%、差+15.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中64.5%（無作為32.0%、差+32.5）／P2 平均5.94頭 的中87.1%（無作為62.7%、差+24.4）／P3 平均9.94頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.84/40（選択性補正込み）・能力順位 14.13/20（31R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.08/40（選択性補正込み）・能力順位 13.63/20（31R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（7.3%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）11R・着順まで的中 0R／的中 16R のうち的中赤字 11R／損益分岐の倍率 平均 7.9倍／同じ点数を無作為に選んだ場合の期待PFS 68.1%（同じ31Rの実績 57.6%）／券種別 EXACTA 13点 PFS 53.1%／TRIFECTA 24点 PFS 0.0%／TRIO 157点 PFS 66.3%／WIDE 50点 PFS 61.2%／WIN 2点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 14R PFS 88.3% 的中赤字 4/7／OPEN 2R PFS 0.0% 的中赤字 0/0／SOLID 13R PFS 38.5% 的中赤字 6/8／UNKNOWN 2R PFS 47.0% 的中赤字 1/1／市場ミラーとの差 29R：実績 58.7% − ミラー 61.0% = Δ -2.4pt（95%区間 -68.5〜67.9、最高1R除き -26.5pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（31R）／組だけ的中（三連単は外れ）8R・着順まで的中 14R／的中 24R のうち的中赤字 16R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 102.0%（同じ31Rの実績 197.4%）／券種別 EXACTA 576点 PFS 184.2%／TRIFECTA 1283点 PFS 203.4%／荒れ度（発走前・1番人気オッズ）MID 14R PFS 118.5% 的中赤字 6/11／OPEN 2R PFS 1546.5% 的中赤字 0/1／SOLID 13R PFS 102.4% 的中赤字 9/11／UNKNOWN 2R PFS 17.5% 的中赤字 1/1／市場ミラーとの差 28R：実績 216.1% − ミラー 45.3% = Δ 170.7pt（95%区間 10.4〜433.3、最高1R除き 62.4pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、31R×3券種）：購入 13／予算で削除 0／予想で除外 26／未生成・券種なし 54／役割馬の行き先 {'PURCHASED': 93}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、31R×3券種）：購入 35／予算で削除 9／予想で除外 18／未生成・券種なし 31／役割馬の行き先 {'PURCHASED': 232, 'BUDGET_COMPRESSED': 76}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 22R、2着が P2 役割 3R）：STATIC 3/9（平均2.33位）／STYLE_COND 4/9（平均2.33位） 救済1・喪失0／MARKET_COND 3/8（平均2.88位） 救済2・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 20R／W外 11R、2着が P2 役割 20R）：STATIC 20/20（平均2.65位）／STYLE_COND 20/20（平均2.65位） 救済0・喪失0／MARKET_COND 17/19（平均2.95位） 救済0・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 16 | 65,480 | RECURRING |
| P1:ROLE_W_MISS | P1 | 11 | 51,620 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 31 | 107,480 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 3 | 9,690 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
