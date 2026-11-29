# 地方版 2026-11-29 日次総括（自動・推薦試算・実購入なし）

- 反省済みRace 44／PAPER PFS 42.4%／正式推薦 PFS 56.8%
- 第一失敗：{'PREDICTION_ROLE_W': 17, 'PREDICTION_ROLE_P2': 8, 'CAPITAL_EFFICIENCY': 14, 'NONE': 5}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 9 | 76.6 | 29.6 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 2, 'NONE': 2} |
| KOC | 12 | 54.8 | 68.9 | {'PREDICTION_ROLE_W': 4, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 5, 'NONE': 2} |
| MIZ | 12 | 4.1 | 79.8 | {'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 5, 'NONE': 1} |
| SAG | 11 | 43.3 | 40.5 | {'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 4, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 44R／PAPER発走前送信 44／正式試行 44・発走前送信 44／本人確認 0
2. 計算完走：Full29 44／Signed FINAL 44／KRS5000 44／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 42.4%／正式推薦 56.8%／実購入なし
5. Learning：RESULT署名検証 44／学習状態保存 44／前Raceの学習状態を結合した正式Race 44（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '100R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 44 | 27.3% | 65.9% | 27.3% | 4.5% | 13.6% | 0.0% | 22.7% | 1.48 |
| 正式推薦 | 44 | 38.6% | 61.4% | 61.4% | 75.0% | 100.0% | 93.2% | 31.8% | 1.43 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中27.3%（無作為10.1%、差+17.1）／P2 平均1.0頭 的中4.5%（無作為10.1%、差-5.6）／P3 平均1.0頭 的中13.6%（無作為10.1%、差+3.5）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中61.4%（無作為30.4%、差+30.9）／P2 平均5.98頭 的中75.0%（無作為60.4%、差+14.6）／P3 平均10.18頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.27/40（選択性補正込み）・能力順位 13.57/20（44R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.5/40（選択性補正込み）・能力順位 13.11/20（44R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）10R・着順まで的中 0R／的中 18R のうち的中赤字 10R／損益分岐の倍率 平均 7.1倍／同じ点数を無作為に選んだ場合の期待PFS 70.5%（同じ44Rの実績 42.4%）／券種別 EXACTA 2点 PFS 0.0%／TRIO 224点 PFS 42.5%／WIDE 85点 PFS 43.5%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 19R PFS 15.5% 的中赤字 3/4／OPEN 3R PFS 23.2% 的中赤字 1/1／SOLID 22R PFS 69.2% 的中赤字 6/13／市場ミラーとの差 44R：実績 42.4% − ミラー 41.1% = Δ 1.2pt（95%区間 -15.9〜20.5、最高1R除き 1.9pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（44R）／組だけ的中（三連単は外れ）9R・着順まで的中 14R／的中 29R のうち的中赤字 20R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 115.6%（同じ44Rの実績 56.8%）／券種別 EXACTA 777点 PFS 67.3%／TRIFECTA 1862点 PFS 52.3%／荒れ度（発走前・1番人気オッズ）MID 19R PFS 39.4% 的中赤字 8/12／OPEN 3R PFS 223.9% 的中赤字 0/2／SOLID 22R PFS 49.0% 的中赤字 12/15／市場ミラーとの差 44R：実績 56.8% − ミラー 57.3% = Δ -0.5pt（95%区間 -62.7〜50.6、最高1R除き -11.2pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、44R×3券種）：購入 10／予算で削除 0／予想で除外 35／未生成・券種なし 87／役割馬の行き先 {'PURCHASED': 132}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、44R×3券種）：購入 42／予算で削除 12／予想で除外 37／未生成・券種なし 41／役割馬の行き先 {'PURCHASED': 338, 'BUDGET_COMPRESSED': 110}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 12R／W外 32R、2着が P2 役割 2R）：STATIC 2/12（平均3.92位）／STYLE_COND 1/12（平均3.92位） 救済0・喪失1／MARKET_COND 5/12（平均2.83位） 救済5・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 27R／W外 17R、2着が P2 役割 19R）：STATIC 22/27（平均4.26位）／STYLE_COND 21/27（平均4.19位） 救済0・喪失1／MARKET_COND 24/27（平均3.56位） 救済4・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 20 | 84,980 | RECURRING |
| P1:ROLE_W_MISS | P1 | 17 | 72,380 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 8 | 48,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 44 | 174,880 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 5,900 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
