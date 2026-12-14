import unittest
from replay import load_events, visible, render
from digest import build


class ReleaseTest(unittest.TestCase):
    def test_boundaries(self):
        events = load_events()
        for at, n in [("2024-09-18T17:59:59Z", 0), ("2024-09-18T18:00:00Z", 1),
                      ("2024-10-09T17:59:59Z", 1), ("2024-10-09T18:00:00Z", 2),
                      ("2024-11-07T18:59:59Z", 2), ("2024-11-07T19:00:00Z", 3)]:
            self.assertEqual(len(visible(events, at)), n)
        with self.assertRaises(ValueError):
            visible(events, "2024-09-18")

    def test_separation(self):
        events = load_events()
        with self.assertRaises(KeyError):
            build(events, "2026-12-14T00:00:00Z")
        html = render(events)
        self.assertIn("回顧", html)
        self.assertEqual(html.count("<details"), 3)
        with self.assertRaises(ValueError):
            render([{**events[0], "url": "https://www.federalreserve.gov.fake/"}])
        self.assertNotIn("<script>", render([{**events[0], "fact": "<script>"}]))
