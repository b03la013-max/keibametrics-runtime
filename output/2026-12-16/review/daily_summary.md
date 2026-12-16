# 地方版 2026-12-16 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 18／PAPER PFS 51.0%／正式推薦 PFS 35.5%
- 第一失敗：{'CAPITAL_EFFICIENCY': 9, 'PREDICTION_ROLE_W': 7, 'PREDICTION_ROLE_P2': 1, 'NONE': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 6 | 44.2 | 19.3 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 1, 'PREDICTION_ROLE_P2': 1} |
| MIZ | 6 | 0.0 | 21.6 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 3} |
| SON | 6 | 107.0 | 64.3 | {'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_W': 3, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 26／正式試行 26・発走前送信 26（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 26／Signed FINAL 26／KRS5000 26／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 51.0%／正式推薦 35.5%／実購入なし
5. Learning：RESULT署名検証 19／学習状態保存 19／前Raceの学習状態を結合した正式Race 26（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 18 | 55.6% | 66.7% | 55.6% | 16.7% | 5.6% | 11.1% | 27.8% | 1.5 |
| 正式推薦 | 18 | 33.3% | 61.1% | 61.1% | 77.8% | 100.0% | 61.1% | 16.7% | 1.5 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中55.6%（無作為10.6%、差+45.0）／P2 平均1.0頭 的中16.7%（無作為10.6%、差+6.1）／P3 平均1.0頭 的中5.6%（無作為10.6%、差-5.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中61.1%（無作為31.7%、差+29.4）／P2 平均6.0頭 的中77.8%（無作為63.4%、差+14.3）／P3 平均9.72頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.33/40（選択性補正込み）・能力順位 14.39/20（18R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.09/40（選択性補正込み）・能力順位 13.79/20（18R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 0R／的中 8R のうち的中赤字 6R／損益分岐の倍率 平均 6.9倍／同じ点数を無作為に選んだ場合の期待PFS 30.2%（同じ18Rの実績 49.8%）／券種別 EXACTA 4点 PFS 495.0%／TRIO 90点 PFS 33.4%（返還 300円・1R、返還後の有効投資 8,700円で PFS 34.6%）／WIDE 32点 PFS 29.4%／WIN 2点 PFS 220.0%／荒れ度（発走前・1番人気オッズ）MID 8R PFS 88.0% 的中赤字 1/3／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 7R PFS 18.6% 的中赤字 4/4／UNKNOWN 2R PFS 44.3% 的中赤字 1/1／市場ミラーとの差 16R：実績 50.4% − ミラー 47.8% = Δ 2.6pt（95%区間 -39.2〜46.1、最高1R除き -14.5pt）／市場ミラー対象外 2/18R（2026-12-16:MIZ_01 NO_PREPOST_POPULARITY、2026-12-16:SON_01 NO_PREPOST_POPULARITY）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（18R）／組だけ的中（三連単は外れ）1R・着順まで的中 3R／的中 10R のうち的中赤字 9R／損益分岐の倍率 平均 29.2倍／同じ点数を無作為に選んだ場合の期待PFS 21.9%（同じ18Rの実績 34.5%）／券種別 EXACTA 216点 PFS 46.9%（返還 500円・1R、返還後の有効投資 21,100円で PFS 48.0%）／TRIFECTA 324点 PFS 26.3%（返還 1,000円・1R、返還後の有効投資 31,400円で PFS 27.1%）／荒れ度（発走前・1番人気オッズ）MID 8R PFS 27.3% 的中赤字 4/4／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 7R PFS 45.1% 的中赤字 3/4／UNKNOWN 2R PFS 50.5% 的中赤字 2/2／市場ミラーとの差 16R：実績 32.5% − ミラー 33.6% = Δ -1.1pt（95%区間 -35.3〜34.3、最高1R除き -13.7pt）／市場ミラー対象外 2/18R（2026-12-16:MIZ_01 NO_PREPOST_POPULARITY、2026-12-16:SON_01 NO_PREPOST_POPULARITY）
- PAPER 実着順の組の行き先（B1・証拠のみ、18R×3券種）：購入 7／予算で削除 0／予想で除外 13／未生成・券種なし 34／役割馬の行き先 {'PURCHASED': 54}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、18R×3券種）：購入 13／予算で削除 7／予想で除外 16／未生成・券種なし 18／役割馬の行き先 {'PURCHASED': 108, 'BUDGET_COMPRESSED': 67}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 8R、2着が P2 役割 2R）：STATIC 2/10（平均2.6位）／STYLE_COND 2/10（平均2.8位） 救済1・喪失1／MARKET_COND 5/9（平均1.67位） 救済3・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 7R、2着が P2 役割 10R）：STATIC 11/11（平均2.36位）／STYLE_COND 10/11（平均2.27位） 救済0・喪失1／MARKET_COND 8/9（平均2.11位） 救済0・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 9 | 16,580 | RECURRING |
| P1:ROLE_W_MISS | P1 | 7 | 19,500 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 18 | 39,080 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
