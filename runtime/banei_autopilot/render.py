"""Delivery text: marks + tree tickets per 買い目表記規格 (reuses the LOCAL tree renderer)."""
import os
import sys

sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'local_autopilot'))
import ticket_tree  # noqa: E402

MARK_ORDER = ['◎', '○', '▲', '△', '穴']

# Owner 2026-12-07 決定9（11/23 ChatGPT 反省 P0-1）: 配信（Issue）・券面・本文の「区分」の表示ラベル。
# 内部の判定値（tickets.formality の 'FORMAL'／'REFERENCE-RENDERED'）と券の中身は変えず、表示だけを分ける。
# 'FORMAL' は v4.0-BAN の5つの自動 Gate（G-ROLE・G-CONNECT・G-FREEZE・G-CAPITAL・G-HOLE）を通った自己宣言であり、
# v3.7-BAN Rev.2 の84 Gate の実行認証（Signed FINAL）ではないので、そう読める表示にしない。
FORMALITY_LABEL = {'FORMAL': 'ISSUE-DECLARED-FORMAL', 'REFERENCE-RENDERED': 'REFERENCE-RENDERED'}
FORMALITY_NOTE = {
    'ISSUE-DECLARED-FORMAL': 'v4.0-BAN の5つの自動 Gate（G-ROLE・G-CONNECT・G-FREEZE・G-CAPITAL・G-HOLE）を通過した自己宣言。'
                             'v3.7-BAN Rev.2 の84 Gate の実行認証ではありません',
    'REFERENCE-RENDERED': 'v4.0-BAN の自動 Gate のどれかが不成立、または障害の根拠（キンタロー）が無いため参考表示。'
                          'v3.7-BAN Rev.2 の84 Gate の実行認証ではありません',
}
CARD_LABEL = {'FORMAL': 'ISSUE-DECLARED-FORMAL', 'PAPER': 'REFERENCE-RENDERED'}   # 画像カード（地方版 mail_card）の札


def formality_label(formality):
    """内部の区分 → 表示ラベル（未知の値は REFERENCE-RENDERED 扱い。84 Gate 認証を名乗る表示は作らない）。"""
    return FORMALITY_LABEL.get(formality or '', 'REFERENCE-RENDERED')


def render(race_label, ev, tk, paper=False):
    L = [f"{race_label}　ケイバメトリクスばんえい v4.0-BAN", '']
    L.append('印')
    items = sorted(ev['marks'].items(), key=lambda kv: (MARK_ORDER.index(kv[1]) if kv[1] in MARK_ORDER else 9, kv[0]))
    L += ticket_tree._branch([f"{m} {n}" for n, m in items])
    L += ['F3S', '└─ ' + '-'.join(str(x) for x in ev['f3s'])]
    if ev['s3h']:
        L += ['S3H', '└─ ' + '-'.join(str(x) for x in ev['s3h'])]
    L += ['AKI', f"└─ {ev['aki']}", '券面の型', f"└─ {tk['shape']}", '']
    tickets = ([('馬単', tk['exacta'], None)] if tk.get('exacta') else []) + [('三連複', tk['trio'], None)]
    if tk['exact']:
        tickets.append(('三連単', tk['exact'], None))
    body, total = ticket_tree.block(tickets, unit=100, paper=paper)
    L.append(body)
    lab = formality_label(tk['formality'])
    L += ['', f"区分　{lab}　（{FORMALITY_NOTE[lab]}。ZAI・AKI・ASIは未較正。確率・EVではありません）"]
    return '\n'.join(L), total
