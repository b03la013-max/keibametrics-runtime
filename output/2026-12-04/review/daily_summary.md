# 地方版 2026-12-04 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 10／PAPER PFS 48.2%／正式推薦 PFS 425.4%
- 第一失敗：{'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 4, 'NONE': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 5 | 66.0 | 222.8 | {'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_W': 2, 'NONE': 1} |
| SON | 5 | 24.7 | 628.0 | {'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 2, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 14／正式試行 14・発走前送信 14（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 14／Signed FINAL 14／KRS5000 14／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 48.2%／正式推薦 425.4%／実購入なし
5. Learning：RESULT署名検証 10／学習状態保存 10／前Raceの学習状態を結合した正式Race 14（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 10 | 40.0% | 50.0% | 40.0% | 40.0% | 40.0% | 10.0% | 50.0% | 1.9 |
| 正式推薦 | 10 | 10.0% | 60.0% | 60.0% | 90.0% | 100.0% | 90.0% | 50.0% | 1.6 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中40.0%（無作為10.7%、差+29.3）／P2 平均1.0頭 的中40.0%（無作為10.7%、差+29.3）／P3 平均1.0頭 的中40.0%（無作為10.7%、差+29.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中60.0%（無作為32.2%、差+27.8）／P2 平均5.9頭 的中90.0%（無作為62.5%、差+27.5）／P3 平均9.8頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 19.6/40（選択性補正込み）・能力順位 14.42/20（10R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.13/40（選択性補正込み）・能力順位 13.19/20（10R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（7.6%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 0R／的中 6R のうち的中赤字 5R／損益分岐の倍率 平均 7.9倍／同じ点数を無作為に選んだ場合の期待PFS 38.1%（同じ10Rの実績 48.2%）／券種別 EXACTA 5点 PFS 80.0%／TRIFECTA 8点 PFS 0.0%／TRIO 50点 PFS 51.2%／WIDE 15点 PFS 56.7%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 2R PFS 135.0% 的中赤字 1/2／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 5R PFS 24.0% 的中赤字 3/3／UNKNOWN 2R PFS 47.0% 的中赤字 1/1／市場ミラーとの差 8R：実績 48.8% − ミラー 83.9% = Δ -35.2pt（95%区間 -175.2〜83.1、最高1R除き -75.5pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（10R）／組だけ的中（三連単は外れ）2R・着順まで的中 5R／的中 9R のうち的中赤字 6R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 43.0%（同じ10Rの実績 425.4%）／券種別 EXACTA 177点 PFS 299.4%／TRIFECTA 423点 PFS 478.1%／荒れ度（発走前・1番人気オッズ）MID 2R PFS 22.8% 的中赤字 2/2／OPEN 1R PFS 3093.0% 的中赤字 0/1／SOLID 5R PFS 216.1% 的中赤字 3/5／UNKNOWN 2R PFS 17.5% 的中赤字 1/1／市場ミラーとの差 7R：実績 597.6% − ミラー 55.4% = Δ 542.2pt（95%区間 -10.4〜1428.5、最高1R除き 117.1pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、10R×3券種）：購入 6／予算で削除 0／予想で除外 7／未生成・券種なし 17／役割馬の行き先 {'PURCHASED': 30}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、10R×3券種）：購入 12／予算で削除 3／予想で除外 5／未生成・券種なし 10／役割馬の行き先 {'PURCHASED': 75, 'BUDGET_COMPRESSED': 23}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 4R／W外 6R、2着が P2 役割 2R）：STATIC 2/4（平均1.75位）／STYLE_COND 2/4（平均1.75位） 救済0・喪失0／MARKET_COND 1/3（平均3.33位） 救済0・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 6R／W外 4R、2着が P2 役割 6R）：STATIC 6/6（平均3.0位）／STYLE_COND 6/6（平均2.67位） 救済0・喪失0／MARKET_COND 3/5（平均4.6位） 救済0・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 6 | 28,340 | RECURRING |
| P1:ROLE_W_MISS | P1 | 4 | 15,620 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 10 | 34,340 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 4,210 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
