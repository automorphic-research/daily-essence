"""Offline, synthetic Daily Essence pilot. No network or model required."""
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path


def instant(value):
    if not isinstance(value, str) or "T" not in value:
        raise ValueError("Missing timestamp")
    stamp = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if stamp.utcoffset() is None:
        raise ValueError("Missing offset")
    return stamp.astimezone(timezone.utc)


def fingerprint(value):
    raw = json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)
    return hashlib.sha256(raw.encode()).hexdigest()


def check(card, deadline):
    for k in "author reviewer fact limit test baseline locator source".split():
        if not isinstance(card.get(k), str) or not card[k].strip():
            raise ValueError("Missing " + k)
    if card["author"].strip().casefold() == card["reviewer"].strip().casefold():
        raise ValueError("Self review")
    if not card["source"].startswith("fixture://") or card["section"] not in ("paper","event","watch"):
        raise ValueError("Bad fixture")
    released, seen, reviewed, due = (instant(card[k]) for k in ("published","seen","reviewed","due"))
    if not max(released, seen) <= reviewed <= deadline:
        raise ValueError("Not reviewed by cutoff")
    if due <= reviewed:
        raise ValueError("Invalid review horizon")


def build(records, cutoff):
    deadline = instant(cutoff)
    selected, seen, held = {}, set(), []
    for card in records:
        key = card["id"], card["version"]
        if not isinstance(key[0], str) or not key[0].strip() or type(key[1]) != int or key[1] < 1:
            raise ValueError("Invalid identity")
        if key in seen or "hash" in card:
            raise ValueError("Conflicting input")
        seen.add(key)
        try:
            check(card, deadline)
        except (KeyError, ValueError) as err:
            held.append([*key, str(err)])
            continue
        if key[0] not in selected or selected[key[0]]["version"] < key[1]:
            selected[key[0]] = dict(card, hash=fingerprint(card))
    cards = []
    for section, cap in [("paper",3),("event",1),("watch",1)]:
        pool = [selected[k] for k in sorted(selected) if selected[k]["section"] == section]
        cards.extend(pool[:cap])
        held.extend([c["id"], c["version"], "Section full"] for c in pool[cap:])
    return dict(cutoff=deadline.isoformat(), cards=cards, held=sorted(held))


def write_once(path, text):
    try:
        with path.open("x", encoding="utf-8", newline="\n") as stream:
            stream.write(text)
    except FileExistsError:
        if path.read_text(encoding="utf-8") != text:
            raise


def close_case(card, observed, outcome, source, folder):
    payload = dict(card)
    expected = payload.pop("hash")
    if fingerprint(payload) != expected or instant(observed) < instant(card["due"]):
        raise ValueError("Edited or immature case")
    if outcome not in ("supported","refuted","unknown") or not source.startswith("fixture://"):
        raise ValueError("Invalid outcome")
    result = dict(card_hash=expected, observed=observed, outcome=outcome, source=source)
    key = fingerprint([card["id"], card["version"]])
    write_once(folder / (key + ".json"), json.dumps(result, sort_keys=True))


def render(issue):
    lines = ["# Daily Essence · Synthetic pilot", "", "Fictional examples only.",
             "", "Cutoff " + issue["cutoff"]]
    for card in issue["cards"]:
        lines.extend(["", "## {section} / {id} · v{version}".format(**card), "",
                      card["fact"], "", "Limit — " + card["limit"], "",
                      "Baseline — " + card["baseline"], "", "Test — " + card["test"],
                      "", "Review due — " + card["due"], "",
                      "Fixture — " + card["source"] + " · " + card["locator"]])
    if not issue["cards"]:
        lines.append("No eligible records.")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("file", type=Path)
    cli.add_argument("cutoff")
    cli.add_argument("out", type=Path)
    args = cli.parse_args()
    issue = build(json.loads(args.file.read_text(encoding="utf-8")), args.cutoff)
    args.out.mkdir(parents=True, exist_ok=True)
    write_once(args.out / "audit.json", json.dumps(issue, indent=2))
    write_once(args.out / "issue.md", render(issue))
    print(len(issue["cards"]), "selected,", len(issue["held"]), "held")
