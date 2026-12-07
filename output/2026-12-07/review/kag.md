### 三チーム統治（Blue／Red／Purple）2026-12-07・48R

Red は固定の機械検査（独立性 LEVEL-1）。ChatGPT の日次総括は外部の Red（LEVEL-3）として扱う。Purple は本番を変えない。

- Red の指摘：本日 51 件

| Red の指摘（層） | 本日 | 直近7日 | Blue の応答 | 既存の仕組み | Purple 裁定 |
|---|---|---|---|---|---|
| 的中したのに赤字（RED-4 Decision/Capital） | 21 | 110 | EXISTING | KSP 予算系列（B1〜B6）・robustness の的中赤字 | 既存の仕組みで吸収 |
| 全MECにあった的中券を60点で落とした（RED-4 Decision/Capital） | 14 | 68 | EXISTING | auto_candidates CAP_LOST_HIT → PAIRFULL・CORE・KRSCAP | 既存の仕組みで吸収 |
| 勝ち馬は W 内なのに2着が P2 外（RED-3 Role/Semantic） | 14 | 33 | EXISTING | MKTP2・P2PLUS・role_shadow（勝ち馬別2着） | 既存の仕組みで吸収 |
| 人気3位内の勝ち馬を正式6位以下（RED-2 Prediction） | 1 | 21 | EXISTING | C24-W-PLUS-TOP2POP-SAME-BUDGET（配信中）・WPLUS・MKTP2 | 既存の仕組みで吸収 |
| KRS で勝ち馬1位なのに W 外（RED-3 Role/Semantic） | 0 | 3 | PARTIAL | 券面は KRSCAP（C29/C30/G007/G015）、役割（W）への KRS 接続は C31（市場の頭を置き換え：107R で劣後）と C35/C36（G008 の市場3頭に、KRS が自信を持つ1位を追加：12/03 から）で比較中 | 既存の仕組みで吸収 |
| 直前修正版が署名されず Rev1 のまま（RED-1 Evidence） | 1 | 1 | EXISTING | check10 の1回再試行・rev_audit は Rev1 有効として除外（11/27 修正） | 再発防止の記録 |
| 主要指数3つ以上で1位の勝ち馬を正式4位以下（RED-2 Prediction） | 0 | 1 | PARTIAL | KIEP（指数→正式順位の実計算）・EXT 週次再学習。EXT 30% 接続そのものの比較は未実施 | 既存の仕組みで吸収 |

- 発走前 Red（主要指数3つ以上で1位なのに正式4位以下の馬・7日分）：26頭、勝率 0.115・3着内 0.462（同じ正式順位帯の馬は勝率 0.077・3着内 0.338）→ **勝率・3着内とも同順位帯より上（指摘が当たっている）**
- RED-5（自己点検）：比較中の自動候補 6／6、引退 15、同じ型の重複 {'IDXABL': 3}、注意：MANY_SAME_FAMILY・SLOTS_FULL
