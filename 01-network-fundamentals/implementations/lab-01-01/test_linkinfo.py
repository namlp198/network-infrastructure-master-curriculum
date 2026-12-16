"""Đặc tả nghiệm thu LAB-01-01. Bạn viết linkinfo.py trong cùng thư mục.

Chạy: python3 -m unittest -v test_linkinfo
parse_ethtool(text) -> dict: speed_mbps (int|None), duplex ("full"|"half"|None),
                             autoneg (bool|None), link (bool|None)
diagnose(a, b, expected_mbps) -> list[str], mỗi mục bắt đầu bằng một mã:
  link-down, speed, duplex-half, duplex-mismatch, autoneg-mismatch
Nếu một đầu link-down thì chỉ báo link-down.
"""
import unittest

import linkinfo as li

GOOD = """Settings for eth0:
\tSupported ports: [ TP ]
\tSpeed: 1000Mb/s
\tDuplex: Full
\tAuto-negotiation: on
\tLink detected: yes
"""
FORCED = GOOD.replace("1000Mb/s", "100Mb/s").replace("negotiation: on", "negotiation: off")
HALF = GOOD.replace("1000Mb/s", "100Mb/s").replace("Full", "Half")
DOWN = "Settings for eth0:\n\tSpeed: Unknown!\n\tDuplex: Unknown! (255)\n\tLink detected: no\n"


def codes(problems):
    return sorted(p.split(":")[0] for p in problems)


class LinkInfo(unittest.TestCase):
    def test_parse(self):
        self.assertEqual(li.parse_ethtool(GOOD),
                         {"speed_mbps": 1000, "duplex": "full", "autoneg": True, "link": True})

    def test_parse_unknown(self):
        self.assertEqual(li.parse_ethtool(DOWN),
                         {"speed_mbps": None, "duplex": None, "autoneg": None, "link": False})

    def test_healthy(self):
        a = li.parse_ethtool(GOOD)
        self.assertEqual(li.diagnose(a, a, 1000), [])

    def test_duplex_mismatch(self):
        got = codes(li.diagnose(li.parse_ethtool(FORCED), li.parse_ethtool(HALF), 1000))
        self.assertEqual(got, ["autoneg-mismatch", "duplex-half", "duplex-mismatch", "speed"])

    def test_down_only(self):
        self.assertEqual(codes(li.diagnose(li.parse_ethtool(GOOD), li.parse_ethtool(DOWN), 1000)),
                         ["link-down"])


if __name__ == "__main__":
    unittest.main()
