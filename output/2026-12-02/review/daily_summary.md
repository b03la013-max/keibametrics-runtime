# 地方版 2026-12-02 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 8／PAPER PFS 143.5%／正式推薦 PFS 14.3%
- 第一失敗：{'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 4 | 55.4 | 20.0 | {'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 1} |
| SON | 4 | 210.3 | 8.6 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 12／正式試行 12・発走前送信 12（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 12／Signed FINAL 12／KRS5000 12／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 143.5%／正式推薦 14.3%／実購入なし
5. Learning：RESULT署名検証 8／学習状態保存 8／前Raceの学習状態を結合した正式Race 12（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 8 | 37.5% | 62.5% | 37.5% | 37.5% | 0.0% | 12.5% | 37.5% | 1.62 |
| 正式推薦 | 8 | 50.0% | 62.5% | 62.5% | 62.5% | 100.0% | 75.0% | 12.5% | 1.62 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中37.5%（無作為10.7%、差+26.8）／P2 平均1.0頭 的中37.5%（無作為10.7%、差+26.8）／P3 平均1.0頭 的中0.0%（無作為10.7%、差-10.7）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中62.5%（無作為32.1%、差+30.4）／P2 平均6.0頭 的中62.5%（無作為64.3%、差-1.8）／P3 平均9.62頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.38/40（選択性補正込み）・能力順位 13.58/20（8R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.1/40（選択性補正込み）・能力順位 13.07/20（8R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（9.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）2R・着順まで的中 1R／的中 5R のうち的中赤字 2R／損益分岐の倍率 平均 8.1倍／同じ点数を無作為に選んだ場合の期待PFS 23.9%（同じ8Rの実績 143.5%）／券種別 EXACTA 3点 PFS 150.0%／TRIFECTA 8点 PFS 250.0%／TRIO 40点 PFS 149.2%／WIDE 14点 PFS 65.0%／荒れ度（発走前・1番人気オッズ）MID 2R PFS 282.1% 的中赤字 0/1／SOLID 4R PFS 133.5% 的中赤字 0/2／UNKNOWN 2R PFS 31.4% 的中赤字 2/2／市場ミラーとの差 5R：実績 202.0% − ミラー 3.9% = Δ 198.2pt（95%区間 32.9〜371.4、最高1R除き 128.9pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（8R）／組だけ的中（三連単は外れ）2R・着順まで的中 1R／的中 4R のうち的中赤字 4R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 16.3%（同じ8Rの実績 14.3%）／券種別 EXACTA 150点 PFS 25.1%／TRIFECTA 330点 PFS 9.4%／荒れ度（発走前・1番人気オッズ）MID 2R PFS 17.2% 的中赤字 2/2／SOLID 4R PFS 1.4% 的中赤字 1/1／UNKNOWN 2R PFS 37.2% 的中赤字 1/1／市場ミラーとの差 5R：実績 8.0% − ミラー 14.8% = Δ -6.7pt（95%区間 -20.8〜3.4、最高1R除き -8.4pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、8R×3券種）：購入 5／予算で削除 0／予想で除外 5／未生成・券種なし 14／役割馬の行き先 {'PURCHASED': 24}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、8R×3券種）：購入 5／予算で削除 2／予想で除外 9／未生成・券種なし 8／役割馬の行き先 {'PURCHASED': 61, 'BUDGET_COMPRESSED': 16}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 3R／W外 5R、2着が P2 役割 1R）：STATIC 1/3（平均1.67位）／STYLE_COND 2/3（平均1.33位） 救済1・喪失0／MARKET_COND 1/3（平均4.0位） 救済1・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 3R、2着が P2 役割 3R）：STATIC 4/5（平均3.4位）／STYLE_COND 5/5（平均3.2位） 救済1・喪失0／MARKET_COND 2/3（平均5.0位） 救済0・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 4 | 17,130 | RECURRING |
| P1:ROLE_W_MISS | P1 | 3 | 16,440 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 12,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 8 | 41,130 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
