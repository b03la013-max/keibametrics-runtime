# 地方版 2026-12-13 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 13／PAPER PFS 49.5%／正式推薦 PFS 40.9%
- 第一失敗：{'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 5, 'NONE': 2, 'PREDICTION_ROLE_P2': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 5 | 54.7 | 42.5 | {'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_W': 2, 'NONE': 1} |
| KOC | 4 | 57.5 | 10.9 | {'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 1} |
| SAG | 4 | 31.8 | 68.8 | {'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 2, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 32R／PAPER発走前送信 19／正式試行 19・発走前送信 19（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 19／Signed FINAL 19／KRS5000 19／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 49.5%／正式推薦 40.9%／実購入なし
5. Learning：RESULT署名検証 15／学習状態保存 15／前Raceの学習状態を結合した正式Race 19（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 13 | 61.5% | 69.2% | 61.5% | 23.1% | 15.4% | 15.4% | 38.5% | 1.85 |
| 正式推薦 | 13 | 38.5% | 61.5% | 61.5% | 92.3% | 100.0% | 61.5% | 38.5% | 1.69 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中61.5%（無作為11.5%、差+50.0）／P2 平均1.0頭 的中23.1%（無作為11.5%、差+11.6）／P3 平均1.0頭 的中15.4%（無作為11.5%、差+3.9）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中61.5%（無作為34.5%、差+27.0）／P2 平均6.0頭 的中92.3%（無作為69.0%、差+23.3）／P3 平均8.85頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 19.46/40（選択性補正込み）・能力順位 14.8/20（13R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.79/40（選択性補正込み）・能力順位 13.96/20（13R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（11.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）3R・着順まで的中 2R／的中 6R のうち的中赤字 3R／損益分岐の倍率 平均 8.4倍／同じ点数を無作為に選んだ場合の期待PFS 36.6%（同じ13Rの実績 49.5%）／券種別 EXACTA 6点 PFS 93.3%／TRIFECTA 16点 PFS 83.8%／TRIO 65点 PFS 39.2%／WIDE 22点 PFS 43.2%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 37.1% 的中赤字 0/1／SOLID 9R PFS 53.8% 的中赤字 3/5／市場ミラーとの差 13R：実績 49.5% − ミラー 68.3% = Δ -18.7pt（95%区間 -68.4〜15.8、最高1R除き -31.6pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（13R）／組だけ的中（三連単は外れ）1R・着順まで的中 5R／的中 7R のうち的中赤字 5R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 15.2%（同じ13Rの実績 40.9%）／券種別 EXACTA 166点 PFS 38.7%／TRIFECTA 224点 PFS 42.5%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 35.5% 的中赤字 2/2／SOLID 9R PFS 43.3% 的中赤字 3/5／市場ミラーとの差 13R：実績 40.9% − ミラー 45.6% = Δ -4.7pt（95%区間 -39.9〜28.4、最高1R除き -5.1pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、13R×3券種）：購入 9／予算で削除 0／予想で除外 8／未生成・券種なし 22／役割馬の行き先 {'PURCHASED': 39}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、13R×3券種）：購入 12／予算で削除 2／予想で除外 12／未生成・券種なし 13／役割馬の行き先 {'PURCHASED': 78, 'BUDGET_COMPRESSED': 37}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 5R、2着が P2 役割 3R）：STATIC 3/8（平均3.12位）／STYLE_COND 4/8（平均3.0位） 救済1・喪失0／MARKET_COND 2/8（平均2.38位） 救済2・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 5R、2着が P2 役割 7R）：STATIC 7/8（平均2.88位）／STYLE_COND 7/8（平均3.0位） 救済0・喪失0／MARKET_COND 8/8（平均2.12位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 5 | 15,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 5 | 6,660 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 13 | 24,660 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
