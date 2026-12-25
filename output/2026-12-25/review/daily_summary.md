# 地方版 2026-12-25 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 9／PAPER PFS 38.6%／正式推薦 PFS 18.7%
- 第一失敗：{'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 3}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：1R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 3 | 75.2 | 31.3 | {'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 1} |
| NGY | 3 | 0.0 | 20.2 | {'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 1} |
| URW | 3 | 40.5 | 4.4 | {'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 15／正式試行 15・発走前送信 15（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 15／Signed FINAL 15／KRS5000 15／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 38.6%／正式推薦 18.7%／実購入なし
5. Learning：RESULT署名検証 10／学習状態保存 10／前Raceの学習状態を結合した正式Race 15（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 9 | 33.3% | 88.9% | 33.3% | 11.1% | 0.0% | 0.0% | 22.2% | 1.67 |
| 正式推薦 | 9 | 33.3% | 33.3% | 33.3% | 88.9% | 100.0% | 33.3% | 22.2% | 1.0 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.3%（無作為10.0%、差+23.3）／P2 平均1.0頭 的中11.1%（無作為10.0%、差+1.1）／P3 平均1.0頭 的中0.0%（無作為10.0%、差-10.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中33.3%（無作為30.0%、差+3.3）／P2 平均6.0頭 的中88.9%（無作為60.1%、差+28.8）／P3 平均10.11頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.33/40（選択性補正込み）・能力順位 14.6/20（9R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.31/40（選択性補正込み）・能力順位 12.03/20（9R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）2R・着順まで的中 0R／的中 3R のうち的中赤字 1R／損益分岐の倍率 平均 7.0倍／同じ点数を無作為に選んだ場合の期待PFS 27.2%（同じ9Rの実績 38.6%）／券種別 TRIO 45点 PFS 43.1%／WIDE 18点 PFS 27.2%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 0.0% 的中赤字 0/0／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 4R PFS 86.8% 的中赤字 1/3／市場ミラーとの差 9R：実績 38.6% − ミラー 36.2% = Δ 2.4pt（95%区間 -28.6〜33.3、最高1R除き 2.7pt）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）9R：PARTIAL 9R（UNKNOWN の理由：NO_PRE_RACE_ODDS_TRIO 9R、NO_PRE_RACE_ODDS_WIDE 9R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 2,200円（8.1%）／保護層の資金比率 0.0（9R）／組だけ的中（三連単は外れ）2R・着順まで的中 0R／的中 4R のうち的中赤字 4R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 29.0%（同じ9Rの実績 18.7%）／券種別 EXACTA 107点 PFS 25.4%／TRIFECTA 127点 PFS 0.0%／TRIO 36点 PFS 64.4%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 0.0% 的中赤字 0/0／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 4R PFS 42.0% 的中赤字 4/4／市場ミラーとの差 9R：実績 18.7% − ミラー 30.3% = Δ -11.7pt（95%区間 -27.5〜0.0、最高1R除き -13.1pt）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）9R：PARTIAL 6R・UNKNOWN 3R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 9R、NO_PRE_RACE_ODDS_TRIFECTA 9R、NO_PRE_RACE_ODDS_TRIO 3R）
- PAPER 実着順の組の行き先（B1・証拠のみ、9R×3券種）：購入 2／予算で削除 0／予想で除外 7／未生成・券種なし 18／役割馬の行き先 {'PURCHASED': 27}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、9R×3券種）：購入 5／予算で削除 3／予想で除外 12／未生成・券種なし 7／役割馬の行き先 {'BUDGET_COMPRESSED': 37, 'PURCHASED': 54}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 3R／W外 6R、2着が P2 役割 1R）：STATIC 1/3（平均3.33位）／STYLE_COND 1/3（平均3.0位） 救済0・喪失0／MARKET_COND 1/3（平均2.0位） 救済1・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 3R／W外 6R、2着が P2 役割 3R）：STATIC 3/3（平均3.0位）／STYLE_COND 3/3（平均2.67位） 救済0・喪失0／MARKET_COND 3/3（平均1.67位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 6 | 16,570 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 4 | 6,960 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 9 | 21,960 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
