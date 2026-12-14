# Daily Essence · 每日精华

A local research digest with a history. Every card has a source, a baseline, a way to challenge the claim and a date to revisit it.

**Offline prototype. All examples are fictional.** Python 3.10+, standard library only.

```sh
python -B -m unittest -v
python -B digest.py examples/cards.json 2026-12-14T12:00:00Z sample/day1
python -B digest.py examples/cards.json 2026-12-15T12:00:00Z sample/day2
```

Compare [day one](sample/day1/issue.md) with [day two](sample/day2/issue.md). The revised paper was published at 11:59 UTC but first observed at 12:01. At noon the original version remains the latest eligible record. The audit sidecar includes held identifiers and is intended for internal review only.

## Editing contract

Use examples/cards.json as the template. Stable id and positive version identify one immutable observation. Timestamps require offsets. The review must follow both publication and observation. Distinct author and reviewer labels are required. Supply an explicit fact, limitation, locator, baseline, test and future review deadline. Submit all revisions together. Within each section, eligible records are ordered by id for deterministic examples. Caps are three papers, one event and one watch item. No filler.

Use close_case in digest.py with an exported card, observed timestamp, supported/refuted/unknown verdict, fixture source and a single shared outcomes directory. A change needs a new version. Retain the original audit files and use a new directory for each corrected edition.

This pilot accepts fixture references only. It does not authenticate identities, establish source truth, detect a maliciously recomputed hash, or provide an atomic multi-user store. Review licensing, source verification and reader-facing corrections before live use. No mailing list, billing or recommendations.

Code and synthetic fixtures are MIT licensed. No third-party content is included.
