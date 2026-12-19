# 地方版 2026-12-19 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 8／PAPER PFS 7.7%／正式推薦 PFS 17.8%
- 第一失敗：{'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 4 | 7.4 | 18.4 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 1} |
| SAG | 4 | 8.0 | 17.2 | {'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 2} |

## 日次自律監査

1. 配送：管理 23R／PAPER発走前送信 12／正式試行 12・発走前送信 12（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 12／Signed FINAL 12／KRS5000 12／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 7.7%／正式推薦 17.8%／実購入なし
5. Learning：RESULT署名検証 9／学習状態保存 9／前Raceの学習状態を結合した正式Race 12（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 8 | 50.0% | 62.5% | 50.0% | 12.5% | 12.5% | 37.5% | 0.0% | 0.88 |
| 正式推薦 | 8 | 25.0% | 62.5% | 62.5% | 75.0% | 100.0% | 62.5% | 0.0% | 1.25 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中50.0%（無作為9.7%、差+40.3）／P2 平均1.0頭 的中12.5%（無作為9.7%、差+2.8）／P3 平均1.0頭 的中12.5%（無作為9.7%、差+2.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中62.5%（無作為29.1%、差+33.4）／P2 平均6.0頭 的中75.0%（無作為58.3%、差+16.7）／P3 平均10.38頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 11.38/40（選択性補正込み）・能力順位 12.12/20（8R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.62/40（選択性補正込み）・能力順位 12.4/20（8R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）0R・着順まで的中 0R／的中 3R のうち的中赤字 3R／損益分岐の倍率 平均 7.6倍／同じ点数を無作為に選んだ場合の期待PFS 44.1%（同じ8Rの実績 7.7%）／券種別 EXACTA 10点 PFS 0.0%／TRIO 40点 PFS 0.0%／WIDE 6点 PFS 0.0%／WIN 5点 PFS 94.0%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 7.4% 的中赤字 2/2／SOLID 4R PFS 8.0% 的中赤字 1/1／市場ミラーとの差 8R：実績 7.7% − ミラー 35.4% = Δ -27.7pt（95%区間 -47.8〜-9.7、最高1R除き -26.0pt）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）8R：PARTIAL 8R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 5R、NO_PRE_RACE_ODDS_TRIO 8R、NO_PRE_RACE_ODDS_WIDE 3R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（8R）／組だけ的中（三連単は外れ）2R・着順まで的中 0R／的中 4R のうち的中赤字 4R／損益分岐の倍率 平均 57.9倍／同じ点数を無作為に選んだ場合の期待PFS 23.5%（同じ8Rの実績 17.2%）／券種別 EXACTA 120点 PFS 39.8%（返還 300円・1R、返還後の有効投資 11,700円で PFS 40.8%）／TRIFECTA 360点 PFS 9.7%（返還 1,400円・1R、返還後の有効投資 34,600円で PFS 10.1%）／荒れ度（発走前・1番人気オッズ）MID 4R PFS 18.4% 的中赤字 3/3／SOLID 4R PFS 17.2% 的中赤字 1/1／市場ミラーとの差 8R：実績 17.2% − ミラー 63.4% = Δ -46.2pt（95%区間 -118.5〜3.2、最高1R除き -14.8pt）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）8R：PARTIAL 8R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 8R、NO_PRE_RACE_ODDS_TRIFECTA 8R）
- PAPER 実着順の組の行き先（B1・証拠のみ、8R×3券種）：購入 0／予算で削除 0／予想で除外 13／未生成・券種なし 11／役割馬の行き先 {'PURCHASED': 24}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、8R×3券種）：購入 3／予算で削除 3／予想で除外 10／未生成・券種なし 8／役割馬の行き先 {'BUDGET_COMPRESSED': 25, 'PURCHASED': 58}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 4R／W外 4R、2着が P2 役割 0R）：STATIC 0/4（平均5.5位）／STYLE_COND 0/4（平均5.75位） 救済0・喪失0／MARKET_COND 1/4（平均3.5位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 3R、2着が P2 役割 3R）：STATIC 4/5（平均4.6位）／STYLE_COND 4/5（平均4.6位） 救済0・喪失0／MARKET_COND 5/5（平均3.8位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 4 | 14,050 | RECURRING |
| P1:ROLE_W_MISS | P1 | 3 | 18,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,460 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 8 | 38,050 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
