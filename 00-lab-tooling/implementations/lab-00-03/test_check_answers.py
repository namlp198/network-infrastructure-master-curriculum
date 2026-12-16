import unittest

import check_answers as c


class Grade(unittest.TestCase):
    def test_correct_answers_pass(self):
        a = dict(c.expected(), display_filters={q: "x" for q in c.QUESTIONS})
        self.assertEqual(c.grade(a), [])

    def test_wrong_and_missing(self):
        a = dict(c.expected(), display_filters={q: "x" for q in c.QUESTIONS})
        a["arp"] += 1
        a["display_filters"]["tcp_reset"] = ""
        self.assertEqual(len(c.grade(a)), 2)

    def test_every_question_has_frames(self):
        self.assertTrue(all(n > 0 for n in c.expected().values()))


if __name__ == "__main__":
    unittest.main()
