# 地方版 2026-12-18 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 8／PAPER PFS 96.7%／正式推薦 PFS 5.7%
- 第一失敗：{'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 5}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 4 | 51.7 | 11.2 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 1} |
| SON | 4 | 173.3 | 0.0 | {'PREDICTION_ROLE_W': 4} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 12／正式試行 12・発走前送信 12（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 12／Signed FINAL 12／KRS5000 12／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 96.7%／正式推薦 5.7%／実購入なし
5. Learning：RESULT署名検証 8／学習状態保存 8／前Raceの学習状態を結合した正式Race 12（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 8 | 37.5% | 50.0% | 37.5% | 50.0% | 25.0% | 25.0% | 62.5% | 1.88 |
| 正式推薦 | 8 | 25.0% | 37.5% | 37.5% | 87.5% | 100.0% | 37.5% | 25.0% | 1.5 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中37.5%（無作為13.5%、差+24.0）／P2 平均1.0頭 的中50.0%（無作為13.5%、差+36.5）／P3 平均1.0頭 的中25.0%（無作為13.5%、差+11.5）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中37.5%（無作為40.6%、差-3.1）／P2 平均5.88頭 的中87.5%（無作為78.7%、差+8.8）／P3 平均7.75頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 18.62/40（選択性補正込み）・能力順位 13.46/20（8R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 9.28/40（選択性補正込み）・能力順位 12.19/20（8R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（16.4%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）3R・着順まで的中 2R／的中 6R のうち的中赤字 4R／損益分岐の倍率 平均 9.1倍／同じ点数を無作為に選んだ場合の期待PFS 19.2%（同じ8Rの実績 96.7%）／券種別 EXACTA 6点 PFS 66.7%／TRIFECTA 16点 PFS 89.4%／TRIO 40点 PFS 117.8%／WIDE 11点 PFS 47.3%／荒れ度（発走前・1番人気オッズ）OPEN 1R PFS 481.4% 的中赤字 0/1／UNKNOWN 7R PFS 55.9% 的中赤字 4/5／市場ミラーとの差 1R：実績 481.4% − ミラー 0.0% = Δ 481.4pt（95%区間 481.4〜481.4、最高1R除き Nonept）／市場ミラー対象外 7/8R（2026-12-18:KSM_01 NO_PREPOST_POPULARITY、2026-12-18:KSM_02 NO_PREPOST_POPULARITY、2026-12-18:KSM_03 NO_PREPOST_POPULARITY、2026-12-18:KSM_04 NO_PREPOST_POPULARITY、2026-12-18:SON_01 NO_PREPOST_POPULARITY、2026-12-18:SON_02 NO_PREPOST_POPULARITY、2026-12-18:SON_03 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）8R：PARTIAL 8R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 2R、NO_PRE_RACE_ODDS_TRIFECTA 2R、NO_PRE_RACE_ODDS_TRIO 8R、NO_PRE_RACE_ODDS_WIDE 6R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（8R）／組だけ的中（三連単は外れ）3R・着順まで的中 2R／的中 3R のうち的中赤字 3R／損益分岐の倍率 平均 58.5倍／同じ点数を無作為に選んだ場合の期待PFS 30.4%（同じ8Rの実績 5.7%）／券種別 EXACTA 117点 PFS 10.7%／TRIFECTA 351点 PFS 4.1%／荒れ度（発走前・1番人気オッズ）OPEN 1R PFS 0.0% 的中赤字 0/0／UNKNOWN 7R PFS 6.6% 的中赤字 3/3／市場ミラーとの差 1R：実績 0.0% − ミラー 0.0% = Δ 0.0pt（95%区間 0.0〜0.0、最高1R除き Nonept）／市場ミラー対象外 7/8R（2026-12-18:KSM_01 NO_PREPOST_POPULARITY、2026-12-18:KSM_02 NO_PREPOST_POPULARITY、2026-12-18:KSM_03 NO_PREPOST_POPULARITY、2026-12-18:KSM_04 NO_PREPOST_POPULARITY、2026-12-18:SON_01 NO_PREPOST_POPULARITY、2026-12-18:SON_02 NO_PREPOST_POPULARITY、2026-12-18:SON_03 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）8R：PARTIAL 8R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 8R、NO_PRE_RACE_ODDS_TRIFECTA 8R）
- PAPER 実着順の組の行き先（B1・証拠のみ、8R×3券種）：購入 8／予算で削除 0／予想で除外 4／未生成・券種なし 12／役割馬の行き先 {'PURCHASED': 24}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、8R×3券種）：購入 5／予算で削除 1／予想で除外 10／未生成・券種なし 8／役割馬の行き先 {'PURCHASED': 55, 'BUDGET_COMPRESSED': 7}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 3R／W外 5R、2着が P2 役割 2R）：STATIC 2/3（平均2.0位）／STYLE_COND 1/3（平均2.0位） 救済0・喪失1／MARKET_COND 未検証
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 3R／W外 5R、2着が P2 役割 3R）：STATIC 3/3（平均2.0位）／STYLE_COND 3/3（平均2.33位） 救済0・喪失0／MARKET_COND 未検証

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 5 | 28,800 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 3 | 15,320 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 8 | 44,120 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 4,800 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
