# /// script
# requires-python = "==3.12.12"
# dependencies = []
# ///

"""Unstage a repository and emit the changes needed for commit planning."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path


MAX_TEXT_BYTES = 256 * 1024
PREVIEW_BYTES = 16 * 1024


class GitError(Exception):
    pass


def git(directory: Path, *arguments: str) -> bytes:
    command = ["git", "-C", str(directory), *arguments]
    result = subprocess.run(command, capture_output=True, check=False)
    if result.returncode != 0:
        detail = result.stderr.decode("utf-8", errors="replace").strip()
        raise GitError(f"{' '.join(arguments)} 失敗：{detail or f'exit {result.returncode}'}")
    return result.stdout


def decode(value: bytes) -> str:
    return value.decode("utf-8", errors="surrogateescape")


def status_entries(raw: bytes) -> list[dict[str, str]]:
    fields = raw.split(b"\0")
    entries: list[dict[str, str]] = []
    index = 0
    while index < len(fields) and fields[index]:
        record = fields[index]
        if len(record) < 4 or record[2:3] != b" ":
            raise GitError("無法解析 Git porcelain 狀態")
        state = decode(record[:2])
        entry = {"state": state, "path": decode(record[3:])}
        if "R" in state or "C" in state:
            index += 1
            if index >= len(fields) or not fields[index]:
                raise GitError("Git rename/copy 狀態缺少原始路徑")
            entry["original_path"] = decode(fields[index])
        entries.append(entry)
        index += 1
    return entries


def untracked_file(root: Path, relative: str) -> dict[str, object]:
    path = root / relative
    item: dict[str, object] = {"path": relative}
    if path.is_symlink():
        item.update(kind="symlink", target=os.readlink(path))
        return item
    try:
        size = path.stat().st_size
        digest = hashlib.sha256()
        prefix = bytearray()
        with path.open("rb") as stream:
            for block in iter(lambda: stream.read(64 * 1024), b""):
                digest.update(block)
                if len(prefix) < MAX_TEXT_BYTES + 1:
                    prefix.extend(block[: MAX_TEXT_BYTES + 1 - len(prefix)])
        item.update(size_bytes=size, sha256=digest.hexdigest())
        sample = bytes(prefix)
        if b"\0" in sample:
            item.update(kind="binary", summary="二進位檔；提供大小與 SHA-256")
        elif size > MAX_TEXT_BYTES:
            item.update(
                kind="large_text",
                preview=sample[:PREVIEW_BYTES].decode("utf-8", errors="replace"),
                summary="文字檔超過輸出上限；分組前若摘要不足，須讀取原檔",
                needs_full_review=True,
            )
        else:
            try:
                item.update(kind="text", content=sample.decode("utf-8"))
            except UnicodeDecodeError:
                item.update(kind="binary", summary="非 UTF-8 檔；提供大小與 SHA-256")
    except OSError as error:
        item.update(kind="unreadable", error=str(error), needs_full_review=True)
    return item


def collect(requested: Path) -> dict[str, object]:
    root = Path(decode(git(requested, "rev-parse", "--show-toplevel")).strip())
    before = status_entries(git(root, "status", "--porcelain=v1", "-z", "--untracked-files=all"))
    if not before:
        raise GitError("repository 沒有可提交修改，未執行 unstage")
    if any("U" in item["state"] or item["state"] in {"AA", "DD"} for item in before):
        raise GitError("repository 含未解決衝突，未執行 unstage")

    had_staged = any(item["state"][0] not in {" ", "?"} for item in before)
    if had_staged:
        try:
            git(root, "rev-parse", "--verify", "HEAD")
        except GitError:
            git(root, "read-tree", "--empty")
        else:
            git(root, "reset", "--mixed", "--quiet", "HEAD")

    after = status_entries(git(root, "status", "--porcelain=v1", "-z", "--untracked-files=all"))
    staged = [item for item in after if item["state"][0] not in {" ", "?"}]
    if staged:
        raise GitError(f"unstage 後仍有已暫存項目：{staged}")
    if not after:
        raise GitError("unstage 後沒有可提交修改")

    try:
        branch = decode(git(root, "symbolic-ref", "--quiet", "--short", "HEAD")).strip()
    except GitError:
        branch = decode(git(root, "rev-parse", "--short", "HEAD")).strip()

    untracked = [untracked_file(root, item["path"]) for item in after if item["state"] == "??"]
    return {
        "repository": str(root),
        "branch": branch,
        "unstaged_previous_index": had_staged,
        "status": after,
        "diff": decode(git(root, "diff", "--no-ext-diff", "--no-color", "--")),
        "untracked": untracked,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, required=True, help="Git repository 內的目錄")
    args = parser.parse_args()
    if sys.version_info[:3] != (3, 12, 12):
        print("需要 Python 3.12.12", file=sys.stderr)
        return 2
    try:
        report = collect(args.repo)
    except (GitError, OSError) as error:
        print(f"盤點停止：{error}", file=sys.stderr)
        try:
            current = status_entries(git(args.repo, "status", "--porcelain=v1", "-z", "--untracked-files=all"))
            staged = [item["path"] for item in current if item["state"][0] not in {" ", "?"}]
            print(f"目前已暫存項目：{staged}", file=sys.stderr)
        except (GitError, OSError):
            print("目前暫存狀態無法確認", file=sys.stderr)
        return 1
    print(json.dumps(report, ensure_ascii=True, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
