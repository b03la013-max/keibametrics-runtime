# 地方版 2026-12-10 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 14／PAPER PFS 38.3%／正式推薦 PFS 75.7%
- 第一失敗：{'PREDICTION_ROLE_W': 8, 'NONE': 4, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 2 | 102.1 | 174.8 | {'PREDICTION_ROLE_W': 1, 'NONE': 1} |
| NGY | 3 | 52.9 | 76.4 | {'PREDICTION_ROLE_W': 2, 'NONE': 1} |
| SON | 9 | 21.9 | 53.4 | {'PREDICTION_ROLE_W': 5, 'NONE': 2, 'PREDICTION_ROLE_P2': 2} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 19／正式試行 19・発走前送信 19（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 19／Signed FINAL 19／KRS5000 19／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 38.3%／正式推薦 75.7%／実購入なし
5. Learning：RESULT署名検証 14／学習状態保存 14／前Raceの学習状態を結合した正式Race 19（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 14 | 21.4% | 42.9% | 21.4% | 28.6% | 14.3% | 7.1% | 14.3% | 1.43 |
| 正式推薦 | 14 | 21.4% | 42.9% | 42.9% | 71.4% | 100.0% | 42.9% | 21.4% | 1.07 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中21.4%（無作為10.1%、差+11.3）／P2 平均1.0頭 的中28.6%（無作為10.1%、差+18.5）／P3 平均1.0頭 的中14.3%（無作為10.1%、差+4.2）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中42.9%（無作為30.2%、差+12.6）／P2 平均6.0頭 的中71.4%（無作為60.5%、差+10.9）／P3 平均10.21頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.79/40（選択性補正込み）・能力順位 13.18/20（14R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.02/40（選択性補正込み）・能力順位 11.81/20（14R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 500円（4.6%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）2R・着順まで的中 0R／的中 3R のうち的中赤字 0R／損益分岐の倍率 平均 7.7倍／同じ点数を無作為に選んだ場合の期待PFS 106.8%（同じ14Rの実績 38.3%）／券種別 EXACTA 5点 PFS 0.0%／TRIFECTA 8点 PFS 0.0%／TRIO 70点 PFS 29.0%／WIDE 24点 PFS 87.9%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 104.5% 的中赤字 0/2／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 8R PFS 17.1% 的中赤字 0/1／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 13R：実績 41.0% − ミラー 37.6% = Δ 3.4pt（95%区間 -25.5〜44.4、最高1R除き -13.4pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（14R）／組だけ的中（三連単は外れ）0R・着順まで的中 3R／的中 4R のうち的中赤字 0R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 103.0%（同じ14Rの実績 75.7%）／券種別 EXACTA 170点 PFS 85.8%／TRIFECTA 250点 PFS 68.8%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 168.8% 的中赤字 0/2／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 8R PFS 48.0% 的中赤字 0/2／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 13R：実績 81.5% − ミラー 52.9% = Δ 28.5pt（95%区間 -8.7〜83.5、最高1R除き 30.9pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、14R×3券種）：購入 2／予算で削除 0／予想で除外 15／未生成・券種なし 25／役割馬の行き先 {'PURCHASED': 42}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、14R×3券種）：購入 7／予算で削除 1／予想で除外 20／未生成・券種なし 14／役割馬の行き先 {'BUDGET_COMPRESSED': 59, 'PURCHASED': 84}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 3R／W外 11R、2着が P2 役割 1R）：STATIC 1/3（平均3.33位）／STYLE_COND 1/3（平均3.33位） 救済0・喪失0／MARKET_COND 1/3（平均3.33位） 救済0・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 6R／W外 8R、2着が P2 役割 4R）：STATIC 5/6（平均4.0位）／STYLE_COND 4/6（平均4.17位） 救済0・喪失1／MARKET_COND 5/6（平均3.67位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 8 | 24,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 14 | 30,000 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
