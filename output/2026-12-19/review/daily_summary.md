# 地方版 2026-12-19 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 18／PAPER PFS 62.3%／正式推薦 PFS 44.8%
- 第一失敗：{'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_W': 6, 'NONE': 1, 'PREDICTION_ROLE_P2': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 9 | 42.7 | 58.1 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 3, 'NONE': 1} |
| SAG | 9 | 79.3 | 31.1 | {'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 3} |

## 日次自律監査

1. 配送：管理 23R／PAPER発走前送信 22／正式試行 22・発走前送信 22（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 22／Signed FINAL 22／KRS5000 22／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 62.3%／正式推薦 44.8%／実購入なし
5. Learning：RESULT署名検証 19／学習状態保存 19／前Raceの学習状態を結合した正式Race 22（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 18 | 33.3% | 66.7% | 33.3% | 11.1% | 11.1% | 22.2% | 27.8% | 1.56 |
| 正式推薦 | 18 | 27.8% | 66.7% | 66.7% | 83.3% | 100.0% | 66.7% | 33.3% | 1.61 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.3%（無作為9.4%、差+23.9）／P2 平均1.0頭 的中11.1%（無作為9.4%、差+1.7）／P3 平均1.0頭 的中11.1%（無作為9.4%、差+1.7）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中66.7%（無作為28.3%、差+38.3）／P2 平均6.0頭 的中83.3%（無作為56.6%、差+26.7）／P3 平均10.67頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.94/40（選択性補正込み）・能力順位 14.02/20（18R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.32/40（選択性補正込み）・能力順位 13.99/20（18R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（4.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 1R／的中 8R のうち的中赤字 4R／損益分岐の倍率 平均 7.9倍／同じ点数を無作為に選んだ場合の期待PFS 28.3%（同じ18Rの実績 62.3%）／券種別 EXACTA 13点 PFS 14.6%／TRIFECTA 8点 PFS 358.8%／TRIO 92点 PFS 48.0%／WIDE 24点 PFS 37.5%／WIN 5点 PFS 94.0%／荒れ度（発走前・1番人気オッズ）MID 12R PFS 47.4% 的中赤字 3/6／SOLID 6R PFS 87.4% 的中赤字 1/2／市場ミラーとの差 18R：実績 62.3% − ミラー 26.3% = Δ 36.0pt（95%区間 -19.3〜99.9、最高1R除き 7.2pt）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）18R：PARTIAL 18R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 6R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 18R、NO_PRE_RACE_ODDS_WIDE 12R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（18R）／組だけ的中（三連単は外れ）3R・着順まで的中 6R／的中 10R のうち的中赤字 9R／損益分岐の倍率 平均 59.1倍／同じ点数を無作為に選んだ場合の期待PFS 29.2%（同じ18Rの実績 44.1%）／券種別 EXACTA 270点 PFS 51.3%（返還 300円・1R、返還後の有効投資 26,700円で PFS 51.8%）／TRIFECTA 810点 PFS 41.7%（返還 1,400円・1R、返還後の有効投資 79,600円で PFS 42.5%）／荒れ度（発走前・1番人気オッズ）MID 12R PFS 51.3% 的中赤字 6/7／SOLID 6R PFS 31.3% 的中赤字 3/3／市場ミラーとの差 18R：実績 44.1% − ミラー 50.1% = Δ -6.0pt（95%区間 -51.2〜46.4、最高1R除き -26.1pt）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）18R：PARTIAL 18R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 18R、NO_PRE_RACE_ODDS_TRIFECTA 18R）
- PAPER 実着順の組の行き先（B1・証拠のみ、18R×3券種）：購入 7／予算で削除 0／予想で除外 18／未生成・券種なし 29／役割馬の行き先 {'PURCHASED': 54}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、18R×3券種）：購入 15／予算で削除 3／予想で除外 18／未生成・券種なし 18／役割馬の行き先 {'BUDGET_COMPRESSED': 58, 'PURCHASED': 134}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 6R／W外 12R、2着が P2 役割 1R）：STATIC 1/6（平均4.17位）／STYLE_COND 1/6（平均4.33位） 救済0・喪失0／MARKET_COND 2/6（平均3.17位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 12R／W外 6R、2着が P2 役割 9R）：STATIC 10/12（平均3.75位）／STYLE_COND 10/12（平均3.83位） 救済0・喪失0／MARKET_COND 12/12（平均3.33位） 救済2・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 9 | 24,720 | RECURRING |
| P1:ROLE_W_MISS | P1 | 6 | 36,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 12,460 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 18 | 72,720 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
