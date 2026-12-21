# ばんえい版 正式 Authority 台帳（Owner 決定と現行の正式仕様の所在）

司令部3 2026-12-16 P0-4 への対応。Owner 決定の原文（または原文の所在）・実装箇所・出力の証跡を並べ、相互に照合できるようにする。
原文はすべて上濵さん（Owner）が claude.ai の会話で書いたもの。会話そのものは ChatGPT からは見えないため、ここに原文を写す。
原文を写せないものは「所在」だけを書き、写したと偽らない。

## 1. Owner 決定

| ID | 日時 | 原文（Owner の言葉） | 所在 | 実装・効いている場所 |
|---|---|---|---|---|
| OD-BAN-20261119 | 2026-11-19 | 実装仕様 v4.0-BAN案の承認（BSI 0.40/0.35/0.25 暫定、水分ボンバー30%、三連複＋三連単、30点上限、毎レース購入、ばんえい専用 issue へ配信） | Project 文書「ケイバメトリクスばんえい版_実装仕様_v4.0-BAN案_20261119.md」、README.md 冒頭 | engine.py・tickets.py・run.py |
| OD-BAN-20261124-A | 2026-11-24 | 「判断 A」＝v4.0-BAN を正本とし、旧正本 v3.7-BAN Rev.2 の 84 Gate・実 KRS への接続と、それを満たさない予想の REFERENCE 降格は採らない | ばんえいの会話（11/24）。転記は Owner 了承済み（2026-12-18「３良い」）だが、会話の本文を読める経路が無く、原文の一字一句は未転記（要転記）。記録：IMPROVEMENT_LOG.md 31行目 | tickets.formality・run.py（下の §2） |
| OD-BAN-20261128-NOAPPROVAL | 2026-11-28 23:33 | 「反省p0p1p2pfsを考えて改善もするのは永続的に自動化してるよな？できてるよな？ あと改善は承認無しで進めて欲しい」 | ばんえいの会話（原文） | 改善・不採用・マージは Claude が行う。本番の数値は手で変えず registry の自動昇格だけ（registry.PRODUCTION_SUPPORT・needs_support） |
| OD-BAN-20261128-REJECT | 2026-11-28 | 「不採用とします」（EXACT_BY_W・AXIS2_EXACT_BY_W） | ばんえいの会話 | registry.OWNER_DECISIONS |
| OD-BAN-20261129-PERRACE | 2026-11-29 | 「各レース1つずつやって個別競馬場の個別レースの精度を上げるためにやってるので、全レース1つずつやらせなさい また永続的に実施させなさい」 | ばんえいの会話（原文） | review.py（R*.card.md・condition_ledger）、毎晩の反省会の定期タスク |
| OD-BAN-20261205-P0 | 2026-12-05 | 「直してください」（12/04 11R の◎選びの不連続の P0 修正） | ばんえいの会話（原文） | engine.NO_HONMEI_MAJORITY_IGNORE=True（PR #606） |
| OD-BAN-20261207 | 2026-12-07 | 決定3（中止レース）・8（「2場以上」→2開催期間以上かつ水分帯2つ以上）・9（区分の表示）・10（役割の組の外の券の理由） | README.md「Owner 決定 2026-12-07」 | run.py・registry.PROMOTE_SPREAD・render.py・tickets.removed_ext |
| OD-BAN-20261208-OBJECTIVE-CLASS | 2026-12-15 22時台 | 「１承認 ２a 3許可する」のうち「２a」＝目的別の昇格制度（１と３は別件） | Claude Code セッション session_01TWVAzHq24wB6YR67q9kyaq（commit ba77a71 の本文）。原文は非公開 drive_reading/RUNBOOK.md の 2026-12-15 22〜23時台の記録から転記（2026-12-18、転記は Owner 了承） | registry.OBJECTIVE_CLASS・objective_of・objective_eval |
| OD-BAN-20261209-STRICT-FORWARD | 2026-12-18 | 「２揃ったものだけ」（影の候補の昇格判定を、発走前の証跡がそろったレースだけで数える） | Claude Code セッション session_01TWVAzHj6P2wXKXi58HJEbo（原文） | registry.STRICT_PROMOTE・strict_only・compare（昇格・引退）。PREV へ戻す判定は従来の数え方のまま |

採らないもの（Owner 方針）：Kelly・賭け金の調整、レースの見送り（毎レース購入）、確率・期待値の表示。

## 2. FORMAL の条件（v4.0-BAN、OD-BAN-20261124-A）

これまで「自動検査6群」と書いてきたが、正確には **5つの自動 Gate ＋ 障害の根拠（キンタロー）の有無** の6条件。

| 条件 | 判定 | コード | 出力の証跡 |
|---|---|---|---|
| G-ROLE | W の各馬が三連単の頭・三連複のどちらかで買われているか、30点上限で買わない理由がある（UNRESOLVED が無い） | tickets.py `gates['G-ROLE']` | R*.json `tickets.gates`・`tickets.terminal` |
| G-CONNECT | 三連単の3頭の組がすべて三連複にある | tickets.py `gates['G-CONNECT']` | R*.json `tickets.gates` |
| G-FREEZE | 役割の全組合せ（universe）が空でない | tickets.py `gates['G-FREEZE']` | R*.json `tickets.gates`・`strict_structure` |
| G-CAPITAL | 三連複＋三連単（＋馬単）が30点以内 | tickets.py `gates['G-CAPITAL']`・`exacta_gates` | R*.json `tickets.points` |
| G-HOLE | 穴候補（S3H）が券面につながっている（つながらなければ GUARDED、FORMAL は維持） | tickets.py `gates['G-HOLE']` | R*.json `tickets.hole_link` |
| キンタロー | 当該レースのキンタロー（障害の区間秒）がある。無ければ REFERENCE-RENDERED（仕様 5-3） | run.py `if not feeds['kintaro'].get(...)` | R*.json `feeds_present`・`feeds_present_race` |

`tickets.formality`：上の5 Gate がすべて PASS／GUARDED／NOT-APPLICABLE なら FORMAL、どれかが FAIL なら REFERENCE-RENDERED。
配信の札は `ISSUE-DECLARED-FORMAL`（自己宣言。84 Gate の実行認証＝Signed FINAL ではない、OD-BAN-20261207 決定9）。

## 3. 本番が変わる経路（OD-BAN-20261128-NOAPPROVAL のもと）

1. registry の自動昇格・自動で戻す・引退（PROMOTE・PROMOTE_SPREAD・OBJECTIVE_CLASS・ROLLBACK_MONEY・SELECTION、いずれも登録時刻つきで固定）
2. 例外：結果を使わない構造の欠陥の P0 を Owner の指示で直接直す（OD-BAN-20261205-P0）

昇格の制度そのもの（判定の式）の変更は、比較中の候補に結果を見た後で当てないよう、登録時刻より後のレースだけで数える。
