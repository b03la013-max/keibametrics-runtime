# 中央版 平日の改善 2026-12-21（月）

対象の開催：D1 = 2026-12-19（土）、D2 = 2026-12-20（日）。次の開催：2026-12-26（土、JRA-VAN 経路の正式採用の初日）。マージ期限：12-25（金）21:00。
読んだもの：`docs/reviews/JRA_HANDOFF_*.md`（状態の無い 12/19・12/20 の2件を OPEN 扱い、IN_PROGRESS 2件、OPEN 2件）、
`runtime/jra_race_reviews/2026-12-{19,20}/`（72R）・`ledger.json`、`runtime/jra_governance/2026-12-21.json`（対象レース 0・P0 0）、
`docs/reviews/JRA_WEEKDAY_IMPROVEMENT_20261216.md`、private `jra/review/`・`docs/JRAVAN_P0_PROGRESS.md`・PR #5・#7、
事前登録 `KM_JRA_FORWARD_OOS_PREREG_20261219_DRIVE26〜40`・`20261226_DRIVE41・42`。

## 0. 引き継ぎ

| ファイル | 状態 | 内容 |
|---|---|---|
| JRA_HANDOFF_20261219_TSL_CHECKOUT_WWIDTH.md | **IN_PROGRESS**（今回） | 1（署名ジョブの TSL 欠け）は private #5・#7 で済み。2（H-WWIDTH-HEAD）は DRIVE41（#789）で済み。3（前向きの凍結）は凍結の側を private PR #10 で実装。残りは評価の側 |
| JRA_HANDOFF_20261220_WWIDTH_MONITOR.md | **IN_PROGRESS**（今回） | 1 は private `monitor_private.py` で済み。2 は 30R で判定（DRIVE42 #797 登録済み）。3 は private #7 で main に。4 は上の 3 と同じ |
| JRA_HANDOFF_NEP_20261208.md | IN_PROGRESS（据え置き） | 前向きの母数が増えていない（JRA-VAN 期は公開側の FINAL 0） |
| JRA_HANDOFF_NON_OFFICIAL_SOURCE_20261212.md | IN_PROGRESS（据え置き） | JRA-VAN SOURCE の引き継ぎと重なる |
| JRA_HANDOFF_JRAVAN_SOURCE_20261212.md | OPEN | 別のセッションが進行中。触らない |
| JRA_HANDOFF_BVI_LAB3_DAMLINE_20261211.md | OPEN | 次回以降 |

1回に1件の規則で「前向きの凍結」を選んだ理由：12/6 以降、公開側の役割候補（DRIVE26〜42 ほか約 40 アーム）・複系主戦・W 幅の監視は
JRA-VAN 経路の FINAL を読めず 0R のまま。非公開側の橋渡し（Missing-A/B/C）も、10分ごとの定期起動が 12/19・20 とも1回しか動かず、
発走前の凍結は 3R・7R だけだった。これが直らない限り、新しい候補を登録しても件数が増えない（DRIVE41 の事前登録にも明記）。

### 前向きの凍結の実装（private PR #10、記録のみ）

- `forward_oos_bridge.yml`：`*/10` の起動をやめ、8:35 JST の1本が 16:55 まで3分ごとに凍結を繰り返す（開始から 340 分で終わり、
  9:35〜15:35 の1時間ごとの予備が残りを引き継ぐ。同時には1本）。PE の FINAL は毎回取り直し、橋渡しと RT のコードは開始時の版に固定。
- `jravan_forward_oos_bridge.py`：freeze で、登録済みの `runtime/analysis/jra_role_candidate_replay.py`（`freeze_forward`）と
  `runtime/analysis/jra_multi_primary_shadow.py`（`freeze`）を、コードを変えずに root（ROOT・OUT）を非公開の作業場所に替えて別プロセスで呼ぶ。
  新しい記録に PRE_POST／RETRO／UNKNOWN の時刻列（絶対時刻）を付ける。1つが失敗しても他は続ける。
- 署名ループ本体は 12/26 の正式採用の直前なので変えない（引き継ぎの「署名ループが1レース終えるごとに凍結」と同じ効果を、別の起動で得る）。
- 確認：試験 3 件追加（private 全体 204 passed）。12/20 の署名 FINAL 29 本を、試験用の作業場所で時刻を発走前に置いて凍結 → 25R で凍結、
  DRIVE41・42 は各 5R で両群発火（結果は見ていない。作業場所は捨てた）。CI で 2026-12-22（FINAL なし）を使ってループの動作を確認。
- 費用：土日 1 日あたり GitHub ホストの Ubuntu 約 8 時間。1R の凍結は約 20〜30 秒（主に DRIVE32 の不干渉検査の deepcopy）。

## 1. 集計（12/19・12/20、72R）

12/19・20 は本番の正式 FINAL 0（JRA 公式 403 で本番経路停止、JRA-VAN 経路は署名 Shadow・記録のみ。正式採用は 12/26 から）。
署名 Shadow：12/19 は 32 本・購入 26R・PFS 62.67%（最大払戻除外 25.5%）、12/20 は 29 本・26R・PFS 189.52%（同 55.55%）。

### P0

| 種類 | 12/19 | 12/20 | 状況 |
|---|---|---|---|
| 本番の正式 FINAL なし（JRA 公式 403） | 36 | 36 | 外部要因。12/26 から JRA-VAN 経路が正式（別のセッション） |
| P0_SIGNED_TSL_STALE_CHECKOUT（署名ジョブが古いパック） | 25 | 0 | private #5（12/19 夜）で修正、12/20 は構造上の欠け 2R だけ |
| 技術的失敗：締切超過（入力の保存 350 秒停止、阪神11R） | 0 | 1 | private #7（12/21 main）で時間上限と保存順を修正 |
| 技術的失敗：騎手の後任発表後に束を作り直さない | 1 | 1 | private #7（㉚）で修正 |
| 採用後監視が JRA-VAN 経路の FINAL を読めない | — | — | private `monitor_private.py` で済み |
| 前向きの凍結が発走前に入らない | 29 | 29 | **今回 private PR #10** |

### 繰り返している弱点（競馬場×芝ダ×距離帯、12/19・20 の件数／台帳の累計件数・開催日数）

| 帯 | 弱点 | 今回 | 累計（日数） | 扱い |
|---|---|---|---|---|
| 中京・ダ・短距離 | WIN_RANK7P（勝ち馬が Static 7位以下） | 4 | 6（4日） | 既存 DRIVE26・28 と重なる。同予算の券面の替え方では届かない順位の問題 |
| 阪神・芝・短距離 | SECOND_RANK7P | 3 | 4（3日） | 既存 DRIVE38（Head-local の2着）と重なる |
| 中京・芝・マイル | SECOND_RANK7P | 2 | 5（4日） | 同上 |
| 阪神・芝・短距離／中山・芝・マイル／中京・ダ・マイル | SECOND_OUT_P2 | 各4 | 各4（2日） | 既存 DRIVE36・38・40 と重なる。日数が3に届かない |
| 中山・ダ・マイル | THIRD_OUT_P3 | 4 | 4（2日） | 既存 DRIVE36・40 と重なる |
| 中京・ダ・短距離 | W_WIDTH_DROPPED_WINNING_TRIO | 2 | 2（1日） | 既存 DRIVE42（#797） |

全体の型：SECOND_OUT_P2 31・THIRD_OUT_P3 25・WIN_RANK7P 16・SECOND_RANK7P 16・WIN_RANK4_6 16・W_ROLE_MISS 7・AKI_NO_BET 7。

KAG（`runtime/jra_governance/2026-12-21.json`）：対象レース 0、Red 指摘 0、P0 0。

## 2. 直した P0

- 前向きの凍結（private PR #10、上の §0）。本番の式・重み・券面規則は変えていない。
- ほかの P0（TSL 欠け・締切超過・騎手の後任）は別のセッションが private #5・#7 で修正済み。このタスクでは重ねて直さない。

## 3. 新しい候補

なし。

### 見送った理由

- 3回以上（3日以上）繰り返している弱点は、いずれも既存の候補（DRIVE26・28・36・38・40・42）と重なる。同じものを別名で作らない。
- そもそも JRA-VAN 期は既存の候補が前向きに 0R で、凍結の経路が直るまでは新しく登録しても件数が増えない。今回はその経路を直すことに充てた。
- 既存案の係数・条件は変えていない。終わった・棄却の候補：今回なし。

## 4. 次の開催までに残っていること

- private PR #10 のマージ（今回。期限 12-25 21:00）。
- 12/26 当日：8:35 JST のループの起動と、発走前の凍結件数（`forward-oos-bridge` ブランチの `bridge_timing.json` の PRE_POST）の確認（開催日の反省の担当）。
- 次回（12/23 水）：作業場所での役割候補・複系主戦の evaluate（DRIVE41/42 の `saved_at` は作業場所のブランチの commit 時刻）。NEP の D・E(D)、BVI_LAB3 は引き続き後回し。
- W 幅（ADOPT-20261207-WWIDTH-01）の 30R 判定は 12/26 の監視で（private `monitor_private.py`）。
