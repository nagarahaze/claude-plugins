"""~/.claude/rules とプロジェクトの .claude/rules の重複を探す(読み取りだけ)。

使い方: find_duplicate_rules.py [プロジェクトのフォルダ ...]  省略時は現在のフォルダ。
実体が同じファイル(リンク、ジャンクション)は1回だけ読まれるので、重複にしない。
"""

import os
import sys
from pathlib import Path


def real(path):
    return os.path.normcase(os.path.realpath(path))


def rule_files(root):
    """root 以下の .md を返す。リンク先も辿り、同じフォルダは2回辿らない。"""
    seen = set()
    found = []
    for folder, subfolders, names in os.walk(root, followlinks=True):
        key = real(folder)
        if key in seen:
            subfolders.clear()
            continue
        seen.add(key)
        subfolders.sort()
        found += [Path(folder) / n for n in sorted(names) if n.lower().endswith(".md")]
    return found


def content(path):
    return path.read_bytes().replace(b"\r\n", b"\n")


def name_key(path):
    return (path.parent.name.lower(), path.name.lower())


def load(paths):
    loaded = []
    for path in paths:
        try:
            loaded.append((path, real(path), content(path)))
        except OSError as error:
            print(f"読めません: {path} ({error.strerror})")
    return loaded


def check(project, user):
    """1つのプロジェクトの (重複, 古い写しの可能性) を返す。"""
    user_reals = {r for _, r, _ in user}
    duplicates, stale = [], []
    for path, key, data in load(rule_files(project / ".claude" / "rules")):
        if key in user_reals:
            continue
        same = [u for u, _, d in user if d == data]
        if same:
            duplicates += [(u, path) for u in same]
        else:
            stale += [(u, path) for u, _, _ in user if name_key(u) == name_key(path)]
    return duplicates, stale


def show(title, pairs):
    if pairs:
        print(title)
        for user_path, project_path in pairs:
            print(f"  ユーザー側:   {user_path}")
            print(f"  プロジェクト: {project_path}")


def main(args):
    sys.stdout.reconfigure(encoding="utf-8")
    config = os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude"
    user_root = Path(config).expanduser() / "rules"
    user = load(rule_files(user_root))
    print(f"ユーザー側: {user_root} (.md {len(user)} 件)")
    status = 0
    for arg in args or ["."]:
        project = Path(arg).resolve()
        print(f"\n== {project}")
        if not project.is_dir():
            print("フォルダがありません。")
            status = 2
            continue
        duplicates, stale = check(project, user)
        show("重複(内容が同じで実体が別。二重に読まれる):", duplicates)
        show("古い写しの可能性(名前が同じで内容が違う):", stale)
        if not duplicates and not stale:
            print("重複はありません。")
    return status


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
