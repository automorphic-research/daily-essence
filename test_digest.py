import json
import unittest
from pathlib import Path
from digest import build, close_case, write_once
from tempfile import TemporaryDirectory

DATA = json.loads(Path("examples/cards.json").read_text())
T = "2026-12-14T12:00:00Z"


class DigestTest(unittest.TestCase):
    def test_cutoff(self):
        first = build(DATA, T)
        self.assertEqual(first["cards"][0]["version"], 1)
        self.assertEqual(build(DATA[::-1], T), first)
        self.assertEqual(build(DATA, "2026-12-14T07:00:00-05:00")["cards"], first["cards"])
        self.assertEqual(build(DATA, "2026-12-15T12:00:00Z")["cards"][0]["version"], 2)

    def test_hold(self):
        for field, value in [("reviewer","Writer"), ("seen","2026-12-14"),
                             ("published","2026-12-14T09:00:00"), ("locator"," "),
                             ("source",""), ("test",None), ("reviewed","2026-12-15T11:00:00Z")]:
            self.assertEqual(build([{**DATA[0],field:value}],T)["cards"], [])

    def test_conflicts(self):
        with self.assertRaises(ValueError):
            build(DATA + [DATA[0]], T)
        with TemporaryDirectory() as d:
            f = Path(d)/"issue.md"
            write_once(f, "one")
            write_once(f, "one")
            with self.assertRaises(FileExistsError):
                write_once(f, "two")
            self.assertEqual(f.read_text(), "one")

    def test_maturity(self):
        card = build(DATA,T)["cards"][0]
        with TemporaryDirectory() as d:
            p = Path(d)
            with self.assertRaises(ValueError):
                close_case(card, T, "unknown", "fixture://result", p)
            close_case(card, card["due"], "unknown", "fixture://result", p)
            with self.assertRaises(FileExistsError):
                close_case(card, card["due"], "supported", "fixture://new", p)
            with self.assertRaises(ValueError):
                close_case({**card,"fact":"edited"},card["due"],"unknown","fixture://result",p)
