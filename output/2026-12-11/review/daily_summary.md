# 地方版 2026-12-11 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 22／PAPER PFS 22.7%／正式推薦 PFS 230.9%
- 第一失敗：{'PREDICTION_ROLE_W': 10, 'CAPITAL_EFFICIENCY': 5, 'NONE': 5, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 3 | 46.7 | 120.7 | {'PREDICTION_ROLE_W': 1, 'CAPITAL_EFFICIENCY': 1, 'NONE': 1} |
| KNZ | 2 | 41.3 | 95.8 | {'NONE': 1, 'CAPITAL_EFFICIENCY': 1} |
| NGY | 7 | 13.2 | 155.4 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_W': 4} |
| SON | 10 | 18.0 | 343.8 | {'PREDICTION_ROLE_W': 5, 'NONE': 1, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 29／正式試行 29・発走前送信 29（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 29／Signed FINAL 29／KRS5000 29／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 22.7%／正式推薦 230.9%／実購入なし
5. Learning：RESULT署名検証 22／学習状態保存 22／前Raceの学習状態を結合した正式Race 29（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 22 | 27.3% | 59.1% | 27.3% | 31.8% | 9.1% | 9.1% | 13.6% | 1.73 |
| 正式推薦 | 22 | 31.8% | 54.5% | 54.5% | 90.9% | 100.0% | 54.5% | 27.3% | 1.77 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中27.3%（無作為10.3%、差+17.0）／P2 平均1.0頭 的中31.8%（無作為10.3%、差+21.5）／P3 平均1.0頭 的中9.1%（無作為10.3%、差-1.2）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中54.5%（無作為30.8%、差+23.7）／P2 平均6.0頭 的中90.9%（無作為61.7%、差+29.3）／P3 平均9.95頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.73/40（選択性補正込み）・能力順位 14.69/20（22R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.69/40（選択性補正込み）・能力順位 14.51/20（22R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 2,400円（12.5%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）3R・着順まで的中 0R／的中 10R のうち的中赤字 9R／損益分岐の倍率 平均 8.7倍／同じ点数を無作為に選んだ場合の期待PFS 24.7%（同じ22Rの実績 22.7%）／券種別 EXACTA 16点 PFS 25.6%／TRIFECTA 32点 PFS 0.0%／TRIO 110点 PFS 9.5%／WIDE 32点 PFS 90.6%／WIN 2点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 8R PFS 2.8% 的中赤字 1/1／SOLID 13R PFS 35.2% 的中赤字 8/9／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 21R：実績 24.7% − ミラー 36.5% = Δ -11.8pt（95%区間 -46.3〜18.4、最高1R除き -19.0pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（22R）／組だけ的中（三連単は外れ）1R・着順まで的中 6R／的中 10R のうち的中赤字 5R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 40.3%（同じ22Rの実績 230.9%）／券種別 EXACTA 264点 PFS 185.5%／TRIFECTA 396点 PFS 261.1%／荒れ度（発走前・1番人気オッズ）MID 8R PFS 34.9% 的中赤字 1/2／SOLID 13R PFS 369.3% 的中赤字 4/8／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 21R：実績 241.9% − ミラー 73.1% = Δ 168.8pt（95%区間 -65.4〜541.1、最高1R除き 8.7pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、22R×3券種）：購入 4／予算で削除 0／予想で除外 28／未生成・券種なし 34／役割馬の行き先 {'PURCHASED': 66}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、22R×3券種）：購入 16／予算で削除 5／予想で除外 24／未生成・券種なし 21／役割馬の行き先 {'BUDGET_COMPRESSED': 87, 'PURCHASED': 132}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 6R／W外 16R、2着が P2 役割 2R）：STATIC 2/6（平均3.67位）／STYLE_COND 2/6（平均3.33位） 救済0・喪失0／MARKET_COND 3/6（平均3.67位） 救済2・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 12R／W外 10R、2着が P2 役割 10R）：STATIC 11/12（平均3.08位）／STYLE_COND 11/12（平均3.25位） 救済0・喪失0／MARKET_COND 11/12（平均3.5位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 10 | 30,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 5 | 10,670 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 22 | 46,670 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 2 | 2,810 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
