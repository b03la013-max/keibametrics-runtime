# 地方版 2026-12-04 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 32／PAPER PFS 69.4%／正式推薦 PFS 199.8%
- 第一失敗：{'CAPITAL_EFFICIENCY': 14, 'PREDICTION_ROLE_W': 11, 'NONE': 7}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 12 | 52.2 | 119.7 | {'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_W': 4, 'NONE': 1} |
| OHI | 8 | 79.1 | 147.9 | {'PREDICTION_ROLE_W': 2, 'NONE': 3, 'CAPITAL_EFFICIENCY': 3} |
| SON | 12 | 82.7 | 314.5 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 4, 'NONE': 3} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 33／正式試行 33・発走前送信 33（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 33／Signed FINAL 33／KRS5000 33／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 69.4%／正式推薦 199.8%／実購入なし
5. Learning：RESULT署名検証 32／学習状態保存 32／前Raceの学習状態を結合した正式Race 33（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 32 | 31.2% | 65.6% | 31.2% | 21.9% | 25.0% | 9.4% | 34.4% | 1.84 |
| 正式推薦 | 32 | 34.4% | 65.6% | 65.6% | 87.5% | 100.0% | 78.1% | 46.9% | 1.62 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中31.2%（無作為10.6%、差+20.6）／P2 平均1.0頭 的中21.9%（無作為10.6%、差+11.2）／P3 平均1.0頭 的中25.0%（無作為10.6%、差+14.4）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中65.6%（無作為31.9%、差+33.7）／P2 平均5.94頭 的中87.5%（無作為62.6%、差+24.9）／P3 平均9.94頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.25/40（選択性補正込み）・能力順位 14.22/20（32R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.26/40（選択性補正込み）・能力順位 13.7/20（32R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（7.1%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）11R・着順まで的中 0R／的中 17R のうち的中赤字 11R／損益分岐の倍率 平均 7.9倍／同じ点数を無作為に選んだ場合の期待PFS 66.9%（同じ32Rの実績 69.4%）／券種別 EXACTA 15点 PFS 264.7%／TRIFECTA 24点 PFS 0.0%／TRIO 162点 PFS 64.3%／WIDE 50点 PFS 61.2%／WIN 3点 PFS 63.3%／荒れ度（発走前・1番人気オッズ）MID 14R PFS 88.3% 的中赤字 4/7／OPEN 2R PFS 0.0% 的中赤字 0/0／SOLID 14R PFS 65.8% 的中赤字 6/9／UNKNOWN 2R PFS 47.0% 的中赤字 1/1／市場ミラーとの差 30R：実績 71.6% − ミラー 59.7% = Δ 11.9pt（95%区間 -54.8〜86.0、最高1R除き -10.8pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（32R）／組だけ的中（三連単は外れ）8R・着順まで的中 15R／的中 25R のうち的中赤字 16R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 99.5%（同じ32Rの実績 199.8%）／券種別 EXACTA 594点 PFS 184.1%／TRIFECTA 1325点 PFS 206.9%／荒れ度（発走前・1番人気オッズ）MID 14R PFS 118.5% 的中赤字 6/11／OPEN 2R PFS 1546.5% 的中赤字 0/1／SOLID 14R PFS 114.8% 的中赤字 9/12／UNKNOWN 2R PFS 17.5% 的中赤字 1/1／市場ミラーとの差 29R：実績 218.1% − ミラー 53.2% = Δ 164.8pt（95%区間 13.6〜415.9、最高1R除き 60.2pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、32R×3券種）：購入 14／予算で削除 0／予想で除外 27／未生成・券種なし 55／役割馬の行き先 {'PURCHASED': 96}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、32R×3券種）：購入 37／予算で削除 9／予想で除外 18／未生成・券種なし 32／役割馬の行き先 {'PURCHASED': 240, 'BUDGET_COMPRESSED': 78}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 22R、2着が P2 役割 4R）：STATIC 4/10（平均2.2位）／STYLE_COND 5/10（平均2.2位） 救済1・喪失0／MARKET_COND 3/9（平均3.0位） 救済2・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 21R／W外 11R、2着が P2 役割 21R）：STATIC 21/21（平均2.71位）／STYLE_COND 21/21（平均2.67位） 救済0・喪失0／MARKET_COND 18/20（平均3.0位） 救済0・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 16 | 65,480 | RECURRING |
| P1:ROLE_W_MISS | P1 | 11 | 51,620 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 32 | 107,480 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 3 | 9,690 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
