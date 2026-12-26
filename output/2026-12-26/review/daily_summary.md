# 地方版 2026-12-26 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 15／PAPER PFS 31.1%／正式推薦 PFS 261.6%
- 第一失敗：{'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_P2': 3, 'NONE': 1}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：2R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 2 | 0.0 | 6.0 | {'PREDICTION_ROLE_W': 2} |
| MIZ | 10 | 44.0 | 13.0 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 3} |
| SAG | 3 | 0.0 | 1260.8 | {'NONE': 1, 'PREDICTION_ROLE_W': 1, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 21／正式試行 21・発走前送信 21（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 21／Signed FINAL 21／KRS5000 21／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 31.1%／正式推薦 261.6%／実購入なし
5. Learning：RESULT署名検証 15／学習状態保存 15／前Raceの学習状態を結合した正式Race 21（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 15 | 6.7% | 60.0% | 6.7% | 6.7% | 0.0% | 6.7% | 20.0% | 1.73 |
| 正式推薦 | 15 | 26.7% | 60.0% | 60.0% | 80.0% | 100.0% | 66.7% | 20.0% | 1.53 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中6.7%（無作為9.6%、差-3.0）／P2 平均1.0頭 的中6.7%（無作為9.6%、差-3.0）／P3 平均1.0頭 的中0.0%（無作為9.6%、差-9.6）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中60.0%（無作為28.9%、差+31.1）／P2 平均6.0頭 的中80.0%（無作為57.7%、差+22.3）／P3 平均10.53頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 10.53/40（選択性補正込み）・能力順位 13.3/20（15R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.24/40（選択性補正込み）・能力順位 13.58/20（15R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（5.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）2R・着順まで的中 1R／的中 3R のうち的中赤字 1R／損益分岐の倍率 平均 7.9倍／同じ点数を無作為に選んだ場合の期待PFS 51.0%（同じ15Rの実績 30.6%）／券種別 EXACTA 5点 PFS 34.0%／TRIFECTA 8点 PFS 105.0%／TRIO 81点 PFS 28.8%（返還 100円・1R、返還後の有効投資 8,000円で PFS 29.1%）／WIDE 26点 PFS 13.8%（返還 100円・1R、返還後の有効投資 2,500円で PFS 14.4%）／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 8R PFS 18.7% 的中赤字 0/1／SOLID 6R PFS 30.0% 的中赤字 1/1／UNKNOWN 1R PFS 147.1% 的中赤字 0/1／市場ミラーとの差 14R：実績 23.4% − ミラー 50.7% = Δ -27.3pt（95%区間 -104.6〜32.2、最高1R除き -45.6pt）／市場ミラー対象外 1/15R（2026-12-26:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）15R：PARTIAL 15R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 2R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 15R、NO_PRE_RACE_ODDS_WIDE 13R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（15R）／組だけ的中（三連単は外れ）3R・着順まで的中 2R／的中 8R のうち的中赤字 7R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 68.9%（同じ15Rの実績 261.6%）／券種別 EXACTA 234点 PFS 317.3%／TRIFECTA 655点 PFS 245.0%／TRIO 11点 PFS 65.5%／荒れ度（発走前・1番人気オッズ）MID 8R PFS 476.7% 的中赤字 3/4／SOLID 6R PFS 4.9% 的中赤字 3/3／UNKNOWN 1R PFS 81.3% 的中赤字 1/1／市場ミラーとの差 14R：実績 274.5% − ミラー 44.4% = Δ 230.2pt（95%区間 -72.8〜788.4、最高1R除き -41.9pt）／市場ミラー対象外 1/15R（2026-12-26:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）15R：PARTIAL 14R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 15R、NO_PRE_RACE_ODDS_TRIFECTA 15R）
- PAPER 実着順の組の行き先（B1・証拠のみ、15R×3券種）：購入 5／予算で削除 0／予想で除外 13／未生成・券種なし 27／役割馬の行き先 {'PURCHASED': 45}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、15R×3券種）：購入 10／予算で削除 5／予想で除外 17／未生成・券種なし 13／役割馬の行き先 {'BUDGET_COMPRESSED': 44, 'PURCHASED': 114}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 1R／W外 14R、2着が P2 役割 1R）：STATIC 1/1（平均1.0位）／STYLE_COND 1/1（平均1.0位） 救済0・喪失0／MARKET_COND 1/1（平均1.0位） 救済0・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 6R、2着が P2 役割 6R）：STATIC 6/9（平均4.0位）／STYLE_COND 6/9（平均4.33位） 救済0・喪失0／MARKET_COND 7/8（平均3.62位） 救済2・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 7 | 32,510 | RECURRING |
| P1:ROLE_W_MISS | P1 | 6 | 34,650 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 18,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 15 | 74,510 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
