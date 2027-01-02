# 地方版 2027-01-02 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 12／PAPER PFS 15.6%／正式推薦 PFS 29.1%
- 第一失敗：{'CAPITAL_EFFICIENCY': 6, 'NONE': 2, 'PREDICTION_ROLE_W': 4}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：1R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 5 | 30.3 | 44.1 | {'CAPITAL_EFFICIENCY': 1, 'NONE': 2, 'PREDICTION_ROLE_W': 2} |
| NGY | 2 | 0.0 | 31.2 | {'PREDICTION_ROLE_W': 1, 'CAPITAL_EFFICIENCY': 1} |
| SON | 5 | 6.8 | 13.3 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 1} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 17／正式試行 17・発走前送信 17（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 17／Signed FINAL 17／KRS5000 17／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 15.6%／正式推薦 29.1%／実購入なし
5. Learning：RESULT署名検証 12／学習状態保存 12／前Raceの学習状態を結合した正式Race 17（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 12 | 41.7% | 66.7% | 41.7% | 25.0% | 16.7% | 0.0% | 16.7% | 1.5 |
| 正式推薦 | 12 | 41.7% | 66.7% | 66.7% | 83.3% | 100.0% | 83.3% | 33.3% | 1.75 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中41.7%（無作為8.7%、差+33.0）／P2 平均1.0頭 的中25.0%（無作為8.7%、差+16.3）／P3 平均1.0頭 的中16.7%（無作為8.7%、差+8.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中66.7%（無作為26.1%、差+40.6）／P2 平均6.0頭 的中83.3%（無作為52.2%、差+31.1）／P3 平均11.67頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.42/40（選択性補正込み）・能力順位 14.6/20（12R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 17.44/40（選択性補正込み）・能力順位 15.13/20（12R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）2R・着順まで的中 0R／的中 2R のうち的中赤字 1R／損益分岐の倍率 平均 7.3倍／同じ点数を無作為に選んだ場合の期待PFS 30.5%（同じ12Rの実績 15.6%）／券種別 TRIO 64点 PFS 17.3%／WIDE 24点 PFS 10.8%／荒れ度（発走前・1番人気オッズ）MID 8R PFS 19.3% 的中赤字 0/1／SOLID 3R PFS 0.0% 的中赤字 0/0／UNKNOWN 1R PFS 35.7% 的中赤字 1/1／市場ミラーとの差 11R：実績 13.8% − ミラー 23.6% = Δ -9.8pt（95%区間 -43.8〜29.5、最高1R除き -25.8pt）／市場ミラー対象外 1/12R（2027-01-02:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）12R：PARTIAL 12R（UNKNOWN の理由：NO_PRE_RACE_ODDS_TRIO 6R、NO_PRE_RACE_ODDS_WIDE 12R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（12R）／組だけ的中（三連単は外れ）1R・着順まで的中 4R／的中 9R のうち的中赤字 7R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 41.4%（同じ12Rの実績 29.1%）／券種別 EXACTA 222点 PFS 46.6%／TRIFECTA 498点 PFS 21.3%／荒れ度（発走前・1番人気オッズ）MID 8R PFS 32.5% 的中赤字 3/5／SOLID 3R PFS 26.4% 的中赤字 3/3／UNKNOWN 1R PFS 9.8% 的中赤字 1/1／市場ミラーとの差 11R：実績 30.9% − ミラー 51.9% = Δ -21.1pt（95%区間 -57.1〜0.0、最高1R除き -23.2pt）／市場ミラー対象外 1/12R（2027-01-02:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）12R：COMPUTED 5R・PARTIAL 6R・UNKNOWN 1R、Q_min 平均 0.019・回収割れの決着を含む 5R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 7R、NO_PRE_RACE_ODDS_TRIFECTA 6R）
- PAPER 実着順の組の行き先（B1・証拠のみ、12R×3券種）：購入 2／予算で削除 0／予想で除外 10／未生成・券種なし 24／役割馬の行き先 {'PURCHASED': 36}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、12R×3券種）：購入 13／予算で削除 4／予想で除外 7／未生成・券種なし 12／役割馬の行き先 {'PURCHASED': 94, 'BUDGET_COMPRESSED': 46}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 7R、2着が P2 役割 1R）：STATIC 1/5（平均3.6位）／STYLE_COND 1/5（平均3.8位） 救済0・喪失0／MARKET_COND 0/4（平均2.25位） 救済0・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 4R、2着が P2 役割 8R）：STATIC 8/8（平均1.5位）／STYLE_COND 8/8（平均1.62位） 救済0・喪失0／MARKET_COND 7/7（平均1.86位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 7 | 33,340 | RECURRING |
| P1:ROLE_W_MISS | P1 | 4 | 21,540 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 12 | 51,340 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
