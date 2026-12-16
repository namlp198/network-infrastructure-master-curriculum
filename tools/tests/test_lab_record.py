import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from check_lab_record import addresses, check  # noqa: E402
from new_lab_record import create  # noqa: E402


class Records(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)

    def fill(self, d: Path, plan: str):
        for f in ["README.md", "results.md", "troubleshooting.md", "lessons-learned.md"]:
            (d / f).write_text("nội dung\n", encoding="utf-8")
        (d / "topology.md").write_text("```mermaid\nflowchart LR\n a---b\n```\n", encoding="utf-8")
        (d / "ip-plan.md").write_text(plan, encoding="utf-8")

    def test_fresh_template_fails(self):
        self.assertTrue(check(create("M00", self.root)))

    def test_filled_passes(self):
        d = create("M00", self.root)
        self.fill(d, "h1 10.10.0.11/24 fd00:10::11/64\n")
        self.assertEqual(check(d), [])

    def test_missing_ipv6_needs_reason(self):
        d = create("M01", self.root)
        self.fill(d, "h1 10.10.0.11/24\n")
        self.assertEqual(len(check(d)), 1)
        self.fill(d, "h1 10.10.0.11/24\nBỏ IPv6: thiết bị không hỗ trợ\n")
        self.assertEqual(check(d), [])

    def test_no_overwrite_and_bad_id(self):
        create("M00", self.root)
        with self.assertRaises(FileExistsError):
            create("M00", self.root)
        with self.assertRaises(ValueError):
            create("../x", self.root)

    def test_practice_record(self):
        d = create("LAB-00-01", self.root)
        self.assertEqual(d, self.root / "practice" / "M00-lab-01")
        self.assertEqual(len(check(d)), 2)
        (d / "notes.md").write_text("ping đạt\n", encoding="utf-8")
        (d / "topo.sh").write_text("#!/bin/sh\n", encoding="utf-8")
        self.assertEqual(check(d), [])

    def test_portfolio_folder_name(self):
        self.assertEqual(create("M00", self.root).name, "M00-lab-tooling")

    def test_addresses_ignore_times_and_versions(self):
        self.assertEqual(addresses("phiên bản 1.2 lúc 10:30"), (False, False))


if __name__ == "__main__":
    unittest.main()
