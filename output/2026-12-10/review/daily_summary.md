# 地方版 2026-12-10 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 16／PAPER PFS 45.7%／正式推薦 PFS 68.9%
- 第一失敗：{'PREDICTION_ROLE_W': 8, 'NONE': 4, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 3 | 84.0 | 126.2 | {'PREDICTION_ROLE_W': 1, 'NONE': 1, 'CAPITAL_EFFICIENCY': 1} |
| NGY | 3 | 52.9 | 76.4 | {'PREDICTION_ROLE_W': 2, 'NONE': 1} |
| SON | 10 | 29.5 | 49.4 | {'PREDICTION_ROLE_W': 5, 'NONE': 2, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 22／正式試行 22・発走前送信 22（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 22／Signed FINAL 22／KRS5000 22／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 45.7%／正式推薦 68.9%／実購入なし
5. Learning：RESULT署名検証 16／学習状態保存 16／前Raceの学習状態を結合した正式Race 22（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 16 | 31.2% | 50.0% | 31.2% | 31.2% | 18.8% | 12.5% | 25.0% | 1.62 |
| 正式推薦 | 16 | 25.0% | 50.0% | 50.0% | 75.0% | 100.0% | 50.0% | 25.0% | 1.25 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中31.2%（無作為10.0%、差+21.3）／P2 平均1.0頭 的中31.2%（無作為10.0%、差+21.3）／P3 平均1.0頭 的中18.8%（無作為10.0%、差+8.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中50.0%（無作為29.9%、差+20.1）／P2 平均6.0頭 的中75.0%（無作為59.8%、差+15.2）／P3 平均10.31頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.38/40（選択性補正込み）・能力順位 13.82/20（16R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.29/40（選択性補正込み）・能力順位 12.49/20（16R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,100円（8.4%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）3R・着順まで的中 1R／的中 5R のうち的中赤字 1R／損益分岐の倍率 平均 8.2倍／同じ点数を無作為に選んだ場合の期待PFS 88.7%（同じ16Rの実績 45.7%）／券種別 EXACTA 8点 PFS 32.5%／TRIFECTA 16点 PFS 38.1%／TRIO 80点 PFS 35.8%／WIDE 26点 PFS 86.9%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 5R PFS 105.3% 的中赤字 0/3／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 9R PFS 27.2% 的中赤字 1/2／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 15R：実績 48.3% − ミラー 40.6% = Δ 7.7pt（95%区間 -19.3〜43.9、最高1R除き -5.6pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（16R）／組だけ的中（三連単は外れ）0R・着順まで的中 4R／的中 6R のうち的中赤字 2R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 90.4%（同じ16Rの実績 68.9%）／券種別 EXACTA 194点 PFS 78.7%／TRIFECTA 286点 PFS 62.2%／荒れ度（発走前・1番人気オッズ）MID 5R PFS 137.8% 的中赤字 1/3／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 9R PFS 45.9% 的中赤字 1/3／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 15R：実績 73.5% − ミラー 48.7% = Δ 24.7pt（95%区間 -8.1〜78.7、最高1R除き 26.5pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、16R×3券種）：購入 6／予算で削除 0／予想で除外 15／未生成・券種なし 27／役割馬の行き先 {'PURCHASED': 48}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、16R×3券種）：購入 10／予算で削除 2／予想で除外 20／未生成・券種なし 16／役割馬の行き先 {'BUDGET_COMPRESSED': 69, 'PURCHASED': 96}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 11R、2着が P2 役割 2R）：STATIC 2/5（平均2.6位）／STYLE_COND 2/5（平均2.6位） 救済0・喪失0／MARKET_COND 2/5（平均2.6位） 救済0・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 8R、2着が P2 役割 6R）：STATIC 7/8（平均3.25位）／STYLE_COND 6/8（平均3.38位） 救済0・喪失1／MARKET_COND 7/8（平均3.12位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 8 | 24,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:HIT_BUT_LOSS | P1 | 2 | 4,720 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 16 | 34,720 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
