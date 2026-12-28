# 地方版 2026-12-28 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 11／PAPER PFS 32.6%／正式推薦 PFS 54.4%
- 第一失敗：{'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 3, 'NONE': 2, 'PREDICTION_ROLE_P2': 1}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：0R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 10 | 24.2 | 46.0 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 3, 'NONE': 1, 'PREDICTION_ROLE_P2': 1} |
| OHI | 1 | 140.0 | 138.5 | {'NONE': 1} |

## 日次自律監査

1. 配送：管理 22R／PAPER発走前送信 15／正式試行 15・発走前送信 15（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 15／Signed FINAL 15／KRS5000 15／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 32.6%／正式推薦 54.4%／実購入なし
5. Learning：RESULT署名検証 12／学習状態保存 12／前Raceの学習状態を結合した正式Race 15（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 11 | 36.4% | 63.6% | 36.4% | 18.2% | 36.4% | 18.2% | 27.3% | 1.64 |
| 正式推薦 | 11 | 36.4% | 54.5% | 54.5% | 72.7% | 100.0% | 54.5% | 45.5% | 1.55 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中36.4%（無作為12.2%、差+24.1）／P2 平均1.0頭 的中18.2%（無作為12.2%、差+5.9）／P3 平均1.0頭 的中36.4%（無作為12.2%、差+24.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中54.5%（無作為36.7%、差+17.8）／P2 平均6.0頭 的中72.7%（無作為73.5%、差-0.8）／P3 平均8.45頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 17.0/40（選択性補正込み）・能力順位 13.08/20（11R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 11.99/40（選択性補正込み）・能力順位 12.52/20（11R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（12.5%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）3R・着順まで的中 0R／的中 5R のうち的中赤字 2R／損益分岐の倍率 平均 8.7倍／同じ点数を無作為に選んだ場合の期待PFS 60.2%（同じ11Rの実績 32.6%）／券種別 EXACTA 8点 PFS 61.2%／TRIFECTA 16点 PFS 0.0%／TRIO 55点 PFS 32.5%／WIDE 16点 PFS 40.6%／WIN 1点 PFS 200.0%／荒れ度（発走前・1番人気オッズ）MID 2R PFS 62.7% 的中赤字 0/1／SOLID 8R PFS 29.6% 的中赤字 2/4／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 10R：実績 35.2% − ミラー 83.1% = Δ -48.0pt（95%区間 -105.0〜-11.5、最高1R除き -52.1pt）／市場ミラー対象外 1/11R（2026-12-28:KSM_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）11R：PARTIAL 11R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 3R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 8R、NO_PRE_RACE_ODDS_WIDE 8R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 2,600円（3.9%）／保護層の資金比率 0.0（11R）／組だけ的中（三連単は外れ）0R・着順まで的中 5R／的中 5R のうち的中赤字 3R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 48.5%（同じ11Rの実績 54.4%）／券種別 EXACTA 165点 PFS 42.2%／TRIFECTA 489点 PFS 57.6%／TRIO 6点 PFS 133.3%／荒れ度（発走前・1番人気オッズ）MID 2R PFS 12.2% 的中赤字 1/1／SOLID 8R PFS 71.8% 的中赤字 2/4／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 10R：実績 59.9% − ミラー 58.8% = Δ 1.1pt（95%区間 -61.2〜85.2、最高1R除き -34.9pt）／市場ミラー対象外 1/11R（2026-12-28:KSM_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）11R：COMPUTED 1R・PARTIAL 9R・UNKNOWN 1R、Q_min 平均 0.0・回収割れの決着を含む 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 10R、NO_PRE_RACE_ODDS_TRIFECTA 8R、NO_PRE_RACE_ODDS_TRIO 1R）
- PAPER 実着順の組の行き先（B1・証拠のみ、11R×3券種）：購入 4／予算で削除 0／予想で除外 12／未生成・券種なし 17／役割馬の行き先 {'PURCHASED': 33}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、11R×3券種）：購入 11／予算で削除 0／予想で除外 12／未生成・券種なし 10／役割馬の行き先 {'PURCHASED': 81, 'BUDGET_COMPRESSED': 12}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 4R／W外 7R、2着が P2 役割 2R）：STATIC 2/4（平均2.5位）／STYLE_COND 2/4（平均2.75位） 救済0・喪失0／MARKET_COND 1/4（平均3.5位） 救済0・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 6R／W外 5R、2着が P2 役割 5R）：STATIC 6/6（平均3.33位）／STYLE_COND 6/6（平均3.33位） 救済0・喪失0／MARKET_COND 6/6（平均3.33位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 5 | 30,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 3 | 9,920 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 11 | 45,920 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
