# Daily Essence · 每日精华

## 002 · [9 月非农新增多少？三个答案都曾正确](issues/2026-12-15.md)
[Open Issue 002](https://automorphic-research.github.io/daily-essence/002.html) or inspect the [BLS release table](examples/payroll-vintages.csv). For September 2026, take the latest row published at or before 2026-11-06T13:30:00Z. Its 60,000 jobs clear a strict 50,000 cutoff (one match) and equal 60,000 (zero matches above it). Publication time does not establish receipt time.

The page uses units of 10,000 jobs (5 and 6). The CSV uses jobs. Across the three releases, only November 6 clears 50,000. None clears 60,000. A different selection from the same rows under these rules would contradict this result. The 50,000 threshold was chosen after the fact. The historical investment comparison cannot estimate payroll revision probabilities. No trading test was performed.

[Report a discrepancy for 002](https://github.com/automorphic-research/daily-essence/issues/new?template=vintage-check.yml)

## Read [009 · 账户涨了，交易帮了忙吗？](issues/2026-12-23.md)

[Read online](https://automorphic-research.github.io/daily-essence/009.html) · [Correct 009](https://github.com/automorphic-research/daily-essence/issues/new?template=reading-009.yml) · [RSS](https://automorphic-research.github.io/daily-essence/feed.xml)

## Archive

- [012 · 每日精華 · 2026-12-30](issues/2026-12-30.md) · [網頁版](https://automorphic-research.github.io/daily-essence/012.html)
- [011 · 每日精華 · 2026-12-28](issues/2026-12-28.md) · [網頁版](https://automorphic-research.github.io/daily-essence/011.html)
- [010 · 年化收益少了，夏普比率为什么反而更高？](issues/2026-12-24.md) · [网页版](https://automorphic-research.github.io/daily-essence/010.html) · [PDF](https://automorphic-research.github.io/daily-essence/010.pdf)
- [009 · 账户涨了，交易帮了忙吗？](issues/2026-12-23.md) · [网页版](https://automorphic-research.github.io/daily-essence/009.html) · [PDF](https://automorphic-research.github.io/daily-essence/009.pdf)
- [008 · 两次会议都出现了加息 25 个基点，哪次是委员会决定？](issues/2026-12-21.md) · [网页版](https://automorphic-research.github.io/daily-essence/008.html)
- [007 · 实际时薪环比涨了，同比为何还在跌？](issues/2026-12-20.md) · [网页版](https://automorphic-research.github.io/daily-essence/007.html)
- [006 · 汽油跌了 8.6%，为什么整体 CPI 只跌 0.1%？](issues/2026-12-19.md) · [网页版](https://automorphic-research.github.io/daily-essence/006.html)
- [005 · 非农少了六千，失业人数就多了六千吗？](issues/2026-12-18.md) · [网页版](https://automorphic-research.github.io/daily-essence/005.html)

[Issue 004 · November retail sales](https://automorphic-research.github.io/daily-essence/004.html) · [Source edition](issues/2026-12-17.md) · [Replay vintages with Macro Clock](https://github.com/automorphic-research/macro-clock-us)

![Can you tell which way sales moved?](cover.png)

[Try the confidence interval calculator](https://automorphic-research.github.io/daily-essence/003.html) · [Issue 003](issues/2026-12-16.md)

A local research digest with a history. Every card has a source, a baseline, a way to challenge the claim and a date to revisit it.

**Offline prototype.** Python 3.10+, standard library only. The digest uses synthetic data. A separate retrospective demonstrates how official release dates differ from meeting dates.

[Read Daily Essence online](https://automorphic-research.github.io/daily-essence/) · [Interactive FOMC timeline](https://automorphic-research.github.io/daily-essence/fomc.html) · [Automorphic Research](https://github.com/automorphic-research)

Related tools · [Check timestamp ambiguity](https://github.com/automorphic-research/pit-spine-us) · [Inspect comparative SEC filings](https://github.com/automorphic-research/accounting-revisions-us)

## Issue 001 · 加息在前，CPI 在后

[Read online](https://automorphic-research.github.io/daily-essence/001.html) · [Source edition](issues/2026-12-14.md) · December 14, 2026. A curated Chinese-language issue with primary sources, separate from the offline fixtures. Original issue text is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Third-party material is excluded.

## When could you cite the minutes?

Open [the interactive timeline](sample/fomc.html) locally in a browser. Select a publication time to reveal the sources available under a release-time-only rule. Rebuild with `python -B replay.py`. GitHub's file viewer displays the HTML source.

The [September decision](https://www.federalreserve.gov/newsevents/pressreleases/monetary20240918a.htm) and [minutes release](https://www.federalreserve.gov/newsevents/pressreleases/monetary20241009a.htm) came 21 days apart. The [November decision](https://www.federalreserve.gov/newsevents/pressreleases/monetary20241107a.htm) shows why the local UTC offset matters. The dates were checked against the release headers on 2026-12-14. This is a curated retrospective, not a contemporaneous issue. The HTML contains the entire timeline. Visibility controls are explanatory only. No historical arrival time or independent review is asserted.

## Synthetic pilot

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

Code and synthetic fixtures are MIT licensed. The retrospective contains original editorial notes and links. External documents remain subject to their respective terms.
