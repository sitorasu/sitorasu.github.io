import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "check_lastmod.py"
HOOK = ROOT / ".githooks" / "pre-commit"


def article(lastmod: str = "", *, draft: bool = False, body: str = "本文") -> str:
    return (
        f"---\ndraft: {'true' if draft else 'false'}\n"
        f"{lastmod}title: test\n---\n\n{body}\n"
    )


class LastmodCheckTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.git("init", "-q")
        self.git("config", "user.name", "Test")
        self.git("config", "user.email", "test@example.com")
        self.write("content/posts/one.md", article("lastmod: 2025-01-01\n"))
        self.write("content/works/two/index.md", article())
        self.write("content/posts/draft.md", article(draft=True))
        self.write("content/posts/rename.md", article("lastmod: 2025-01-01\n"))
        self.git("add", "content")
        self.git("commit", "-qm", "base")
        self.git("update-ref", "refs/remotes/origin/main", "HEAD")

    def git(self, *args: str, check: bool = True) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            ["git", *args],
            cwd=self.root,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=check,
        )

    def write(self, name: str, contents: str) -> None:
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(contents, encoding="utf-8")

    def check_lastmod(self) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            ["uv", "run", "--script", str(SCRIPT)],
            cwd=self.root,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )

    def test_reports_all_unchanged_or_missing_and_accepts_updates(self) -> None:
        self.write("content/posts/one.md",
                   article("lastmod: 2025-01-01\n", body="changed"))
        self.write("content/works/two/index.md", article(body="changed"))
        self.git("add", "content")
        result = self.check_lastmod()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("content/posts/one.md", result.stderr)
        self.assertIn("content/works/two/index.md", result.stderr)

        self.write("content/posts/one.md", article("lastmod: 2025-01-02\n"))
        self.write("content/works/two/index.md",
                   article("lastmod: 2025-01-02\n"))
        self.git("add", "content")
        self.assertEqual(self.check_lastmod().returncode, 0)

        self.write("content/posts/one.md", article())
        self.git("add", "content/posts/one.md")
        result = self.check_lastmod()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("lastmod がありません", result.stderr)
        self.write("content/posts/one.md", article('lastmod: "  "\n'))
        self.git("add", "content/posts/one.md")
        self.assertNotEqual(self.check_lastmod().returncode, 0)

    def test_equivalent_quoted_date_is_unchanged(self) -> None:
        path = "content/posts/one.md"
        self.write(path, article('lastmod: "2025-01-01"\n', body="changed"))
        self.git("add", path)
        self.assertNotEqual(self.check_lastmod().returncode, 0)

    def test_non_yaml_front_matter_fails(self) -> None:
        path = "content/posts/one.md"
        for contents in (
            '+++\nlastmod = 2025-01-02\n+++\nbody\n',
            '{"lastmod": "2025-01-02"}\nbody\n',
        ):
            with self.subTest(contents=contents):
                self.write(path, contents)
                self.git("add", path)
                result = self.check_lastmod()
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(path, result.stderr)

    def test_compares_index_with_head_not_worktree_or_origin(self) -> None:
        path = "content/posts/one.md"
        self.write(path, article("lastmod: 2025-01-02\n"))
        self.git("add", path)
        self.git("commit", "-qm", "update after origin")
        self.write(path, article("lastmod: 2025-01-02\n", body="staged"))
        self.git("add", path)
        self.write(path, article("lastmod: 2025-01-03\n", body="unstaged"))
        result = self.check_lastmod()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(path, result.stderr)
        self.git("add", path)
        self.assertEqual(self.check_lastmod().returncode, 0)

    def test_excludes_drafts_new_files_deletions_and_renames(self) -> None:
        self.write("content/posts/draft.md", article(body="published now"))
        self.write("content/posts/new.md", article())
        self.write("content/works/two/cover.jpg", "image")
        self.git("mv", "content/posts/rename.md", "content/posts/renamed.md")
        self.git("rm", "content/posts/one.md")
        self.git("add", "content")
        self.assertEqual(self.check_lastmod().returncode, 0)

    def test_origin_draft_field_absent_is_published(self) -> None:
        path = "content/posts/one.md"
        self.write(path, "---\nlastmod: 2025-01-01\ntitle: test\n---\nbody\n")
        self.git("add", path)
        self.git("commit", "-qm", "remove draft")
        self.git("update-ref", "refs/remotes/origin/main", "HEAD")
        self.write(path, "---\nlastmod: 2025-01-01\ntitle: test\n---\nchanged\n")
        self.git("add", path)
        self.assertNotEqual(self.check_lastmod().returncode, 0)

    def test_article_not_on_origin_is_excluded_after_first_commit(self) -> None:
        path = "content/posts/new.md"
        self.write(path, article())
        self.git("add", path)
        self.git("commit", "-qm", "add article")
        self.write(path, article(body="changed"))
        self.git("add", path)
        self.assertEqual(self.check_lastmod().returncode, 0)

    def test_paths_with_spaces_and_newlines(self) -> None:
        path = "content/posts/space and\nnewline.md"
        self.write(path, article("lastmod: 2025-01-01\n"))
        self.git("add", path)
        self.git("commit", "-qm", "add article")
        self.git("update-ref", "refs/remotes/origin/main", "HEAD")
        self.write(path, article("lastmod: 2025-01-01\n", body="changed"))
        self.git("add", path)
        result = self.check_lastmod()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(path, result.stderr)

    def test_missing_origin_and_malformed_front_matter_fail(self) -> None:
        path = "content/posts/one.md"
        self.write(path, article("lastmod: 2025-01-01\n", body="changed"))
        self.git("add", path)
        self.git("update-ref", "-d", "refs/remotes/origin/main")
        self.assertNotEqual(self.check_lastmod().returncode, 0)
        self.git("update-ref", "refs/remotes/origin/main", "HEAD")
        self.write(path, "---\nlastmod: [\n---\nbody\n")
        self.git("add", path)
        result = self.check_lastmod()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("検証に失敗", result.stderr)
        self.write(path, "---\nlastmod: 2025-01-02\n")
        self.git("add", path)
        self.assertNotEqual(self.check_lastmod().returncode, 0)

    def test_malformed_origin_front_matter_fails(self) -> None:
        path = "content/posts/one.md"
        self.write(path, "---\ndraft: [\n---\nbody\n")
        self.git("add", path)
        self.git("commit", "-qm", "malformed origin")
        self.git("update-ref", "refs/remotes/origin/main", "HEAD")
        self.write(path, article("lastmod: 2025-01-02\n"))
        self.git("add", path)
        result = self.check_lastmod()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("refs/remotes/origin/main", result.stderr)

    def test_reports_parse_errors_and_unchanged_articles_together(self) -> None:
        self.write("content/posts/one.md", "---\nlastmod: [\n---\n")
        self.write("content/works/two/index.md", article(body="changed"))
        self.git("add", "content")
        result = self.check_lastmod()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("content/posts/one.md", result.stderr)
        self.assertIn("content/works/two/index.md", result.stderr)

    def test_pre_commit_blocks_then_allows_without_modifying_index(self) -> None:
        (self.root / ".githooks").mkdir()
        (self.root / "scripts").mkdir()
        shutil.copy2(HOOK, self.root / ".githooks" / "pre-commit")
        shutil.copy2(SCRIPT, self.root / "scripts" / "check_lastmod.py")
        self.git("config", "core.hooksPath", ".githooks")
        path = "content/posts/one.md"
        self.write(path, article("lastmod: 2025-01-01\n", body="staged"))
        self.git("add", path)
        self.write(path, article("lastmod: 2025-01-03\n", body="unstaged"))
        before_index = self.git("diff", "--cached").stdout
        before_worktree = self.git("diff").stdout
        result = self.git("commit", "-m", "change", check=False)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(path, result.stderr)
        self.assertEqual(self.git("diff", "--cached").stdout, before_index)
        self.assertEqual(self.git("diff").stdout, before_worktree)
        self.git("add", path)
        self.assertEqual(self.git("commit", "-m", "change",
                         check=False).returncode, 0)


if __name__ == "__main__":
    unittest.main()
