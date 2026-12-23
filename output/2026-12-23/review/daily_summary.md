# 地方版 2026-12-23 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 7／PAPER PFS 93.9%／正式推薦 PFS 2.2%
- 第一失敗：{'PREDICTION_ROLE_W': 4, 'PREDICTION_ROLE_P2': 1, 'TICKET_SELECTION': 1, 'CAPITAL_EFFICIENCY': 1}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：0R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 2 | 0.0 | 0.0 | {'PREDICTION_ROLE_W': 1, 'PREDICTION_ROLE_P2': 1} |
| SON | 4 | 153.2 | 3.5 | {'PREDICTION_ROLE_W': 2, 'TICKET_SELECTION': 1, 'CAPITAL_EFFICIENCY': 1} |
| URW | 1 | 0.0 | 0.0 | {'PREDICTION_ROLE_W': 1} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 13／正式試行 13・発走前送信 13（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 13／Signed FINAL 13／KRS5000 13／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 93.9%／正式推薦 2.2%／実購入なし
5. Learning：RESULT署名検証 8／学習状態保存 8／前Raceの学習状態を結合した正式Race 13（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 7 | 42.9% | 42.9% | 42.9% | 0.0% | 28.6% | 28.6% | 14.3% | 1.14 |
| 正式推薦 | 7 | 14.3% | 42.9% | 42.9% | 57.1% | 100.0% | 42.9% | 0.0% | 0.86 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中42.9%（無作為10.3%、差+32.5）／P2 平均1.0頭 的中0.0%（無作為10.3%、差-10.3）／P3 平均1.0頭 的中28.6%（無作為10.3%、差+18.2）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中42.9%（無作為31.0%、差+11.8）／P2 平均6.0頭 的中57.1%（無作為62.1%、差-4.9）／P3 平均9.86頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.0/40（選択性補正込み）・能力順位 12.47/20（7R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 11.21/40（選択性補正込み）・能力順位 11.13/20（7R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（17.6%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）0R・着順まで的中 1R／的中 2R のうち的中赤字 1R／損益分岐の倍率 平均 8.9倍／同じ点数を無作為に選んだ場合の期待PFS 41.9%（同じ7Rの実績 85.6%）／券種別 EXACTA 8点 PFS 52.5%／TRIFECTA 16点 PFS 215.6%／TRIO 35点 PFS 45.4%（返還 400円・1R、返還後の有効投資 3,100円で PFS 51.3%）／WIDE 8点 PFS 45.0%（返還 200円・1R、返還後の有効投資 600円で PFS 60.0%）／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 3R PFS 0.0% 的中赤字 0/0／SOLID 3R PFS 165.5% 的中赤字 0/1／UNKNOWN 1R PFS 51.4% 的中赤字 1/1／市場ミラーとの差 6R：実績 89.5% − ミラー 291.3% = Δ -201.8pt（95%区間 -726.5〜120.7、最高1R除き -385.6pt）／市場ミラー対象外 1/7R（2026-12-23:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）7R：PARTIAL 7R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 3R、NO_PRE_RACE_ODDS_TRIFECTA 2R、NO_PRE_RACE_ODDS_TRIO 7R、NO_PRE_RACE_ODDS_WIDE 4R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（5.7%）／保護層の資金比率 0.0（7R）／組だけ的中（三連単は外れ）0R・着順まで的中 0R／的中 1R のうち的中赤字 1R／損益分岐の倍率 平均 27.1倍／同じ点数を無作為に選んだ場合の期待PFS 57.7%（同じ7Rの実績 2.0%）／券種別 EXACTA 84点 PFS 5.0%（返還 600円・1R、返還後の有効投資 7,800円で PFS 5.4%）／TRIFECTA 102点 PFS 0.0%（返還 1,400円・1R、返還後の有効投資 8,800円で PFS 0.0%）／TRIO 24点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 3R PFS 0.0% 的中赤字 0/0／SOLID 3R PFS 6.0% 的中赤字 1/1／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 6R：実績 2.3% − ミラー 15.0% = Δ -12.7pt（95%区間 -32.1〜0.0、最高1R除き -15.2pt）／市場ミラー対象外 1/7R（2026-12-23:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）7R：PARTIAL 5R・UNKNOWN 2R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 7R、NO_PRE_RACE_ODDS_TRIFECTA 7R、NO_PRE_RACE_ODDS_TRIO 2R）
- PAPER 実着順の組の行き先（B1・証拠のみ、7R×3券種）：購入 3／予算で削除 0／予想で除外 9／未生成・券種なし 9／役割馬の行き先 {'PURCHASED': 21}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、7R×3券種）：購入 1／予算で削除 3／予想で除外 10／未生成・券種なし 7／役割馬の行き先 {'PURCHASED': 42, 'BUDGET_COMPRESSED': 27}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 3R／W外 4R、2着が P2 役割 0R）：STATIC 0/3（平均4.33位）／STYLE_COND 0/3（平均3.67位） 救済0・喪失0／MARKET_COND 1/3（平均2.33位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 3R／W外 4R、2着が P2 役割 2R）：STATIC 2/3（平均5.0位）／STYLE_COND 3/3（平均4.67位） 救済1・喪失0／MARKET_COND 3/3（平均3.0位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 4 | 10,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:HIT_BUT_LOSS | P1 | 1 | 2,580 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 7 | 18,580 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
