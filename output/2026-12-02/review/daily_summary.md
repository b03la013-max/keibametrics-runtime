# 地方版 2026-12-02 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 29／PAPER PFS 57.7%／正式推薦 PFS 34.9%
- 第一失敗：{'CAPITAL_EFFICIENCY': 12, 'PREDICTION_ROLE_P2': 5, 'PREDICTION_ROLE_W': 11, 'NONE': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 12 | 35.0 | 37.0 | {'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 4} |
| OHI | 5 | 43.9 | 28.8 | {'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_P2': 1} |
| SON | 12 | 87.8 | 35.3 | {'PREDICTION_ROLE_W': 4, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 5, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 31／正式試行 31・発走前送信 31（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 31／Signed FINAL 31／KRS5000 31／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 57.7%／正式推薦 34.9%／実購入なし
5. Learning：RESULT署名検証 29／学習状態保存 29／前Raceの学習状態を結合した正式Race 31（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 29 | 31.0% | 72.4% | 31.0% | 13.8% | 3.4% | 6.9% | 24.1% | 1.62 |
| 正式推薦 | 29 | 44.8% | 62.1% | 62.1% | 79.3% | 100.0% | 82.8% | 27.6% | 1.62 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中31.0%（無作為9.8%、差+21.2）／P2 平均1.0頭 的中13.8%（無作為9.8%、差+4.0）／P3 平均1.0頭 的中3.4%（無作為9.8%、差-6.4）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中62.1%（無作為29.5%、差+32.6）／P2 平均6.0頭 的中79.3%（無作為59.0%、差+20.3）／P3 平均10.45頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.93/40（選択性補正込み）・能力順位 14.22/20（29R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.43/40（選択性補正込み）・能力順位 13.88/20（29R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（7.5%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 1R／的中 12R のうち的中赤字 7R／損益分岐の倍率 平均 8.2倍／同じ点数を無作為に選んだ場合の期待PFS 37.4%（同じ29Rの実績 57.7%）／券種別 EXACTA 11点 PFS 40.9%／TRIFECTA 24点 PFS 83.3%／TRIO 153点 PFS 59.7%／WIDE 50点 PFS 44.0%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 12R PFS 63.0% 的中赤字 1/3／SOLID 15R PFS 56.7% 的中赤字 4/7／UNKNOWN 2R PFS 31.4% 的中赤字 2/2／市場ミラーとの差 26R：実績 61.2% − ミラー 31.7% = Δ 29.4pt（95%区間 -25.0〜90.6、最高1R除き 11.7pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（29R）／組だけ的中（三連単は外れ）9R・着順まで的中 8R／的中 19R のうち的中赤字 17R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 31.9%（同じ29Rの実績 34.9%）／券種別 EXACTA 549点 PFS 62.2%／TRIFECTA 1191点 PFS 22.3%／荒れ度（発走前・1番人気オッズ）MID 12R PFS 54.4% 的中赤字 8/10／SOLID 15R PFS 19.0% 的中赤字 8/8／UNKNOWN 2R PFS 37.2% 的中赤字 1/1／市場ミラーとの差 26R：実績 36.1% − ミラー 26.5% = Δ 9.6pt（95%区間 -8.2〜29.8、最高1R除き 2.1pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、29R×3券種）：購入 9／予算で削除 0／予想で除外 27／未生成・券種なし 51／役割馬の行き先 {'PURCHASED': 87}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、29R×3券種）：購入 26／予算で削除 10／予想で除外 23／未生成・券種なし 28／役割馬の行き先 {'PURCHASED': 226, 'BUDGET_COMPRESSED': 77}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 20R、2着が P2 役割 2R）：STATIC 2/9（平均3.0位）／STYLE_COND 4/9（平均2.89位） 救済2・喪失0／MARKET_COND 3/9（平均3.11位） 救済3・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 18R／W外 11R、2着が P2 役割 13R）：STATIC 15/18（平均3.78位）／STYLE_COND 16/18（平均3.61位） 救済1・喪失0／MARKET_COND 14/16（平均3.38位） 救済1・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 17 | 59,510 | RECURRING |
| P1:ROLE_W_MISS | P1 | 11 | 43,730 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 5 | 30,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 29 | 119,510 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
