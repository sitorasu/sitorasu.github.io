# /// script
# requires-python = ">=3.14"
# dependencies = [
#     "python-frontmatter>=1.3.0",
#     "PyYAML",
# ]
# ///

import os
import subprocess
import sys
from datetime import date
from pathlib import PurePosixPath

import frontmatter
import yaml


class CheckError(Exception):
    pass


def git(*args: str) -> bytes:
    result = subprocess.run(
        ["git", *args], stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False
    )
    if result.returncode:
        message = result.stderr.decode("utf-8", errors="replace").strip()
        raise CheckError(
            f"git {' '.join(args)}: {message or 'command failed'}")
    return result.stdout


def metadata(revision: str, path: str) -> dict[str, object]:
    try:
        text = git("cat-file", "blob",
                   f"{revision}:{path}").decode("utf-8").lstrip()
        handler = frontmatter.default_handlers.YAMLHandler()
        if not handler.detect(text):
            raise ValueError("YAML front matter not found")
        source, _ = handler.split(text)
        values = handler.load(source)
        if not isinstance(values, dict):
            raise ValueError("front matter must be a mapping")
        return values
    except (UnicodeDecodeError, ValueError, yaml.YAMLError) as error:
        raise CheckError(f"{revision or 'index'}:{path}: {error}") from error


def lastmod_value(value: object) -> object:
    if isinstance(value, date):
        return value.isoformat()
    return value


def is_article(path: str) -> bool:
    parts = PurePosixPath(path).parts
    return (
        len(parts) >= 3
        and parts[0] == "content"
        and parts[1] in {"posts", "works"}
        and path.endswith(".md")
    )


def main() -> int:
    try:
        # 変更された記事を取得する
        changed = git("diff", "--cached", "--name-only", "-z",
                      "--diff-filter=M", "--find-renames")
        paths = [os.fsdecode(path) for path in changed.split(b"\0") if path]
        paths = [path for path in paths if is_article(path)]
        if not paths:
            return 0

        # origin/mainが存在することを確認する
        git("rev-parse", "--verify", "refs/remotes/origin/main^{commit}")

        # origin/mainにおいて公開状態の記事について、lastmodが更新されているか確認する
        failures = []
        for path in paths:
            try:
                original = git(
                    "--literal-pathspecs",
                    "ls-tree",
                    "-z",
                    "--full-tree",
                    "refs/remotes/origin/main",
                    "--",
                    path,
                )
                if not original:
                    continue
                if metadata("refs/remotes/origin/main", path).get("draft") is True:
                    continue

                old = lastmod_value(metadata("HEAD", path).get("lastmod"))
                new = lastmod_value(metadata("", path).get("lastmod"))
                if new is None or (isinstance(new, str) and not new.strip()) or new == [] or new == {}:
                    failures.append(f"{path}: lastmod がありません")
                elif new == old:
                    failures.append(f"{path}: lastmod が HEAD から変更されていません")
            except CheckError as error:
                failures.append(str(error))

        if failures:
            print("lastmod の検証に失敗しました:", file=sys.stderr)
            for failure in failures:
                print(f"  {failure}", file=sys.stderr)
            return 1
        return 0
    except (CheckError, OSError) as error:
        print(f"lastmod の検証に失敗しました: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
