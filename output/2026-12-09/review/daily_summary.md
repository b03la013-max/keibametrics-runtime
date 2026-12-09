# 地方版 2026-12-09 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 16／PAPER PFS 6.8%／正式推薦 PFS 47.1%
- 第一失敗：{'PREDICTION_ROLE_W': 6, 'PREDICTION_ROLE_P2': 5, 'CAPITAL_EFFICIENCY': 3, 'NONE': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| MIZ | 7 | 0.0 | 73.2 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 1, 'NONE': 1} |
| NGY | 1 | 0.0 | 0.0 | {'PREDICTION_ROLE_W': 1} |
| SON | 8 | 14.1 | 30.2 | {'PREDICTION_ROLE_P2': 2, 'NONE': 1, 'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 23／正式試行 23・発走前送信 23（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 23／Signed FINAL 23／KRS5000 23／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 6.8%／正式推薦 47.1%／実購入なし
5. Learning：RESULT署名検証 16／学習状態保存 16／前Raceの学習状態を結合した正式Race 23（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 16 | 25.0% | 62.5% | 25.0% | 12.5% | 31.2% | 18.8% | 12.5% | 1.44 |
| 正式推薦 | 16 | 25.0% | 62.5% | 62.5% | 62.5% | 100.0% | 62.5% | 25.0% | 1.38 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中25.0%（無作為9.8%、差+15.2）／P2 平均1.0頭 的中12.5%（無作為9.8%、差+2.7）／P3 平均1.0頭 的中31.2%（無作為9.8%、差+21.4）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中62.5%（無作為29.5%、差+33.0）／P2 平均6.0頭 的中62.5%（無作為59.0%、差+3.5）／P3 平均10.38頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.0/40（選択性補正込み）・能力順位 12.83/20（16R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.45/40（選択性補正込み）・能力順位 12.77/20（16R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（12.3%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）2R・着順まで的中 0R／的中 2R のうち的中赤字 2R／損益分岐の倍率 平均 9.1倍／同じ点数を無作為に選んだ場合の期待PFS 54.5%（同じ16Rの実績 6.8%）／券種別 EXACTA 15点 PFS 0.0%／TRIFECTA 24点 PFS 0.0%／TRIO 84点 PFS 9.8%／WIDE 20点 PFS 0.0%／WIN 3点 PFS 56.7%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 10.1% 的中赤字 2/2／SOLID 1R PFS 0.0% 的中赤字 0/0／UNKNOWN 2R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 14R：実績 8.7% − ミラー 29.2% = Δ -20.5pt（95%区間 -48.4〜-1.8、最高1R除き -22.3pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（16R）／組だけ的中（三連単は外れ）2R・着順まで的中 4R／的中 5R のうち的中赤字 3R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 34.6%（同じ16Rの実績 47.1%）／券種別 EXACTA 240点 PFS 34.8%／TRIFECTA 720点 PFS 51.2%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 58.0% 的中赤字 3/5／SOLID 1R PFS 0.0% 的中赤字 0/0／UNKNOWN 2R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 14R：実績 53.9% − ミラー 64.8% = Δ -10.9pt（95%区間 -108.3〜89.0、最高1R除き -46.7pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、16R×3券種）：購入 2／予算で削除 0／予想で除外 23／未生成・券種なし 23／役割馬の行き先 {'PURCHASED': 48}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、16R×3券種）：購入 9／予算で削除 2／予想で除外 22／未生成・券種なし 15／役割馬の行き先 {'PURCHASED': 121, 'BUDGET_COMPRESSED': 45}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 4R／W外 12R、2着が P2 役割 0R）：STATIC 0/4（平均4.5位）／STYLE_COND 0/4（平均4.25位） 救済0・喪失0／MARKET_COND 1/3（平均3.67位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 6R、2着が P2 役割 5R）：STATIC 8/10（平均4.6位）／STYLE_COND 8/10（平均4.6位） 救済0・喪失0／MARKET_COND 8/9（平均2.78位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 6 | 36,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 5 | 30,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 3 | 13,190 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 16 | 79,190 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
