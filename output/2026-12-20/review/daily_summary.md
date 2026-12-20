# 地方版 2026-12-20 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 14／PAPER PFS 21.6%／正式推薦 PFS 49.4%
- 第一失敗：{'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_W': 6, 'PREDICTION_ROLE_P2': 1, 'NONE': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 2 | 49.6 | 40.0 | {'CAPITAL_EFFICIENCY': 2} |
| MIZ | 10 | 14.1 | 54.0 | {'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 3, 'NONE': 1} |
| SAG | 2 | 20.0 | 35.7 | {'PREDICTION_ROLE_W': 1, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 34R／PAPER発走前送信 20／正式試行 21・発走前送信 21（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 21／Signed FINAL 21／KRS5000 21／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 21.6%／正式推薦 49.4%／実購入なし
5. Learning：RESULT署名検証 15／学習状態保存 15／前Raceの学習状態を結合した正式Race 21（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 14 | 42.9% | 57.1% | 42.9% | 7.1% | 14.3% | 7.1% | 14.3% | 1.57 |
| 正式推薦 | 14 | 42.9% | 57.1% | 57.1% | 85.7% | 100.0% | 71.4% | 50.0% | 1.79 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中42.9%（無作為10.0%、差+32.8）／P2 平均1.0頭 的中7.1%（無作為10.0%、差-2.9）／P3 平均1.0頭 的中14.3%（無作為10.0%、差+4.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中57.1%（無作為30.0%、差+27.1）／P2 平均6.0頭 的中85.7%（無作為60.1%、差+25.6）／P3 平均10.36頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.43/40（選択性補正込み）・能力順位 13.96/20（14R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.29/40（選択性補正込み）・能力順位 14.78/20（14R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（10.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）2R・着順まで的中 0R／的中 4R のうち的中赤字 3R／損益分岐の倍率 平均 8.6倍／同じ点数を無作為に選んだ場合の期待PFS 20.1%（同じ14Rの実績 21.6%）／券種別 EXACTA 10点 PFS 63.0%／TRIFECTA 16点 PFS 0.0%／TRIO 72点 PFS 20.4%／WIDE 20点 PFS 24.5%／WIN 2点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 7R PFS 5.6% 的中赤字 1/1／OPEN 2R PFS 56.5% 的中赤字 0/1／SOLID 4R PFS 36.5% 的中赤字 2/2／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 13R：実績 24.9% − ミラー 119.0% = Δ -94.1pt（95%区間 -176.8〜-22.0、最高1R除き -85.7pt）／市場ミラー対象外 1/14R（2026-12-20:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）14R：PARTIAL 14R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 4R、NO_PRE_RACE_ODDS_TRIFECTA 2R、NO_PRE_RACE_ODDS_TRIO 14R、NO_PRE_RACE_ODDS_WIDE 10R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（14R）／組だけ的中（三連単は外れ）3R・着順まで的中 7R／的中 9R のうち的中赤字 7R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 12.9%（同じ14Rの実績 49.4%）／券種別 EXACTA 222点 PFS 43.3%／TRIFECTA 618点 PFS 51.6%／荒れ度（発走前・1番人気オッズ）MID 7R PFS 64.5% 的中赤字 2/4／OPEN 2R PFS 22.8% 的中赤字 1/1／SOLID 4R PFS 48.6% 的中赤字 4/4／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 13R：実績 53.2% − ミラー 49.5% = Δ 3.7pt（95%区間 -40.9〜46.4、最高1R除き -9.2pt）／市場ミラー対象外 1/14R（2026-12-20:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）14R：PARTIAL 11R・UNKNOWN 3R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 14R、NO_PRE_RACE_ODDS_TRIFECTA 14R）
- PAPER 実着順の組の行き先（B1・証拠のみ、14R×3券種）：購入 3／予算で削除 0／予想で除外 17／未生成・券種なし 22／役割馬の行き先 {'PURCHASED': 42}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、14R×3券種）：購入 15／予算で削除 2／予想で除外 12／未生成・券種なし 13／役割馬の行き先 {'PURCHASED': 101, 'BUDGET_COMPRESSED': 44}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 6R／W外 8R、2着が P2 役割 0R）：STATIC 0/6（平均4.17位）／STYLE_COND 0/6（平均4.17位） 救済0・喪失0／MARKET_COND 1/6（平均3.0位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 6R、2着が P2 役割 7R）：STATIC 7/8（平均3.12位）／STYLE_COND 7/8（平均3.25位） 救済0・喪失0／MARKET_COND 7/8（平均2.5位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 7 | 21,280 | RECURRING |
| P1:ROLE_W_MISS | P1 | 6 | 27,260 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 14 | 51,280 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
