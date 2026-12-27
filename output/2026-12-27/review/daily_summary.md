# 地方版 2026-12-27 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 28／PAPER PFS 15.4%／正式推薦 PFS 59.4%
- 第一失敗：{'NONE': 4, 'PREDICTION_ROLE_P2': 8, 'PREDICTION_ROLE_W': 11, 'CAPITAL_EFFICIENCY': 5}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：1R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 5 | 51.6 | 160.4 | {'NONE': 2, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 1} |
| MIZ | 12 | 3.8 | 60.3 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 4, 'NONE': 2} |
| SAG | 11 | 11.8 | 12.5 | {'PREDICTION_ROLE_W': 6, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 33R／PAPER発走前送信 30／正式試行 30・発走前送信 30（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 30／Signed FINAL 30／KRS5000 30／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 15.4%／正式推薦 59.4%／実購入なし
5. Learning：RESULT署名検証 28／学習状態保存 28／前Raceの学習状態を結合した正式Race 30（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 28 | 21.4% | 60.7% | 21.4% | 14.3% | 17.9% | 3.6% | 7.1% | 1.36 |
| 正式推薦 | 28 | 42.9% | 60.7% | 60.7% | 57.1% | 100.0% | 64.3% | 25.0% | 1.46 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中21.4%（無作為9.4%、差+12.1）／P2 平均1.0頭 的中14.3%（無作為9.4%、差+4.9）／P3 平均1.0頭 的中17.9%（無作為9.4%、差+8.5）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中60.7%（無作為28.1%、差+32.6）／P2 平均6.0頭 的中57.1%（無作為56.2%、差+1.0）／P3 平均10.93頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 11.86/40（選択性補正込み）・能力順位 13.49/20（28R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.94/40（選択性補正込み）・能力順位 13.87/20（28R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（2.8%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）2R・着順まで的中 0R／的中 6R のうち的中赤字 4R／損益分岐の倍率 平均 7.6倍／同じ点数を無作為に選んだ場合の期待PFS 50.6%（同じ28Rの実績 15.4%）／券種別 EXACTA 7点 PFS 47.1%／TRIFECTA 8点 PFS 0.0%／TRIO 146点 PFS 10.5%／WIDE 50点 PFS 25.4%／WIN 2点 PFS 70.0%／荒れ度（発走前・1番人気オッズ）MID 16R PFS 13.8% 的中赤字 1/2／OPEN 2R PFS 13.8% 的中赤字 1/1／SOLID 9R PFS 19.9% 的中赤字 2/3／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 27R：実績 15.9% − ミラー 52.3% = Δ -36.4pt（95%区間 -93.6〜2.9、最高1R除き -35.8pt）／市場ミラー対象外 1/28R（2026-12-27:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）28R：PARTIAL 27R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 3R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 28R、NO_PRE_RACE_ODDS_WIDE 25R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 14,200円（8.5%）／保護層の資金比率 0.0（28R）／組だけ的中（三連単は外れ）5R・着順まで的中 7R／的中 10R のうち的中赤字 6R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 35.7%（同じ28Rの実績 59.4%）／券種別 EXACTA 447点 PFS 45.5%／TRIFECTA 1173点 PFS 58.1%／TRIO 60点 PFS 188.8%／荒れ度（発走前・1番人気オッズ）MID 16R PFS 20.1% 的中赤字 3/4／OPEN 2R PFS 51.7% 的中赤字 0/1／SOLID 9R PFS 136.0% 的中赤字 2/4／UNKNOWN 1R PFS 14.5% 的中赤字 1/1／市場ミラーとの差 27R：実績 61.1% − ミラー 116.9% = Δ -55.9pt（95%区間 -199.7〜61.9、最高1R除き -80.8pt）／市場ミラー対象外 1/28R（2026-12-27:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）28R：PARTIAL 22R・UNKNOWN 6R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 28R、NO_PRE_RACE_ODDS_TRIFECTA 28R、NO_PRE_RACE_ODDS_TRIO 5R）
- PAPER 実着順の組の行き先（B1・証拠のみ、28R×3券種）：購入 3／予算で削除 0／予想で除外 29／未生成・券種なし 52／役割馬の行き先 {'PURCHASED': 84}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、28R×3券種）：購入 19／予算で削除 7／予想で除外 37／未生成・券種なし 21／役割馬の行き先 {'PURCHASED': 204, 'BUDGET_COMPRESSED': 102}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 6R／W外 22R、2着が P2 役割 2R）：STATIC 2/6（平均5.67位）／STYLE_COND 2/6（平均5.5位） 救済0・喪失0／MARKET_COND 2/6（平均2.33位） 救済1・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 17R／W外 11R、2着が P2 役割 9R）：STATIC 9/17（平均5.18位）／STYLE_COND 10/17（平均5.06位） 救済1・喪失0／MARKET_COND 13/16（平均3.75位） 救済6・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 11 | 64,160 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 8 | 48,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 6 | 16,640 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 28 | 124,640 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
