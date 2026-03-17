import tempfile
import unittest
from pathlib import Path

import sys


PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "scripts"))

from common import write_json  # noqa: E402
from process_inbox import build_plan, process_file  # noqa: E402


class ProcessInboxTests(unittest.TestCase):
    def test_build_plan_contains_expected_sections(self):
        payload = {
            "title": "AI travel planner",
            "text": "Build an AI travel planner app for weekend trips with a simple dashboard.",
        }
        plan = build_plan(payload)
        self.assertIn("## Summary", plan)
        self.assertIn("## Assumptions", plan)
        self.assertIn("## Next Steps", plan)
        self.assertIn("dashboard", plan.lower())

    def test_process_file_writes_plan_and_done_marker(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            (root / "inbox").mkdir()
            (root / "plans").mkdir()
            (root / "status").mkdir()
            inbox_path = root / "inbox" / "idea.json"
            write_json(
                inbox_path,
                {
                    "title": "Landing page",
                    "text": "Create a landing page for a small business idea.",
                },
            )

            plan_path = process_file(root, inbox_path)

            self.assertTrue(plan_path.exists())
            self.assertTrue((root / "status" / "idea.done").exists())
            self.assertIn("landing page", plan_path.read_text().lower())


if __name__ == "__main__":
    unittest.main()
