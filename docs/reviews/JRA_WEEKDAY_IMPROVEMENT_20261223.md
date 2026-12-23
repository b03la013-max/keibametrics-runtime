# 中央版 平日の改善 2026-12-23（水）

対象の開催：D1 = 2026-12-19（土）、D2 = 2026-12-20（日）（12/21 の回から新しい開催なし）。次の開催：2026-12-26（土、JRA-VAN 経路の正式採用の初日）。マージ期限：12-25（金）21:00。
読んだもの：`docs/reviews/JRA_HANDOFF_*.md`（IN_PROGRESS 4件・OPEN 2件）、`docs/reviews/JRA_WEEKDAY_IMPROVEMENT_20261221.md`、
`runtime/jra_governance/2026-12-{22,23}.json`（対象レース 0）、private `jra/review/chatgpt/20261220_36R_reflection_chatgpt.txt`、
private `docs/JRAVAN_P0_PROGRESS.md`（自律開発 12/23 13:21 回まで）・PR #15・#24、事前登録 `KM_JRA_FORWARD_OOS_PREREG_20261226_DRIVE41〜44`。
週次の KCP（12/22、#850）・KIEP（12/23、#855）の結果は読むだけ。

## 0. 引き継ぎ

| ファイル | 状態 | 内容 |
|---|---|---|
| JRA_HANDOFF_20261219_TSL_CHECKOUT_WWIDTH.md | **DONE**（今回） | 残っていた項目3の評価の側：役割候補は private #15（12/22 自律開発）で済み、複系主戦を今回 private **PR #25** で接続 |
| JRA_HANDOFF_20261220_WWIDTH_MONITOR.md | IN_PROGRESS（更新） | 項目4 は上と同じで済み。残りは W 幅の 30R 判定（12/26 の監視） |
| JRA_HANDOFF_NEP_20261208.md | IN_PROGRESS（据え置き） | 橋渡しの NEP 接続は 12/22 に済み（自律開発）。前向きの母数は 12/26 から |
| JRA_HANDOFF_NON_OFFICIAL_SOURCE_20261212.md | IN_PROGRESS（据え置き） | JRA-VAN SOURCE の引き継ぎと重なる |
| JRA_HANDOFF_JRAVAN_SOURCE_20261212.md | OPEN | 自律開発のセッションが進行中（12/23 21:21 にロック取得）。触らない |
| JRA_HANDOFF_BVI_LAB3_DAMLINE_20261211.md | OPEN | 次回以降 |

### 複系主戦の前向き判定（private PR #25、記録のみ）

- 12/21 の #10 で、登録済みの `runtime/analysis/jra_multi_primary_shadow.py` の freeze（MP-A/B/C・FLOOR10）を作業場所で凍結するようにしたが、
  settle・summary は呼んでいなかった。登録済みの settle は JRA 公式の結果ページ（403）から全券種の払戻を取り、summary は root の git 履歴で
  前向きを判定するので、そのままでは 12/26 以降も 0R のままだった。
- 橋渡しの evaluate（`tools/jravan_forward_oos_bridge.py` の `mp_evaluate`）：一時ディレクトリに作業場所の凍結・FINAL と、PE の Learning の
  本番形式の結果を置き、登録済みの settle を「払戻の取得」だけ差し替えて呼ぶ（JRA-VAN 0B12 の HR から 単勝・複勝・馬連・ワイド・馬単・3連複・3連単）。
  登録済みの照合（馬単・3連複・3連単が本番形式の結果と一致）に加え、単勝・複勝・馬連・ワイドを着順と照合し、合わなければそのレースは精算しない。
  git の追加時刻は登録済みと同じ規則（最初に追加されたコミットの時刻）を作業場所のブランチで読む。
- 登録済みのコード・判定・券面、本番・精算・式・重みは変えていない。新しい事前登録なし。
- 確認：試験 6 件追加。12/20 の実 36R で全券種の払戻を作り、本番形式の結果と一致（中山7R の 3 着同着を含む）。12/20 の実 FINAL を 12/26 に
  読み替えた試験で、発走 1 時間前の保存は前向きの行、発走後の保存は除外（GIT_ADDED_AT_NOT_BEFORE_POST）。成績の数字は見ていない。
- 12/19・20 は #10 のマージより前なので、複系主戦・役割候補の凍結は 0 件（発走後には凍結しない規則どおり）。件数は 12/26 から増える。

## 1. 集計

12/21 の回から新しい開催がないため、12/19・20（72R）の集計は `JRA_WEEKDAY_IMPROVEMENT_20261221.md` §1 のまま（本番の正式 FINAL 0、署名 Shadow のみ）。
KAG（12/22・12/23）：対象レース 0、Red 指摘 0、P0 0。

3回以上（3日以上）繰り返している弱点（台帳の累計）：

| 帯 | 弱点 | 累計（日数） | 既存の候補 |
|---|---|---|---|
| 中京・ダ・短距離 | WIN_RANK7P | 6（4日） | DRIVE26・28 |
| 阪神・芝・短距離 | SECOND_RANK7P | 4（3日） | DRIVE38 |
| 中京・芝・マイル | SECOND_RANK7P | 5（4日） | DRIVE38 |

12/20 の ChatGPT 反省（private）の P1・P2（W 外の勝ち馬、圧縮での取りこぼし、加えた軸の馬単と引き換えの三連複の喪失）は、
DRIVE41（加えた馬の頭を1点残す）・DRIVE42（三連複を守る）・W 幅の 30R 判定と同じ。

## 2. 直した P0

- 複系主戦の前向き判定が JRA-VAN 期に 0R のまま（private PR #25、上の §0）。
- 他の P0 は 12/21 の回と別のセッションで修正済み（TSL 欠け #5、締切超過・騎手の後任 #7、凍結の経路 #10、役割候補の判定 #15、束の読み取りの遅れは #23 で実測）。

## 3. 新しい候補

なし。

### 見送った理由

- 3回以上繰り返している弱点は、どれも既存の候補（DRIVE26・28・38・41・42）と重なる。12/22 に DRIVE44（近走の格・古さ、#853）も登録済み。
- 既存の候補は JRA-VAN 期の前向きがまだ 0R で、12/26 から初めて件数が入る。今回は判定の経路を閉じることに充てた。
- 既存案の係数・条件は変えていない。終わった・棄却の候補：今回なし（KIEP 12/23 の不採用・終了は KIEP 側の記録）。

## 4. 次の開催までに残っていること

- 12/26 当日：橋渡しの凍結（8:35 JST）の PRE_POST 件数と、17:40・21:40 JST の evaluate で `runtime/jra_multi_primary_eval/summary.json` が作られること（開催日の反省の担当）。
- W 幅（ADOPT-20261207-WWIDTH-01）の 30R 判定は 12/26 の監視で（private `monitor_private.py`）。
- 次回の平日の回：12/26・27（有馬記念）の全レースの個別反省から集計。NEP の D・E(D)、BVI_LAB3 は引き続き後回し。
