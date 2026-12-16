"""Đặc tả nghiệm thu LAB-05-04 (Elective). Bạn viết bgpsel.py trong cùng thư mục.

Chạy: python3 -m unittest -v test_bgpsel
best(paths) -> path thắng. path: {"name","local_pref","as_path":[...],"origin":"igp|egp|incomplete",
  "med","ebgp":bool,"igp_cost","router_id"}
  Thứ tự: local_pref cao, as_path ngắn, origin igp<egp<incomplete, med thấp (CHỈ so khi cùng AS đầu;
  ở đây coi mỗi lần so là một cặp, xét path lần lượt), eBGP, igp_cost thấp, router_id thấp.
permit(rules, prefix) -> bool; rules = [(action, prefix, ge|None, le|None)], khớp đầu tiên thắng, mặc định cấm.
  Không ge/le: độ dài phải bằng đúng.
"""
import unittest

import bgpsel as b


def p(name, **kw):
    base = {"name": name, "local_pref": 100, "as_path": [65001], "origin": "igp", "med": 0,
            "ebgp": True, "igp_cost": 0, "router_id": "10.0.0.9"}
    return base | kw


def win(*paths):
    return b.best(list(paths))["name"]


class Bgp(unittest.TestCase):
    def test_order(self):
        self.assertEqual(win(p("a", local_pref=200, as_path=[1, 2, 3]), p("b")), "a")
        self.assertEqual(win(p("a", as_path=[1, 2]), p("b")), "b")
        self.assertEqual(win(p("a", origin="incomplete"), p("b")), "b")
        self.assertEqual(win(p("a", med=50), p("b", med=10)), "b")
        self.assertEqual(win(p("a", ebgp=False), p("b")), "b")
        self.assertEqual(win(p("a", router_id="10.0.0.10"), p("b", router_id="10.0.0.9")), "b")

    def test_med_ignored_between_different_as(self):
        self.assertEqual(win(p("a", med=50, router_id="10.0.0.1"), p("b", as_path=[65002], med=10)), "a")

    def test_prefix_list(self):
        rules = [("deny", "10.0.0.0/8", 25, 32), ("permit", "10.0.0.0/8", None, 24),
                 ("permit", "192.168.1.0/24", None, None)]
        self.assertTrue(b.permit(rules, "10.51.3.0/24"))
        self.assertTrue(b.permit(rules, "10.0.0.0/8"))
        self.assertFalse(b.permit(rules, "10.51.3.0/25"))
        self.assertTrue(b.permit(rules, "192.168.1.0/24"))
        self.assertFalse(b.permit(rules, "192.168.1.0/25"))
        self.assertFalse(b.permit(rules, "0.0.0.0/0"))


if __name__ == "__main__":
    unittest.main()
