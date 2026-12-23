# 地方版 2026-12-23 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 9／PAPER PFS 106.6%／正式推薦 PFS 4.2%
- 第一失敗：{'PREDICTION_ROLE_W': 4, 'PREDICTION_ROLE_P2': 2, 'TICKET_SELECTION': 1, 'CAPITAL_EFFICIENCY': 2}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：0R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 2 | 0.0 | 0.0 | {'PREDICTION_ROLE_W': 1, 'PREDICTION_ROLE_P2': 1} |
| SON | 5 | 122.8 | 7.0 | {'PREDICTION_ROLE_W': 2, 'TICKET_SELECTION': 1, 'CAPITAL_EFFICIENCY': 2} |
| URW | 2 | 264.0 | 0.0 | {'PREDICTION_ROLE_W': 1, 'PREDICTION_ROLE_P2': 1} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 16／正式試行 16・発走前送信 16（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 16／Signed FINAL 16／KRS5000 16／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 106.6%／正式推薦 4.2%／実購入なし
5. Learning：RESULT署名検証 12／学習状態保存 12／前Raceの学習状態を結合した正式Race 16（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 9 | 44.4% | 55.6% | 44.4% | 0.0% | 22.2% | 33.3% | 33.3% | 1.44 |
| 正式推薦 | 9 | 22.2% | 55.6% | 55.6% | 55.6% | 100.0% | 55.6% | 11.1% | 1.11 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中44.4%（無作為9.9%、差+34.5）／P2 平均1.0頭 的中0.0%（無作為9.9%、差-9.9）／P3 平均1.0頭 的中22.2%（無作為9.9%、差+12.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中55.6%（無作為29.7%、差+25.9）／P2 平均6.0頭 的中55.6%（無作為59.4%、差-3.8）／P3 平均10.33頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.56/40（選択性補正込み）・能力順位 13.64/20（9R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.14/40（選択性補正込み）・能力順位 12.42/20（9R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（19.4%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）1R・着順まで的中 2R／的中 4R のうち的中赤字 2R／損益分岐の倍率 平均 9.7倍／同じ点数を無作為に選んだ場合の期待PFS 32.0%（同じ9Rの実績 99.7%）／券種別 EXACTA 11点 PFS 61.8%／TRIFECTA 24点 PFS 159.2%／TRIO 47点 PFS 85.5%（返還 400円・1R、返還後の有効投資 4,300円で PFS 93.5%）／WIDE 10点 PFS 75.0%（返還 200円・1R、返還後の有効投資 800円で PFS 93.8%）／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 3R PFS 0.0% 的中赤字 0/0／OPEN 1R PFS 293.3% 的中赤字 0/1／SOLID 4R PFS 128.0% 的中赤字 1/2／UNKNOWN 1R PFS 51.4% 的中赤字 1/1／市場ミラーとの差 8R：実績 103.6% − ミラー 216.0% = Δ -112.4pt（95%区間 -511.5〜140.1、最高1R除き -210.1pt）／市場ミラー対象外 1/9R（2026-12-23:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）9R：PARTIAL 9R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 4R、NO_PRE_RACE_ODDS_TRIFECTA 3R、NO_PRE_RACE_ODDS_TRIO 9R、NO_PRE_RACE_ODDS_WIDE 5R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（4.4%）／保護層の資金比率 0.0（9R）／組だけ的中（三連単は外れ）0R・着順まで的中 1R／的中 2R のうち的中赤字 2R／損益分岐の倍率 平均 27.8倍／同じ点数を無作為に選んだ場合の期待PFS 45.6%（同じ9Rの実績 3.9%）／券種別 EXACTA 108点 PFS 6.3%（返還 600円・1R、返還後の有効投資 10,200円で PFS 6.7%）／TRIFECTA 138点 PFS 2.7%（返還 1,400円・1R、返還後の有効投資 12,400円で PFS 3.0%）／TRIO 24点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 3R PFS 0.0% 的中赤字 0/0／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 4R PFS 10.5% 的中赤字 2/2／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 8R：実績 4.4% − ミラー 17.2% = Δ -12.8pt（95%区間 -27.4〜-2.2、最高1R除き -14.6pt）／市場ミラー対象外 1/9R（2026-12-23:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）9R：PARTIAL 7R・UNKNOWN 2R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 9R、NO_PRE_RACE_ODDS_TRIFECTA 9R、NO_PRE_RACE_ODDS_TRIO 2R）
- PAPER 実着順の組の行き先（B1・証拠のみ、9R×3券種）：購入 7／予算で削除 0／予想で除外 9／未生成・券種なし 11／役割馬の行き先 {'PURCHASED': 27}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、9R×3券種）：購入 3／予算で削除 3／予想で除外 12／未生成・券種なし 9／役割馬の行き先 {'PURCHASED': 54, 'BUDGET_COMPRESSED': 39}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 4R／W外 5R、2着が P2 役割 0R）：STATIC 0/4（平均3.75位）／STYLE_COND 1/4（平均3.0位） 救済1・喪失0／MARKET_COND 2/4（平均2.0位） 救済2・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 4R、2着が P2 役割 3R）：STATIC 4/5（平均4.8位）／STYLE_COND 5/5（平均4.6位） 救済1・喪失0／MARKET_COND 5/5（平均2.8位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 4 | 10,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:HIT_BUT_LOSS | P1 | 2 | 4,950 | SINGLE_OR_FEW (過大評価しない) |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 9 | 23,950 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
