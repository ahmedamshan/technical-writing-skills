"""Tests for the verified-feature-docs checkers.

Run from the repository root:  python3 -m unittest discover -s tests -v
"""

import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "verified-feature-docs"
GOLDEN = SKILL / "examples" / "golden" / "output"
sys.path.insert(0, str(SKILL / "scripts"))

import check_dita  # noqa: E402
import check_ledger  # noqa: E402

LEDGER_HEADER = "| ID | Claim | Topic | Evidence | Source | Status | Notes |\n| --- | --- | --- | --- | --- | --- | --- |\n"


def run(main, argv):
    """Run a checker's main() quietly and return its exit code and output."""
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(io.StringIO()):
        code = main(argv)
    return code, buf.getvalue()


def write(directory: Path, name: str, text: str) -> Path:
    path = directory / name
    path.write_text(text, encoding="utf-8")
    return path


class GoldenExample(unittest.TestCase):
    def test_topics_pass(self):
        code, out = run(check_dita.main, [str(GOLDEN / "topics")])
        self.assertEqual(code, 0, out)

    def test_topics_fail_strict_because_of_open_items(self):
        code, _ = run(check_dita.main, ["--strict", str(GOLDEN / "topics")])
        self.assertEqual(code, 1)

    def test_ledger_passes_with_cross_checks(self):
        code, out = run(check_ledger.main, [str(GOLDEN / "ledger.md"), "--topics", str(GOLDEN / "topics"),
                                            "--review", str(GOLDEN / "review-package.md")])
        self.assertEqual(code, 0, out)


class DitaChecks(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def findings(self, name, xml):
        return check_dita.check_file(write(self.dir, name, xml), strict=False)

    def rules(self, findings, severity):
        return {f.rule for f in findings if f.severity == severity}

    def test_malformed_xml_is_an_error(self):
        f = self.findings("broken.dita", "<task id='broken'><title>x</task>")
        self.assertIn("well-formed", self.rules(f, "error"))

    def test_missing_shortdesc_is_an_error(self):
        f = self.findings("no-sd.dita", "<concept id='no-sd'><title>No short description</title><conbody/></concept>")
        self.assertIn("shortdesc", self.rules(f, "error"))

    def test_step_without_cmd_is_an_error(self):
        xml = ("<task id='t'><title>Do it</title><shortdesc>Do the thing so that the other thing happens for users.</shortdesc>"
               "<taskbody><steps><step><info>x</info></step></steps><result><p>Done.</p></result></taskbody></task>")
        self.assertIn("task-cmd", self.rules(self.findings("t.dita", xml), "error"))

    def test_style_and_markup_warnings(self):
        xml = ("<task id='s'><title>Save</title><shortdesc>Save your changes so they are kept, e.g. after editing a setting.</shortdesc>"
               "<taskbody><steps><step><cmd>Click <b>Save</b>.</cmd></step></steps><result><p>Saved.</p></result></taskbody></task>")
        warnings = self.rules(self.findings("s.dita", xml), "warning")
        self.assertTrue({"style", "markup"} <= warnings)

    def test_text_in_draft_comments_is_not_style_checked(self):
        xml = ("<concept id='c'><title>Concept</title><shortdesc>Explains the concept so that readers understand how it works.</shortdesc>"
               "<conbody><p>Text.<draft-comment>L-01: click here e.g.</draft-comment></p></conbody></concept>")
        self.assertNotIn("style", self.rules(self.findings("c.dita", xml), "warning"))


class LedgerChecks(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def check(self, rows, topics=None, review=None):
        ledger = write(self.dir, "ledger.md", LEDGER_HEADER + rows)
        argv = [str(ledger)]
        if topics is not None:
            tdir = self.dir / "topics"
            tdir.mkdir(exist_ok=True)
            for name, xml in topics.items():
                write(tdir, name, xml)
            argv += ["--topics", str(tdir)]
        if review is not None:
            argv += ["--review", str(write(self.dir, "review.md", review))]
        return run(check_ledger.main, argv)

    def test_bad_status_and_missing_source(self):
        code, out = self.check("| L-01 | Claim | a.dita | code | | done | |\n")
        self.assertEqual(code, 1)
        self.assertIn("status 'done'", out)
        self.assertIn("source is required", out)

    def test_open_item_needs_draft_comment(self):
        topic = "<concept id='a'><title>A</title><shortdesc>An explanation that is long enough to pass checks.</shortdesc><conbody/></concept>"
        code, out = self.check("| L-01 | Limit is 40 | a.dita | code, ac | X.cs; AC1 | conflict | Disagree |\n", {"a.dita": topic})
        self.assertEqual(code, 1)
        self.assertIn("no open <draft-comment>", out)

    def test_stale_draft_comment_is_an_error(self):
        topic = ("<concept id='a'><title>A</title><shortdesc>An explanation that is long enough to pass checks.</shortdesc>"
                 "<conbody><p>x<draft-comment>L-01: confirm</draft-comment></p></conbody></concept>")
        code, out = self.check("| L-01 | Limit is 40 | a.dita | code | X.cs | verified | |\n", {"a.dita": topic})
        self.assertEqual(code, 1)
        self.assertIn("stale draft comment", out)

    def test_open_item_missing_from_review(self):
        code, out = self.check("| L-01 | Shows in history | none | ac | | unverified | Not in PR |\n", review="# Review\n")
        self.assertEqual(code, 1)
        self.assertIn("missing from the review package", out)


if __name__ == "__main__":
    unittest.main()
