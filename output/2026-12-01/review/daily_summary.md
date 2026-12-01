# 地方版 2026-12-01 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 30／PAPER PFS 120.3%／正式推薦 PFS 41.6%
- 第一失敗：{'CAPITAL_EFFICIENCY': 15, 'PREDICTION_ROLE_W': 11, 'NONE': 1, 'PREDICTION_ROLE_P2': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 9 | 132.2 | 18.9 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 4} |
| MIZ | 12 | 177.6 | 67.8 | {'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_W': 4} |
| OHI | 9 | 25.6 | 29.3 | {'PREDICTION_ROLE_W': 3, 'NONE': 1, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 3} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 33／正式試行 33・発走前送信 33／本人確認 0
2. 計算完走：Full29 33／Signed FINAL 33／KRS5000 33／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 120.3%／正式推薦 41.6%／実購入なし
5. Learning：RESULT署名検証 30／学習状態保存 30／前Raceの学習状態を結合した正式Race 33（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 30 | 33.3% | 63.3% | 33.3% | 13.3% | 13.3% | 10.0% | 33.3% | 1.47 |
| 正式推薦 | 30 | 30.0% | 63.3% | 63.3% | 80.0% | 100.0% | 83.3% | 23.3% | 1.43 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.3%（無作為9.6%、差+23.8）／P2 平均1.0頭 的中13.3%（無作為9.6%、差+3.8）／P3 平均1.0頭 的中13.3%（無作為9.6%、差+3.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中63.3%（無作為28.7%、差+34.6）／P2 平均6.0頭 的中80.0%（無作為57.4%、差+22.6）／P3 平均10.7頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.6/40（選択性補正込み）・能力順位 13.87/20（30R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.35/40（選択性補正込み）・能力順位 13.18/20（30R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,000円（11.6%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）8R・着順まで的中 2R／的中 15R のうち的中赤字 10R／損益分岐の倍率 平均 8.6倍／同じ点数を無作為に選んだ場合の期待PFS 48.0%（同じ30Rの実績 120.3%）／券種別 EXACTA 17点 PFS 82.9%／TRIFECTA 40点 PFS 123.0%／TRIO 152点 PFS 153.0%／WIDE 48点 PFS 30.6%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 14R PFS 183.9% 的中赤字 4/7／SOLID 16R PFS 73.1% 的中赤字 6/8／市場ミラーとの差 30R：実績 120.3% − ミラー 64.2% = Δ 56.1pt（95%区間 -47.1〜187.2、最高1R除き 5.9pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（30R）／組だけ的中（三連単は外れ）7R・着順まで的中 7R／的中 20R のうち的中赤字 18R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 76.5%（同じ30Rの実績 41.6%）／券種別 EXACTA 567点 PFS 55.4%／TRIFECTA 1233点 PFS 35.2%／荒れ度（発走前・1番人気オッズ）MID 14R PFS 18.4% 的中赤字 9/9／SOLID 16R PFS 61.9% 的中赤字 9/11／市場ミラーとの差 30R：実績 41.6% − ミラー 30.9% = Δ 10.7pt（95%区間 -21.1〜50.5、最高1R除き -3.1pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、30R×3券種）：購入 15／予算で削除 0／予想で除外 26／未生成・券種なし 49／役割馬の行き先 {'PURCHASED': 90}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、30R×3券種）：購入 27／予算で削除 13／予想で除外 22／未生成・券種なし 28／役割馬の行き先 {'BUDGET_COMPRESSED': 85, 'PURCHASED': 236}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 20R、2着が P2 役割 3R）：STATIC 3/10（平均3.0位）／STYLE_COND 3/10（平均3.1位） 救済0・喪失0／MARKET_COND 4/10（平均3.1位） 救済3・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 19R／W外 11R、2着が P2 役割 16R）：STATIC 17/19（平均3.53位）／STYLE_COND 17/19（平均3.37位） 救済0・喪失0／MARKET_COND 16/19（平均2.95位） 救済0・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 18 | 75,810 | RECURRING |
| P1:ROLE_W_MISS | P1 | 11 | 53,670 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 18,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 30 | 135,810 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
