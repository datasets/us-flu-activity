# Fact check

Reviewer: fresh Claude Opus subagent (Codex out of quota), 19 December 2026, independent of the wrangler, given the package, the archived source and CDC's documentation.

Checked: all 15,719 rows against the archived data; MMWR week dates (including 53-week years) and season assignment; season peaks; every README and chart number; headline values against CDC's own current FluView download (all match).

Verdict: PASS WITH FIXES. Fixed: the source is now CDC's own FluView download (the reviewer showed it works from scripts; it also carries CDC's latest revisions) instead of the Delphi mirror; the 2021-22 definition change, the higher background since 2020 and network changes are explained, and "highest" is qualified to CDC's series since 1997; the late-summer level is split before and after 2020; the 100°F threshold added; peaks are compared on unrounded values; the chart no longer filters on a boolean.
