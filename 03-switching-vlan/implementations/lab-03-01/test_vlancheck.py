"""Đặc tả nghiệm thu LAB-03-01. Bạn viết vlancheck.py trong cùng thư mục.

Chạy: python3 -m unittest -v test_vlancheck
load(json_text) -> {cổng: {vid: set cờ}} từ output `bridge -j vlan show`
    (cờ: "PVID", "Egress Untagged"; mục có "vlanEnd" là một dải)
check(plan, actual) -> list[str] "mã: chi tiết"; mã: missing-port, missing-vlan, extra-vlan,
    wrong-pvid, tagging, default-vlan (cổng trong plan còn mang VLAN 1 mà plan không yêu cầu)
    plan: {"p": {"access": vid}} hoặc {"p": {"tagged": [vid, ...]}}
    VLAN 1 thừa chỉ báo default-vlan. Cổng không có trong plan được bỏ qua.
"""
import json
import unittest

import vlancheck as v


def show(**ports):
    return json.dumps([{"ifname": p, "vlans": entries} for p, entries in ports.items()])


ACCESS = {"flags": ["PVID", "Egress Untagged"]}
PLAN = {"p1": {"access": 10}, "trunk": {"tagged": [10, 20]}}


def codes(problems):
    return sorted(p.split(":")[0] for p in problems)


class VlanCheck(unittest.TestCase):
    def test_load_with_range(self):
        got = v.load(show(trunk=[{"vlan": 10, "vlanEnd": 12}], p1=[{"vlan": 10, **ACCESS}]))
        self.assertEqual(sorted(got["trunk"]), [10, 11, 12])
        self.assertEqual(got["p1"][10], {"PVID", "Egress Untagged"})

    def test_correct(self):
        a = v.load(show(p1=[{"vlan": 10, **ACCESS}], trunk=[{"vlan": 10}, {"vlan": 20}], br0=[{"vlan": 1}]))
        self.assertEqual(v.check(PLAN, a), [])

    def test_problems(self):
        a = v.load(show(p1=[{"vlan": 1, **ACCESS}, {"vlan": 10}], trunk=[{"vlan": 10, **ACCESS}, {"vlan": 30}]))
        self.assertEqual(codes(v.check(PLAN, a)),
                         ["default-vlan", "extra-vlan", "missing-vlan", "tagging", "tagging", "wrong-pvid", "wrong-pvid"])

    def test_missing_port(self):
        self.assertEqual(codes(v.check(PLAN, {})), ["missing-port", "missing-port"])


if __name__ == "__main__":
    unittest.main()
