# 地方版 2026-12-01 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 13／PAPER PFS 171.7%／正式推薦 PFS 77.6%
- 第一失敗：{'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_W': 5, 'NONE': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 3 | 144.6 | 24.7 | {'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_W': 1} |
| MIZ | 7 | 249.0 | 101.7 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 2} |
| OHI | 3 | 34.3 | 74.0 | {'PREDICTION_ROLE_W': 2, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 19／正式試行 19・発走前送信 19／本人確認 0
2. 計算完走：Full29 19／Signed FINAL 19／KRS5000 19／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 171.7%／正式推薦 77.6%／実購入なし
5. Learning：RESULT署名検証 13／学習状態保存 13／前Raceの学習状態を結合した正式Race 19（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 13 | 30.8% | 53.8% | 30.8% | 7.7% | 7.7% | 23.1% | 30.8% | 1.46 |
| 正式推薦 | 13 | 38.5% | 61.5% | 61.5% | 92.3% | 100.0% | 84.6% | 30.8% | 1.38 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中30.8%（無作為9.6%、差+21.2）／P2 平均1.0頭 的中7.7%（無作為9.6%、差-1.9）／P3 平均1.0頭 的中7.7%（無作為9.6%、差-1.9）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中61.5%（無作為28.7%、差+32.8）／P2 平均6.0頭 的中92.3%（無作為57.4%、差+34.9）／P3 平均10.77頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.23/40（選択性補正込み）・能力順位 13.54/20（13R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.28/40（選択性補正込み）・能力順位 12.92/20（13R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,000円（22.1%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）2R・着順まで的中 2R／的中 6R のうち的中赤字 3R／損益分岐の倍率 平均 10.5倍／同じ点数を無作為に選んだ場合の期待PFS 47.0%（同じ13Rの実績 171.7%）／券種別 EXACTA 15点 PFS 94.0%／TRIFECTA 40点 PFS 123.0%／TRIO 65点 PFS 258.0%／WIDE 16点 PFS 15.6%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 371.1% 的中赤字 0/1／SOLID 9R PFS 97.2% 的中赤字 3/5／市場ミラーとの差 13R：実績 171.7% − ミラー 54.8% = Δ 116.9pt（95%区間 -54.6〜364.7、最高1R除き 22.5pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（13R）／組だけ的中（三連単は外れ）4R・着順まで的中 4R／的中 10R のうち的中赤字 8R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 50.0%（同じ13Rの実績 77.6%）／券種別 EXACTA 243点 PFS 94.7%／TRIFECTA 537点 PFS 69.8%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 20.9% 的中赤字 3/3／SOLID 9R PFS 102.8% 的中赤字 5/7／市場ミラーとの差 13R：実績 77.6% − ミラー 46.8% = Δ 30.7pt（95%区間 -39.9〜112.2、最高1R除き -0.9pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、13R×3券種）：購入 9／予算で削除 0／予想で除外 14／未生成・券種なし 16／役割馬の行き先 {'PURCHASED': 39}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、13R×3券種）：購入 14／予算で削除 6／予想で除外 7／未生成・券種なし 12／役割馬の行き先 {'BUDGET_COMPRESSED': 35, 'PURCHASED': 105}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 4R／W外 9R、2着が P2 役割 0R）：STATIC 0/4（平均2.0位）／STYLE_COND 0/4（平均2.25位） 救済0・喪失0／MARKET_COND 2/4（平均3.5位） 救済2・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 5R、2着が P2 役割 8R）：STATIC 8/8（平均3.0位）／STYLE_COND 8/8（平均3.0位） 救済0・喪失0／MARKET_COND 7/8（平均2.88位） 救済0・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 8 | 30,170 | RECURRING |
| P1:ROLE_W_MISS | P1 | 5 | 20,070 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 13 | 48,170 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
