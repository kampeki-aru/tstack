"""Offline regression tests for PR council's fallback watchers."""

import runpy
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import patch


SCRIPTS = Path(__file__).resolve().parents[1] / "skills" / "babysit-pr" / "scripts"


class ReviewWatchTest(unittest.TestCase):
    def test_push_without_checks(self):
        for script in ("pr-wait", "bb-pr-wait"):
            for already_pushed in (True, False):
                with self.subTest(script=script, already_pushed=already_pushed):
                    self.check_push(script, already_pushed)

    def check_push(self, script, already_pushed):
        watcher = runpy.run_path(str(SCRIPTS / script))["Watcher"]
        reviewed = "a" * (12 if script == "bb-pr-wait" else 40)
        pushed = "b" * len(reviewed)
        with tempfile.TemporaryDirectory() as tmp, redirect_stdout(StringIO()) as output:
            with patch.dict(watcher.poll.__globals__, STATE_DIR=Path(tmp)):
                watch = watcher("owner/repo", 17, "any-change", 20, reviewed_head=reviewed)
                head = pushed if already_pushed else reviewed
                if script == "pr-wait":
                    watch.required = set()
                    watch.fetch_checks = lambda: {}
                    watch.fetch_pr = lambda: {
                        "state": "OPEN", "headRefOid": head, "baseRefName": "main",
                        "viewer": "reviewer", "mergeStateStatus": "CLEAN",
                        "comments": {"nodes": []}, "reviews": {"nodes": []},
                        "reviewThreads": {"nodes": []},
                    }
                else:
                    watch.me = "reviewer"
                    watcher.poll.__globals__["bb"] = lambda path: {
                        "state": "OPEN", "links": {"html": {"href": "example"}},
                        "source": {"commit": {"hash": head}},
                        "destination": {"commit": {"hash": "base"}, "branch": {"name": "main"}},
                    }
                    watch.fetch_statuses = lambda sha: {}
                    watch.scan_comments = lambda pr: None
                    watch.pair_info = lambda *args: {"behind": "0", "diff_conflicts": []}
                    watch.merge_checks = lambda: ([], None)
                if not already_pushed:
                    watch.poll()
                    watch.baseline = False
                    watch.poll()
                    self.assertEqual(output.getvalue(), "")
                    head = pushed
                with self.assertRaises(SystemExit) as exit_status:
                    watch.poll()
                self.assertEqual(exit_status.exception.code, 0)
                self.assertIn("head moved aaaaaaa -> bbbbbbb", output.getvalue())
                if script == "bb-pr-wait":
                    self.assertEqual(watch.load()["head"], pushed)
