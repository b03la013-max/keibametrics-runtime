# 地方版 2026-12-22 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 40／PAPER PFS 106.6%／正式推薦 PFS 45.9%
- 第一失敗：{'PREDICTION_ROLE_W': 16, 'NONE': 5, 'CAPITAL_EFFICIENCY': 12, 'PREDICTION_ROLE_P2': 7}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：2R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 10 | 274.4 | 87.5 | {'PREDICTION_ROLE_W': 2, 'NONE': 3, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 1} |
| NGY | 7 | 9.0 | 100.3 | {'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 1, 'NONE': 1, 'CAPITAL_EFFICIENCY': 2} |
| SON | 12 | 95.0 | 14.0 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 2, 'NONE': 1} |
| URW | 11 | 30.0 | 6.0 | {'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 6} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 45／正式試行 45・発走前送信 45（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 45／Signed FINAL 45／KRS5000 45／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 106.6%／正式推薦 45.9%／実購入なし
5. Learning：RESULT署名検証 42／学習状態保存 42／前Raceの学習状態を結合した正式Race 45（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 40 | 45.0% | 72.5% | 45.0% | 20.0% | 30.0% | 25.0% | 35.0% | 1.77 |
| 正式推薦 | 40 | 40.0% | 60.0% | 60.0% | 80.0% | 100.0% | 65.0% | 32.5% | 1.7 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中45.0%（無作為9.5%、差+35.5）／P2 平均1.0頭 的中20.0%（無作為9.5%、差+10.5）／P3 平均1.0頭 的中30.0%（無作為9.5%、差+20.5）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中60.0%（無作為28.6%、差+31.4）／P2 平均6.0頭 的中80.0%（無作為57.3%、差+22.7）／P3 平均10.6頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 17.85/40（選択性補正込み）・能力順位 14.85/20（40R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.87/40（選択性補正込み）・能力順位 14.64/20（40R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,600円（10.3%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）12R・着順まで的中 2R／的中 20R のうち的中赤字 13R／損益分岐の倍率 平均 8.6倍／同じ点数を無作為に選んだ場合の期待PFS 33.1%（同じ40Rの実績 104.8%）／券種別 EXACTA 30点 PFS 147.3%／TRIFECTA 48点 PFS 105.0%／TRIO 211点 PFS 111.2%（返還 500円・1R、返還後の有効投資 20,600円で PFS 113.9%）／WIDE 56点 PFS 49.8%（返還 100円・1R、返還後の有効投資 5,500円で PFS 50.7%）／WIN 6点 PFS 180.0%／荒れ度（発走前・1番人気オッズ）MID 14R PFS 39.8% 的中赤字 4/6／SOLID 25R PFS 141.7% 的中赤字 9/14／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 39R：実績 106.9% − ミラー 34.4% = Δ 72.5pt（95%区間 0.9〜177.7、最高1R除き 29.3pt）／市場ミラー対象外 1/40R（2026-12-22:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）40R：PARTIAL 39R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 12R、NO_PRE_RACE_ODDS_TRIFECTA 6R、NO_PRE_RACE_ODDS_TRIO 40R、NO_PRE_RACE_ODDS_WIDE 28R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 29,300円（12.2%）／保護層の資金比率 0.0（40R）／組だけ的中（三連単は外れ）10R・着順まで的中 11R／的中 19R のうち的中赤字 14R／損益分岐の倍率 平均 59.1倍／同じ点数を無作為に選んだ場合の期待PFS 35.0%（同じ40Rの実績 45.2%）／券種別 EXACTA 614点 PFS 50.3%（返還 700円・1R、返還後の有効投資 60,700円で PFS 50.9%）／TRIFECTA 1666点 PFS 35.3%（返還 2,900円・1R、返還後の有効投資 163,700円で PFS 35.9%）／TRIO 120点 PFS 155.9%／荒れ度（発走前・1番人気オッズ）MID 14R PFS 10.0% 的中赤字 6/6／SOLID 25R PFS 68.4% 的中赤字 8/13／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 39R：実績 46.4% − ミラー 27.7% = Δ 18.6pt（95%区間 -13.5〜62.2、最高1R除き 1.4pt）／市場ミラー対象外 1/40R（2026-12-22:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）40R：PARTIAL 30R・UNKNOWN 10R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 40R、NO_PRE_RACE_ODDS_TRIFECTA 40R、NO_PRE_RACE_ODDS_TRIO 10R）
- PAPER 実着順の組の行き先（B1・証拠のみ、40R×3券種）：購入 24／予算で削除 0／予想で除外 34／未生成・券種なし 62／役割馬の行き先 {'PURCHASED': 120}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、40R×3券種）：購入 36／予算で削除 10／予想で除外 44／未生成・券種なし 30／役割馬の行き先 {'PURCHASED': 304, 'BUDGET_COMPRESSED': 120}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 18R／W外 22R、2着が P2 役割 7R）：STATIC 7/18（平均3.28位）／STYLE_COND 5/18（平均3.22位） 救済0・喪失2／MARKET_COND 4/18（平均3.83位） 救済1・喪失4
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 24R／W外 16R、2着が P2 役割 17R）：STATIC 20/24（平均3.54位）／STYLE_COND 20/24（平均3.62位） 救済0・喪失0／MARKET_COND 19/24（平均3.54位） 救済2・喪失3

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 16 | 90,640 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 14 | 65,380 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 7 | 42,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 40 | 187,780 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
