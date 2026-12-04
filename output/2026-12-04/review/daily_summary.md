# 地方版 2026-12-04 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 34／PAPER PFS 69.9%／正式推薦 PFS 189.2%
- 第一失敗：{'CAPITAL_EFFICIENCY': 16, 'PREDICTION_ROLE_W': 11, 'NONE': 7}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 12 | 52.2 | 119.7 | {'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_W': 4, 'NONE': 1} |
| OHI | 10 | 78.6 | 122.1 | {'PREDICTION_ROLE_W': 2, 'NONE': 3, 'CAPITAL_EFFICIENCY': 5} |
| SON | 12 | 82.7 | 314.5 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 4, 'NONE': 3} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 35／正式試行 35・発走前送信 35（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 35／Signed FINAL 35／KRS5000 35／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 69.9%／正式推薦 189.2%／実購入なし
5. Learning：RESULT署名検証 34／学習状態保存 34／前Raceの学習状態を結合した正式Race 35（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 34 | 35.3% | 67.6% | 35.3% | 23.5% | 26.5% | 14.7% | 35.3% | 1.85 |
| 正式推薦 | 34 | 38.2% | 67.6% | 67.6% | 88.2% | 100.0% | 79.4% | 47.1% | 1.65 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中35.3%（無作為10.5%、差+24.8）／P2 平均1.0頭 的中23.5%（無作為10.5%、差+13.1）／P3 平均1.0頭 的中26.5%（無作為10.5%、差+16.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中67.6%（無作為31.4%、差+36.3）／P2 平均5.94頭 的中88.2%（無作為61.6%、差+26.6）／P3 平均10.15頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.94/40（選択性補正込み）・能力順位 14.37/20（34R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.68/40（選択性補正込み）・能力順位 13.91/20（34R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（6.7%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）12R・着順まで的中 0R／的中 19R のうち的中赤字 12R／損益分岐の倍率 平均 7.9倍／同じ点数を無作為に選んだ場合の期待PFS 63.2%（同じ34Rの実績 69.9%）／券種別 EXACTA 19点 PFS 230.0%／TRIFECTA 24点 PFS 0.0%／TRIO 172点 PFS 63.4%／WIDE 50点 PFS 61.2%／WIN 5点 PFS 104.0%／荒れ度（発走前・1番人気オッズ）MID 16R PFS 86.8% 的中赤字 5/9／OPEN 2R PFS 0.0% 的中赤字 0/0／SOLID 14R PFS 65.8% 的中赤字 6/9／UNKNOWN 2R PFS 47.0% 的中赤字 1/1／市場ミラーとの差 32R：実績 72.0% − ミラー 65.6% = Δ 6.4pt（95%区間 -59.9〜73.8、最高1R除き -15.0pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（34R）／組だけ的中（三連単は外れ）9R・着順まで的中 16R／的中 27R のうち的中赤字 18R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 93.8%（同じ34Rの実績 189.2%）／券種別 EXACTA 630点 PFS 175.1%／TRIFECTA 1409点 PFS 195.5%／荒れ度（発走前・1番人気オッズ）MID 16R PFS 106.0% 的中赤字 8/13／OPEN 2R PFS 1546.5% 的中赤字 0/1／SOLID 14R PFS 114.8% 的中赤字 9/12／UNKNOWN 2R PFS 17.5% 的中赤字 1/1／市場ミラーとの差 31R：実績 205.2% − ミラー 51.0% = Δ 154.2pt（95%区間 9.7〜389.4、最高1R除き 56.2pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、34R×3券種）：購入 16／予算で削除 0／予想で除外 29／未生成・券種なし 57／役割馬の行き先 {'PURCHASED': 102}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、34R×3券種）：購入 40／予算で削除 10／予想で除外 18／未生成・券種なし 34／役割馬の行き先 {'PURCHASED': 257, 'BUDGET_COMPRESSED': 88}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 12R／W外 22R、2着が P2 役割 5R）：STATIC 5/12（平均2.25位）／STYLE_COND 6/12（平均2.33位） 救済1・喪失0／MARKET_COND 5/11（平均2.64位） 救済3・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 23R／W外 11R、2着が P2 役割 23R）：STATIC 23/23（平均2.65位）／STYLE_COND 23/23（平均2.65位） 救済0・喪失0／MARKET_COND 20/22（平均2.82位） 救済0・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 18 | 75,220 | RECURRING |
| P1:ROLE_W_MISS | P1 | 11 | 51,620 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 34 | 117,220 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 3 | 9,690 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
