# 地方版 2026-12-04 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 35／PAPER PFS 67.6%／正式推薦 PFS 184.7%
- 第一失敗：{'CAPITAL_EFFICIENCY': 17, 'PREDICTION_ROLE_W': 11, 'NONE': 7}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 12 | 52.2 | 119.7 | {'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_W': 4, 'NONE': 1} |
| OHI | 11 | 70.8 | 113.8 | {'PREDICTION_ROLE_W': 2, 'NONE': 3, 'CAPITAL_EFFICIENCY': 6} |
| SON | 12 | 82.7 | 314.5 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 4, 'NONE': 3} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 36／正式試行 36・発走前送信 36（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 36／Signed FINAL 36／KRS5000 36／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 67.6%／正式推薦 184.7%／実購入なし
5. Learning：RESULT署名検証 35／学習状態保存 35／前Raceの学習状態を結合した正式Race 36（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 35 | 34.3% | 65.7% | 34.3% | 22.9% | 25.7% | 14.3% | 34.3% | 1.83 |
| 正式推薦 | 35 | 40.0% | 68.6% | 68.6% | 88.6% | 100.0% | 80.0% | 45.7% | 1.63 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中34.3%（無作為10.4%、差+23.9）／P2 平均1.0頭 的中22.9%（無作為10.4%、差+12.5）／P3 平均1.0頭 的中25.7%（無作為10.4%、差+15.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中68.6%（無作為31.1%、差+37.5）／P2 平均5.94頭 的中88.6%（無作為61.1%、差+27.5）／P3 平均10.26頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.63/40（選択性補正込み）・能力順位 14.36/20（35R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.85/40（選択性補正込み）・能力順位 13.98/20（35R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（6.5%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）12R・着順まで的中 0R／的中 19R のうち的中赤字 12R／損益分岐の倍率 平均 8.0倍／同じ点数を無作為に選んだ場合の期待PFS 61.7%（同じ35Rの実績 67.6%）／券種別 EXACTA 19点 PFS 230.0%／TRIFECTA 24点 PFS 0.0%／TRIO 179点 PFS 60.9%／WIDE 52点 PFS 58.8%／WIN 5点 PFS 104.0%／荒れ度（発走前・1番人気オッズ）MID 17R PFS 80.6% 的中赤字 5/9／OPEN 2R PFS 0.0% 的中赤字 0/0／SOLID 14R PFS 65.8% 的中赤字 6/9／UNKNOWN 2R PFS 47.0% 的中赤字 1/1／市場ミラーとの差 33R：実績 69.5% − ミラー 67.6% = Δ 1.8pt（95%区間 -62.5〜68.4、最高1R除き -18.9pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（35R）／組だけ的中（三連単は外れ）9R・着順まで的中 16R／的中 28R のうち的中赤字 19R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 91.4%（同じ35Rの実績 184.7%）／券種別 EXACTA 651点 PFS 172.3%／TRIFECTA 1448点 PFS 190.2%／荒れ度（発走前・1番人気オッズ）MID 17R PFS 101.6% 的中赤字 9/14／OPEN 2R PFS 1546.5% 的中赤字 0/1／SOLID 14R PFS 114.8% 的中赤字 9/12／UNKNOWN 2R PFS 17.5% 的中赤字 1/1／市場ミラーとの差 32R：実績 199.8% − ミラー 50.4% = Δ 149.4pt（95%区間 8.1〜372.0、最高1R除き 54.4pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、35R×3券種）：購入 16／予算で削除 0／予想で除外 30／未生成・券種なし 59／役割馬の行き先 {'PURCHASED': 105}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、35R×3券種）：購入 41／予算で削除 11／予想で除外 18／未生成・券種なし 35／役割馬の行き先 {'PURCHASED': 265, 'BUDGET_COMPRESSED': 94}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 12R／W外 23R、2着が P2 役割 5R）：STATIC 5/12（平均2.25位）／STYLE_COND 6/12（平均2.33位） 救済1・喪失0／MARKET_COND 5/11（平均2.64位） 救済3・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 24R／W外 11R、2着が P2 役割 24R）：STATIC 24/24（平均2.67位）／STYLE_COND 24/24（平均2.67位） 救済0・喪失0／MARKET_COND 21/23（平均2.74位） 救済0・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 19 | 79,330 | RECURRING |
| P1:ROLE_W_MISS | P1 | 11 | 51,620 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 35 | 121,330 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 3 | 9,690 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
