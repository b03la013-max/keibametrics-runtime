# 地方版 2026-12-22 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 46／PAPER PFS 97.5%／正式推薦 PFS 41.5%
- 第一失敗：{'PREDICTION_ROLE_W': 19, 'NONE': 5, 'CAPITAL_EFFICIENCY': 15, 'PREDICTION_ROLE_P2': 7}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：2R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 12 | 229.2 | 76.6 | {'PREDICTION_ROLE_W': 3, 'NONE': 3, 'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_P2': 1} |
| NGY | 10 | 32.4 | 73.7 | {'PREDICTION_ROLE_W': 4, 'PREDICTION_ROLE_P2': 1, 'NONE': 1, 'CAPITAL_EFFICIENCY': 4} |
| SON | 12 | 95.0 | 14.0 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 2, 'NONE': 1} |
| URW | 12 | 27.7 | 5.5 | {'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 7} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 48／正式試行 48・発走前送信 48（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 48／Signed FINAL 48／KRS5000 48／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 97.5%／正式推薦 41.5%／実購入なし
5. Learning：RESULT署名検証 46／学習状態保存 46／前Raceの学習状態を結合した正式Race 48（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 46 | 41.3% | 71.7% | 41.3% | 21.7% | 26.1% | 21.7% | 32.6% | 1.72 |
| 正式推薦 | 46 | 34.8% | 58.7% | 58.7% | 82.6% | 100.0% | 63.0% | 28.3% | 1.65 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中41.3%（無作為9.4%、差+31.9）／P2 平均1.0頭 的中21.7%（無作為9.4%、差+12.3）／P3 平均1.0頭 的中26.1%（無作為9.4%、差+16.6）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中58.7%（無作為28.3%、差+30.4）／P2 平均6.0頭 的中82.6%（無作為56.6%、差+26.0）／P3 平均10.72頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 17.11/40（選択性補正込み）・能力順位 14.75/20（46R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.86/40（選択性補正込み）・能力順位 14.53/20（46R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 4,200円（10.4%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）13R・着順まで的中 2R／的中 22R のうち的中赤字 14R／損益分岐の倍率 平均 8.7倍／同じ点数を無作為に選んだ場合の期待PFS 54.6%（同じ46Rの実績 96.1%）／券種別 EXACTA 35点 PFS 126.3%／TRIFECTA 56点 PFS 90.0%／TRIO 243点 PFS 98.1%（返還 500円・1R、返還後の有効投資 23,800円で PFS 100.1%）／WIDE 64点 PFS 70.9%（返還 100円・1R、返還後の有効投資 6,300円で PFS 72.1%）／WIN 7点 PFS 154.3%／荒れ度（発走前・1番人気オッズ）MID 17R PFS 45.2% 的中赤字 4/7／SOLID 28R PFS 126.7% 的中赤字 10/15／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 45R：実績 97.8% − ミラー 33.8% = Δ 64.0pt（95%区間 1.3〜155.2、最高1R除き 26.6pt）／市場ミラー対象外 1/46R（2026-12-22:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）46R：PARTIAL 44R・UNKNOWN 2R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 14R、NO_PRE_RACE_ODDS_TRIFECTA 7R、NO_PRE_RACE_ODDS_TRIO 46R、NO_PRE_RACE_ODDS_WIDE 32R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 35,600円（12.9%）／保護層の資金比率 0.0（46R）／組だけ的中（三連単は外れ）11R・着順まで的中 11R／的中 22R のうち的中赤字 17R／損益分岐の倍率 平均 59.2倍／同じ点数を無作為に選んだ場合の期待PFS 47.8%（同じ46Rの実績 41.0%）／券種別 EXACTA 707点 PFS 50.3%（返還 700円・1R、返還後の有効投資 70,000円で PFS 50.8%）／TRIFECTA 1909点 PFS 30.8%（返還 2,900円・1R、返還後の有効投資 188,000円で PFS 31.3%）／TRIO 144点 PFS 129.9%／荒れ度（発走前・1番人気オッズ）MID 17R PFS 12.0% 的中赤字 8/8／SOLID 28R PFS 61.3% 的中赤字 9/14／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 45R：実績 41.9% − ミラー 25.0% = Δ 16.9pt（95%区間 -10.5〜56.5、最高1R除き 2.1pt）／市場ミラー対象外 1/46R（2026-12-22:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）46R：PARTIAL 34R・UNKNOWN 12R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 46R、NO_PRE_RACE_ODDS_TRIFECTA 46R、NO_PRE_RACE_ODDS_TRIO 12R）
- PAPER 実着順の組の行き先（B1・証拠のみ、46R×3券種）：購入 25／予算で削除 0／予想で除外 42／未生成・券種なし 71／役割馬の行き先 {'PURCHASED': 138}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、46R×3券種）：購入 39／予算で削除 13／予想で除外 50／未生成・券種なし 36／役割馬の行き先 {'PURCHASED': 347, 'BUDGET_COMPRESSED': 146}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 19R／W外 27R、2着が P2 役割 8R）：STATIC 8/19（平均3.16位）／STYLE_COND 6/19（平均3.11位） 救済0・喪失2／MARKET_COND 5/19（平均3.68位） 救済1・喪失4
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 27R／W外 19R、2着が P2 役割 20R）：STATIC 23/27（平均3.33位）／STYLE_COND 23/27（平均3.44位） 救済0・喪失0／MARKET_COND 22/27（平均3.3位） 救済2・喪失3

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 19 | 108,640 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 17 | 78,700 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 7 | 42,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 46 | 219,100 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
