"""Đặc tả nghiệm thu LAB-04-02. Bạn viết plancheck.py trong cùng thư mục.

Chạy: python3 -m unittest -v test_plancheck
check(plan, headroom=0.3) -> list[str] "mã: chi tiết"; mã:
  site-overlap      hai site chồng tổng hợp (IPv4 hoặc IPv6)
  outside-site      subnet không nằm trong tổng hợp của site
  overlap           hai subnet cùng site chồng nhau
  too-small         host khả dụng < hosts * (1 + headroom)
  v6-not-64         prefix IPv6 của subnet không phải /64
  duplicate-vlan    trùng VLAN trong một site
  missing           thiếu "ipv4" hoặc "ipv6" ở subnet
"""
import copy
import json
import unittest
from pathlib import Path

import plancheck as p

EXAMPLE = json.loads((Path(__file__).parent / "plan_example.json").read_text(encoding="utf-8")) \
    if (Path(__file__).parent / "plan_example.json").exists() else None


def codes(plan):
    return sorted(x.split(":")[0] for x in p.check(plan))


class PlanCheck(unittest.TestCase):
    def setUp(self):
        self.plan = copy.deepcopy(EXAMPLE)
        self.sub = self.plan["sites"]["cn-a"]["subnets"]

    def test_example_is_clean(self):
        self.assertEqual(p.check(self.plan), [])

    def test_subnet_problems(self):
        self.sub[1].update(vlan=10, ipv4="10.2.0.128/25", ipv6="fd4a:7c10:2:20::/72")
        self.assertEqual(codes(self.plan), ["duplicate-vlan", "overlap", "v6-not-64"])

    def test_outside_and_small(self):
        self.sub[0].update(ipv4="10.3.0.0/25")           # 126 host < 120 * 1.3
        self.assertEqual(codes(self.plan), ["outside-site", "too-small"])

    def test_missing(self):
        del self.sub[0]["ipv6"]
        self.assertEqual(codes(self.plan), ["missing"])

    def test_site_overlap(self):
        self.plan["sites"]["cn-b"] = {"ipv4": "10.2.8.0/21", "ipv6": "fd4a:7c10:3::/56", "subnets": []}
        self.assertEqual(codes(self.plan), ["site-overlap"])


if __name__ == "__main__":
    unittest.main()
