"""公開前の情報保護ゲート（公開リポジトリへの追加・変更を検査し、許されない情報があれば失敗させる）。

対象：git の差分（base..head）で追加・変更されたファイル。コード（.py/.yml/.md 等）も中身を検査する。
不許可（Fail-Closed）：
  A. JRA-VAN 由来の印：JV-Data の元レコード（Base64 化された RA/SE/O1… の固定長）、jravan バンドル・成績・スナップショットの形、
     "provider": "JRAVAN-DATALAB" を持つデータ、JRA-VAN の注記文。
  B. 有料・会員制の第三者情報の生データ：競馬ブック・BLOOD BIAS・TSL 等のページ本文・HTML、予測単勝などの値。
  C. 圧縮・アーカイブ・バイナリ（.gz/.zip/.7z/.tar/.bin/.sqlite/.db/.pkl 等）。
  D. 判定不能（デコードできない・巨大）なデータファイル。
コード中の識別子（例：関数名 jravan_source）は不許可にしない。データファイル（.json/.jsonl/.csv/.txt/.tsv/.log/.html）を重点的に見る。
使い方: python scripts/publication_gate.py <base> <head>   （CI・pre-push で使う）
"""
import json, re, subprocess, sys

BIN_EXT = (".gz", ".zip", ".7z", ".tar", ".tgz", ".bz2", ".xz", ".bin", ".sqlite", ".db", ".pkl", ".parquet", ".feather", ".npy")
DATA_EXT = (".json", ".jsonl", ".csv", ".tsv", ".txt", ".log", ".html", ".htm")
ALLOW_BIN_PREFIX = ("tests/fixtures/",)   # 架空データのみ。中身は別途テストで管理
RULES = [   # (分類, 正規表現, コードにも適用するか)
    ("A", re.compile(r'"provider"\s*:\s*"JRAVAN-DATALAB"'), False),
    ("A", re.compile(r'JRA-VAN 由来|JRA-VAN Data Lab\. 由来'), False),
    ("A", re.compile(r'"(?:records|jravan_bundle)"\s*:\s*\{\s*"(?:RA|SE|O1|WH|HR|UM|KS|CH)"'), False),
    ("A", re.compile(r'"b64"\s*:\s*"(?:UkE|U0U|TzE|V0g|SFI|VU0|S1M|Q0g)[A-Za-z0-9+/=]{40,}'), True),   # Base64 の RA/SE/O1/WH/HR/UM/KS/CH 実レコード
    ("A", re.compile(r'"raw_gzip_b64"\s*:\s*"[A-Za-z0-9+/=]{200,}'), True),
    ("B", re.compile(r'予測単勝|keibabook_pages_\d|<!DOCTYPE html|<html[ >]', re.I), False),
    ("B", re.compile(r'"(?:page_text|raw_html|html|body_text)"\s*:\s*"[^"]{500,}'), True),
]


def changed(base, head):
    out = subprocess.run(["git", "diff", "--name-only", "--diff-filter=AMR", base, head], capture_output=True, text=True, check=True).stdout
    return [p for p in out.splitlines() if p]


def scan(head, path):
    low = path.lower()
    if low.endswith(BIN_EXT) and not path.startswith(ALLOW_BIN_PREFIX):
        return [("C", "ARCHIVE_OR_BINARY")]
    blob = subprocess.run(["git", "show", f"{head}:{path}"], capture_output=True).stdout
    if len(blob) > 20 * 1024 * 1024:
        return [("D", "TOO_LARGE_TO_CLASSIFY")]
    try:
        text = blob.decode("utf-8")
    except UnicodeDecodeError:
        return [("D", "NOT_UTF8")] if low.endswith(DATA_EXT) else []
    hits = []
    is_code = low.endswith((".py", ".yml", ".yaml", ".md", ".sh", ".mjs", ".js", ".ts", ".toml", ".cfg", ".ini"))
    for cls, rx, on_code in RULES:
        if is_code and not on_code:
            continue
        if rx.search(text):
            hits.append((cls, rx.pattern[:40]))
    return hits


def main():
    base, head = sys.argv[1], sys.argv[2]
    bad = {}
    for p in changed(base, head):
        if p == "scripts/publication_gate.py" or p.startswith("tests/test_publication_gate"):
            continue
        h = scan(head, p)
        if h:
            bad[p] = sorted({c for c, _ in h})
    print(json.dumps({"base": base, "head": head, "status": "BLOCK" if bad else "PASS", "blocked": bad}, ensure_ascii=False, indent=1))
    sys.exit(3 if bad else 0)


if __name__ == "__main__":
    main()
