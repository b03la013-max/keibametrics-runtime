# KeibaMetrics BAN autopilot (ばんえい・帯広) — v4.0-BAN

Spec: Project doc `ケイバメトリクスばんえい版_実装仕様_v4.0-BAN案_20261119.md` (Owner-approved 2026-11-19:
BSI 0.40/0.35/0.25 provisional, TPI adjustments = midpoints, 水分ボンバー 30%, 三連複+三連単, cap 30点, every race,
delivery to a dedicated ばんえい issue). Improve by racing: numbers change only after R30/R100 forward comparison + Owner OK.

| module | status |
|---|---|
| engine.py | Static core: indices (SBO first, own fallback), ISV/LIS, BTA/MPA/BRS, WDA/FLA (no double count), JBR/ADF/BWL/CPU/CCI, DCR, TPI, 3 rankings, roles, marks, F3S/S3H, AKI, ASI |
| tickets.py | universe -> terminals -> 三連複/三連単 shapes (BAN-CAP) -> hole links (BAN-HAC) -> closure -> compression to 30 -> gates/formality |
| render.py | tree text per 買い目表記規格 (LOCAL ticket_tree) |
| source.py | 楽天 帯広(baba 03) card parser (3-digit load, 4-digit body weight, past starts), own speed index (speed_model.json, NAR-fit), NAR ledger history (~/Downloads/KM_BAN_NAR), feed loader |
| kintaro.py | キンタロー qwYYYYMMDDRR.pdf download + layout parser: 区間秒 (障害まで/第2障害/障害後), 先行力・障害力・末脚・軽馬場・重馬場 grades |
| run.py | race-day tick: discover -> predict at post-35..6 -> deliver to issue #429 before post-5 -> settle after post+12 (PFS, First Failure Layer) -> README |
| workflow | runs inside km-local-race-day-autopilot.yml on the Owner's Mac (same worker, shared 楽天 throttle), output -> local-autopilot-data:output_ban |
| TODO | 水分ボンバー 帯広 page + 競馬ブック(場58) bands (browser-side collectors -> KM_BAN_FEED_DIR); circled positions meaning in キンタロー; MPA/BRS from segments |

## Owner 決定 2026-12-07

- **中止レース（決定3）**: 送信・再計算・再試行の前に、楽天の帯広の場別レース一覧（`race_card/list/RACEID/<開催コード>00`）の「レース中止」行と、日付つきの告知「…帯広競馬（ばんえい競馬） 第N競走以降…取り止め」を読む。予想・直前見直しで取る出馬表も同じ告知を読む。発走前に中止が決まったレースは `state: ABANDONED`（`abandoned` に証拠）になり、予想・配信・直前見直し Rev2・オッズ取得・精算の再試行をしない。1 tick に一覧1ページまで（次の発走前レースが90分以内なら15分ごと、他は60分ごと）。読めなくても止めない。keiba.go.jp は robots で不可。
- **昇格条件（決定8）**: 「2場以上」は帯広1場では満たせないので「2開催期間以上 かつ 水分帯2つ以上」と読み替え、`registry.PROMOTE` の条件に `registry.PROMOTE_SPREAD` を加える（PROMOTE の数値は不変）。
  - 開催期間＝楽天の開催コード（queue.json の `meeting`、例 `2026112103041701`）の場コード `03` の後の4桁（`0417`＝開催回）。同じ開催回の日を1つの開催期間と数える（11/21〜23・11/28〜30＝0417、12/04〜06＝0418）。暦の月ではない。
  - 水分帯＝`engine.moisture_band`（DRY ≤1.5%・MID <2.6%・WET ≥2.6%）。UNKNOWN は数えない。
  - 数えるのは昇格の比較に入ったレースだけ。improvement_status.md に「開催期間・水分帯」の列と、100R 等は満たしたが広がりが足りない候補の「広がり不足」を出す。
- **区分の表示（決定9）**: 内部の判定値（`tickets.formality`）は従来どおり `FORMAL`／`REFERENCE-RENDERED`。配信の見出し・券面本文・日次表・画像カードの札は次のラベルで出す。
  - `ISSUE-DECLARED-FORMAL`: v4.0-BAN の5つの自動 Gate（G-ROLE・G-CONNECT・G-FREEZE・G-CAPITAL・G-HOLE）を通った自己宣言。v3.7-BAN Rev.2 の84 Gate の実行認証（Signed FINAL）ではない。
  - `REFERENCE-RENDERED`: 自動 Gate のどれかが不成立、または障害の根拠（キンタロー）が無いときの参考表示。こちらも84 Gate の認証ではない。
- **役割の組の外の券の理由（決定10）**: `tickets.removed_ext`（`removed` の拡張、記録のみ・券面不変）。役割の組（role_w×role_p2×role_p3）の外の券は `outside`（OUTSIDE_ROLE_ANA_MARK＝穴印の線、OUTSIDE_ROLE_TRIO_FILL＝三連複の補充、OUTSIDE_ROLE_EXACT_CLOSURE＝三連単→三連複の閉包、OUTSIDE_ROLE_HONMEI_HEAD、OUTSIDE_ROLE_FORMATION＝列の組み立て、OUTSIDE_ROLE_SINGLE_ALLOC）、役割上は成立するが買わなかった組は `not_selected`（NOT_SELECTED_COMPRESSION、NOT_SELECTED_CAP30、NOT_SELECTED_NO_EXACT_SHAPE、NOT_SELECTED_HEAD_LIMIT、NOT_SELECTED_COLUMN_LIMIT、NOT_SELECTED_AXIS、NOT_SELECTED_POINT_BUDGET、NOT_SELECTED_SINGLE_BUDGET）。形は `removed` と同じ (券種, 組, 理由)。`review.role_receipt_audit` が読み、反省会の構造監査に理由の内訳を出す。
