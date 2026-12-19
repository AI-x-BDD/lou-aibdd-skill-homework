# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///

"""將已驗證的任務分支快轉整合到本機 main，並保留任務分支。"""

import argparse
import re
import subprocess
import sys
from pathlib import Path


class MergeError(Exception):
    """可回報給執行者的整合失敗。"""


def git(*args: str, cwd: Path | None = None) -> str:
    try:
        result = subprocess.run(
            ["git", *args],
            cwd=cwd,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            check=False,
        )
    except OSError as exc:
        raise MergeError(f"無法執行 Git：{exc}") from exc
    if result.returncode != 0:
        details = (result.stderr or result.stdout).strip()
        command = "git " + " ".join(args)
        raise MergeError(f"{command} 失敗（exit {result.returncode}）：{details}")
    return result.stdout.strip()


def current_branch(cwd: Path | None) -> str:
    try:
        return git("branch", "--show-current", cwd=cwd) or "detached HEAD"
    except MergeError:
        return "無法判定"


def merge_local_main(branch: str, expected_head: str) -> str:
    if not re.fullmatch(r"(?:[0-9a-fA-F]{40}|[0-9a-fA-F]{64})", expected_head):
        raise MergeError("--expected-head 必須是完整的 40 或 64 位 Git commit SHA")
    if branch == "main":
        raise MergeError("任務分支不可為 main")

    root = Path(git("rev-parse", "--show-toplevel"))
    git("check-ref-format", "--branch", branch, cwd=root)
    if current_branch(root) != branch:
        raise MergeError(f"目前分支是 {current_branch(root)}，預期為 {branch}")

    branch_ref = f"refs/heads/{branch}"
    branch_head = git("rev-parse", "--verify", f"{branch_ref}^{{commit}}", cwd=root)
    git("rev-parse", "--verify", "refs/heads/main^{commit}", cwd=root)
    if branch_head.lower() != expected_head.lower():
        raise MergeError(
            f"任務分支提交已變動：預期 {expected_head.lower()}，實際 {branch_head}"
        )

    tracked_changes = git("status", "--porcelain", "--untracked-files=no", cwd=root)
    if tracked_changes:
        raise MergeError("工作目錄或暫存區仍有未提交的已追蹤修改，停止整合")

    git("switch", "main", cwd=root)
    git("merge", "--ff-only", expected_head.lower(), cwd=root)

    main_head = git("rev-parse", "--verify", "HEAD", cwd=root)
    if current_branch(root) != "main" or main_head.lower() != expected_head.lower():
        raise MergeError(
            f"合併後 main 的提交不符：預期 {expected_head.lower()}，實際 {main_head}"
        )
    branch_head_after = git("rev-parse", "--verify", f"{branch_ref}^{{commit}}", cwd=root)
    if branch_head_after.lower() != expected_head.lower():
        raise MergeError(
            f"整合期間任務分支提交已變動：預期 {expected_head.lower()}，實際 {branch_head_after}"
        )
    return main_head


def main() -> int:
    parser = argparse.ArgumentParser(
        description="將已驗證的任務分支快轉合併到本機 main，並保留任務分支"
    )
    parser.add_argument("--branch", required=True, help="已完成合併前驗證的任務分支")
    parser.add_argument(
        "--expected-head", required=True, help="合併前驗證時記錄的完整 commit SHA"
    )
    args = parser.parse_args()

    try:
        main_head = merge_local_main(args.branch, args.expected_head)
    except MergeError as exc:
        print(f"本機整合失敗：{exc}", file=sys.stderr)
        print(f"目前分支：{current_branch(None)}", file=sys.stderr)
        print(f"任務分支：{args.branch}（腳本未執行刪除）", file=sys.stderr)
        return 1

    print("本機整合成功")
    print(f"main 提交：{main_head}")
    print(f"任務分支：{args.branch}（已保留）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
