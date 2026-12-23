# 地方版 2026-12-23 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 8／PAPER PFS 85.0%／正式推薦 PFS 4.8%
- 第一失敗：{'PREDICTION_ROLE_W': 4, 'PREDICTION_ROLE_P2': 1, 'TICKET_SELECTION': 1, 'CAPITAL_EFFICIENCY': 2}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：0R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 2 | 0.0 | 0.0 | {'PREDICTION_ROLE_W': 1, 'PREDICTION_ROLE_P2': 1} |
| SON | 5 | 122.8 | 7.0 | {'PREDICTION_ROLE_W': 2, 'TICKET_SELECTION': 1, 'CAPITAL_EFFICIENCY': 2} |
| URW | 1 | 0.0 | 0.0 | {'PREDICTION_ROLE_W': 1} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 13／正式試行 13・発走前送信 13（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 13／Signed FINAL 13／KRS5000 13／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 85.0%／正式推薦 4.8%／実購入なし
5. Learning：RESULT署名検証 9／学習状態保存 9／前Raceの学習状態を結合した正式Race 13（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 8 | 50.0% | 50.0% | 50.0% | 0.0% | 25.0% | 37.5% | 25.0% | 1.38 |
| 正式推薦 | 8 | 25.0% | 50.0% | 50.0% | 62.5% | 100.0% | 50.0% | 12.5% | 1.0 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中50.0%（無作為10.1%、差+39.9）／P2 平均1.0頭 的中0.0%（無作為10.1%、差-10.1）／P3 平均1.0頭 的中25.0%（無作為10.1%、差+14.9）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中50.0%（無作為30.3%、差+19.7）／P2 平均6.0頭 的中62.5%（無作為60.6%、差+1.9）／P3 平均10.12頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.88/40（選択性補正込み）・能力順位 13.22/20（8R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.74/40（選択性補正込み）・能力順位 11.98/20（8R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（21.4%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）0R・着順まで的中 2R／的中 3R のうち的中赤字 2R／損益分岐の倍率 平均 9.8倍／同じ点数を無作為に選んだ場合の期待PFS 34.0%（同じ8Rの実績 78.9%）／券種別 EXACTA 11点 PFS 61.8%／TRIFECTA 24点 PFS 159.2%／TRIO 40点 PFS 44.2%（返還 400円・1R、返還後の有効投資 3,600円で PFS 49.2%）／WIDE 8点 PFS 45.0%（返還 200円・1R、返還後の有効投資 600円で PFS 60.0%）／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 3R PFS 0.0% 的中赤字 0/0／SOLID 4R PFS 128.0% 的中赤字 1/2／UNKNOWN 1R PFS 51.4% 的中赤字 1/1／市場ミラーとの差 7R：実績 81.4% − ミラー 241.3% = Δ -159.9pt（95%区間 -599.9〜112.8、最高1R除き -284.4pt）／市場ミラー対象外 1/8R（2026-12-23:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）8R：PARTIAL 8R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 4R、NO_PRE_RACE_ODDS_TRIFECTA 3R、NO_PRE_RACE_ODDS_TRIO 8R、NO_PRE_RACE_ODDS_WIDE 4R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（5.0%）／保護層の資金比率 0.0（8R）／組だけ的中（三連単は外れ）0R・着順まで的中 1R／的中 2R のうち的中赤字 2R／損益分岐の倍率 平均 27.5倍／同じ点数を無作為に選んだ場合の期待PFS 50.6%（同じ8Rの実績 4.4%）／券種別 EXACTA 96点 PFS 7.1%（返還 600円・1R、返還後の有効投資 9,000円で PFS 7.6%）／TRIFECTA 120点 PFS 3.1%（返還 1,400円・1R、返還後の有効投資 10,600円で PFS 3.5%）／TRIO 24点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 3R PFS 0.0% 的中赤字 0/0／SOLID 4R PFS 10.5% 的中赤字 2/2／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 7R：実績 5.0% − ミラー 15.9% = Δ -10.9pt（95%区間 -27.5〜0.0、最高1R除き -12.7pt）／市場ミラー対象外 1/8R（2026-12-23:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）8R：PARTIAL 6R・UNKNOWN 2R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 8R、NO_PRE_RACE_ODDS_TRIFECTA 8R、NO_PRE_RACE_ODDS_TRIO 2R）
- PAPER 実着順の組の行き先（B1・証拠のみ、8R×3券種）：購入 6／予算で削除 0／予想で除外 9／未生成・券種なし 9／役割馬の行き先 {'PURCHASED': 24}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、8R×3券種）：購入 3／予算で削除 3／予想で除外 10／未生成・券種なし 8／役割馬の行き先 {'PURCHASED': 48, 'BUDGET_COMPRESSED': 33}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 4R／W外 4R、2着が P2 役割 0R）：STATIC 0/4（平均3.75位）／STYLE_COND 1/4（平均3.0位） 救済1・喪失0／MARKET_COND 2/4（平均2.0位） 救済2・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 4R／W外 4R、2着が P2 役割 3R）：STATIC 3/4（平均4.5位）／STYLE_COND 4/4（平均4.25位） 救済1・喪失0／MARKET_COND 4/4（平均2.5位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 4 | 10,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 2 | 4,950 | SINGLE_OR_FEW (過大評価しない) |
| P1:ROLE_P2_MISS | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 8 | 20,950 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
