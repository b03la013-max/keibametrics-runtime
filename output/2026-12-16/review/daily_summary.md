# 地方版 2026-12-16 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 19／PAPER PFS 51.7%／正式推薦 PFS 33.6%
- 第一失敗：{'CAPITAL_EFFICIENCY': 9, 'PREDICTION_ROLE_W': 8, 'PREDICTION_ROLE_P2': 1, 'NONE': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 6 | 44.2 | 19.3 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 1, 'PREDICTION_ROLE_P2': 1} |
| MIZ | 6 | 0.0 | 21.6 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 3} |
| SON | 7 | 101.2 | 55.1 | {'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_W': 4, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 26／正式試行 26・発走前送信 26（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 26／Signed FINAL 26／KRS5000 26／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 51.7%／正式推薦 33.6%／実購入なし
5. Learning：RESULT署名検証 21／学習状態保存 21／前Raceの学習状態を結合した正式Race 26（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 19 | 52.6% | 68.4% | 52.6% | 21.1% | 5.3% | 10.5% | 31.6% | 1.58 |
| 正式推薦 | 19 | 31.6% | 57.9% | 57.9% | 78.9% | 100.0% | 57.9% | 15.8% | 1.53 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中52.6%（無作為10.5%、差+42.1）／P2 平均1.0頭 的中21.1%（無作為10.5%、差+10.6）／P3 平均1.0頭 的中5.3%（無作為10.5%、差-5.2）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中57.9%（無作為31.5%、差+26.4）／P2 平均6.0頭 的中78.9%（無作為63.0%、差+16.0）／P3 平均9.79頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.53/40（選択性補正込み）・能力順位 14.56/20（19R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.0/40（選択性補正込み）・能力順位 13.89/20（19R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 0R／的中 9R のうち的中赤字 7R／損益分岐の倍率 平均 6.9倍／同じ点数を無作為に選んだ場合の期待PFS 28.9%（同じ19Rの実績 50.6%）／券種別 EXACTA 4点 PFS 495.0%／TRIO 95点 PFS 35.2%（返還 300円・1R、返還後の有効投資 9,200円で PFS 36.3%）／WIDE 34点 PFS 31.5%／WIN 2点 PFS 220.0%／荒れ度（発走前・1番人気オッズ）MID 8R PFS 88.0% 的中赤字 1/3／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 8R PFS 24.5% 的中赤字 5/5／UNKNOWN 2R PFS 44.3% 的中赤字 1/1／市場ミラーとの差 17R：実績 51.3% − ミラー 47.8% = Δ 3.6pt（95%区間 -34.0〜43.2、最高1R除き -12.5pt）／市場ミラー対象外 2/19R（2026-12-16:MIZ_01 NO_PREPOST_POPULARITY、2026-12-16:SON_01 NO_PREPOST_POPULARITY）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（19R）／組だけ的中（三連単は外れ）2R・着順まで的中 3R／的中 10R のうち的中赤字 9R／損益分岐の倍率 平均 29.2倍／同じ点数を無作為に選んだ場合の期待PFS 21.7%（同じ19Rの実績 32.7%）／券種別 EXACTA 228点 PFS 44.4%（返還 500円・1R、返還後の有効投資 22,300円で PFS 45.4%）／TRIFECTA 342点 PFS 24.9%（返還 1,000円・1R、返還後の有効投資 33,200円で PFS 25.6%）／荒れ度（発走前・1番人気オッズ）MID 8R PFS 27.3% 的中赤字 4/4／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 8R PFS 39.5% 的中赤字 3/4／UNKNOWN 2R PFS 50.5% 的中赤字 2/2／市場ミラーとの差 17R：実績 30.6% − ミラー 31.6% = Δ -1.0pt（95%区間 -32.7〜32.5、最高1R除き -12.9pt）／市場ミラー対象外 2/19R（2026-12-16:MIZ_01 NO_PREPOST_POPULARITY、2026-12-16:SON_01 NO_PREPOST_POPULARITY）
- PAPER 実着順の組の行き先（B1・証拠のみ、19R×3券種）：購入 8／予算で削除 0／予想で除外 13／未生成・券種なし 36／役割馬の行き先 {'PURCHASED': 57}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、19R×3券種）：購入 13／予算で削除 7／予想で除外 18／未生成・券種なし 19／役割馬の行き先 {'PURCHASED': 114, 'BUDGET_COMPRESSED': 72}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 9R、2着が P2 役割 2R）：STATIC 2/10（平均2.6位）／STYLE_COND 2/10（平均2.8位） 救済1・喪失1／MARKET_COND 5/9（平均1.67位） 救済3・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 8R、2着が P2 役割 10R）：STATIC 11/11（平均2.36位）／STYLE_COND 10/11（平均2.27位） 救済0・喪失1／MARKET_COND 8/9（平均2.11位） 救済0・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 9 | 16,580 | RECURRING |
| P1:ROLE_W_MISS | P1 | 8 | 22,500 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 19 | 42,080 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
