# 地方版 2026-12-19 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 14／PAPER PFS 73.9%／正式推薦 PFS 47.9%
- 第一失敗：{'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_W': 5, 'NONE': 1, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 7 | 46.0 | 64.3 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 2, 'NONE': 1} |
| SAG | 7 | 97.3 | 30.9 | {'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 23R／PAPER発走前送信 18／正式試行 18・発走前送信 18（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 18／Signed FINAL 18／KRS5000 18／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 73.9%／正式推薦 47.9%／実購入なし
5. Learning：RESULT署名検証 15／学習状態保存 15／前Raceの学習状態を結合した正式Race 18（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 14 | 42.9% | 71.4% | 42.9% | 14.3% | 7.1% | 28.6% | 28.6% | 1.5 |
| 正式推薦 | 14 | 28.6% | 64.3% | 64.3% | 85.7% | 100.0% | 64.3% | 28.6% | 1.57 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中42.9%（無作為9.5%、差+33.3）／P2 平均1.0頭 的中14.3%（無作為9.5%、差+4.8）／P3 平均1.0頭 的中7.1%（無作為9.5%、差-2.4）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中64.3%（無作為28.6%、差+35.7）／P2 平均6.0頭 的中85.7%（無作為57.1%、差+28.6）／P3 平均10.57頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.71/40（選択性補正込み）・能力順位 13.73/20（14R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.0/40（選択性補正込み）・能力順位 13.7/20（14R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（5.3%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）3R・着順まで的中 1R／的中 7R のうち的中赤字 3R／損益分岐の倍率 平均 8.1倍／同じ点数を無作為に選んだ場合の期待PFS 27.5%（同じ14Rの実績 73.9%）／券種別 EXACTA 13点 PFS 14.6%／TRIFECTA 8点 PFS 358.8%／TRIO 72点 PFS 56.9%／WIDE 16点 PFS 49.4%／WIN 5点 PFS 94.0%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 55.7% 的中赤字 2/5／SOLID 5R PFS 100.7% 的中赤字 1/2／市場ミラーとの差 14R：実績 73.9% − ミラー 27.0% = Δ 46.8pt（95%区間 -21.1〜119.5、最高1R除き 11.6pt）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）14R：PARTIAL 14R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 6R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 14R、NO_PRE_RACE_ODDS_WIDE 8R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（14R）／組だけ的中（三連単は外れ）3R・着順まで的中 4R／的中 8R のうち的中赤字 7R／損益分岐の倍率 平均 58.8倍／同じ点数を無作為に選んだ場合の期待PFS 17.9%（同じ14Rの実績 47.0%）／券種別 EXACTA 210点 PFS 55.0%（返還 300円・1R、返還後の有効投資 20,700円で PFS 55.8%）／TRIFECTA 630点 PFS 44.3%（返還 1,400円・1R、返還後の有効投資 61,600円で PFS 45.3%）／荒れ度（発走前・1番人気オッズ）MID 9R PFS 60.3% 的中赤字 5/6／SOLID 5R PFS 24.4% 的中赤字 2/2／市場ミラーとの差 14R：実績 47.0% − ミラー 53.2% = Δ -6.2pt（95%区間 -62.2〜62.7、最高1R除き -32.4pt）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）14R：PARTIAL 14R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 14R、NO_PRE_RACE_ODDS_TRIFECTA 14R）
- PAPER 実着順の組の行き先（B1・証拠のみ、14R×3券種）：購入 6／予算で削除 0／予想で除外 15／未生成・券種なし 21／役割馬の行き先 {'PURCHASED': 42}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、14R×3券種）：購入 11／予算で削除 3／予想で除外 14／未生成・券種なし 14／役割馬の行き先 {'BUDGET_COMPRESSED': 44, 'PURCHASED': 104}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 6R／W外 8R、2着が P2 役割 1R）：STATIC 1/6（平均4.17位）／STYLE_COND 1/6（平均4.33位） 救済0・喪失0／MARKET_COND 2/6（平均3.17位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 5R、2着が P2 役割 7R）：STATIC 8/9（平均3.56位）／STYLE_COND 8/9（平均3.67位） 救済0・喪失0／MARKET_COND 9/9（平均3.56位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 7 | 20,910 | RECURRING |
| P1:ROLE_W_MISS | P1 | 5 | 30,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,460 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 14 | 56,910 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
