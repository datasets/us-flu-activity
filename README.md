How bad is this flu season compared with the last thirty? This dataset gives the share of doctor visits for influenza-like illness in the US every week since October 1997, nationally and for the ten HHS regions, as CDC reports it from its outpatient surveillance network, and each season's peak. It is updated weekly.

## What stands out

- **The last two winters had the highest peaks on record.** Flu-like illness reached 8.3% of outpatient visits in the week of 21 December 2025, and 7.8% in the week of 2 February 2025. Both are above the 2009 swine flu pandemic's peak of 7.7%, the highest before them.
- **This season started high.** In the week of 6 December 2026 the share was 4.5%, the third highest for that week of the year since 1997, after 2022 (6.9%) and 2003 (5.4%).
- **Outside winter the share sits near 1%.** In late summer about 1 visit in 100 is for flu-like illness.

## Data

- `data/seasons.csv`: each season's national peak (the highest weekly share) and the week it came.
- `data/weekly.csv`: every week since the 1997-98 season, nationally and for each HHS region: the weighted and unweighted share of visits for influenza-like illness, the number of such visits, all visits and the number of reporting providers.

A flu season runs from MMWR week 40 (early October) to week 39 of the next year; weeks start on Sunday.

## Method and caveats

Influenza-like illness means a fever with a cough or sore throat, as recorded by about 3,000 to 4,000 outpatient providers in ILINet. It is a measure of symptoms, not of confirmed flu: COVID-19, RSV and other viruses cause the same symptoms and count too, which matters for comparing recent seasons with those before 2020. The weighted share, CDC's headline measure, weights each state by its population. The network has grown from about 200 providers in 1997 to about 4,000, and until the 2002-03 season reported only from October to May. Recent weeks are revised as late reports come in; `release_date` says which CDC release each value comes from.

## Source and licence

CDC, [U.S. Outpatient Influenza-like Illness Surveillance Network (ILINet)](https://www.cdc.gov/fluview/), as published each week in FluView, taken from the [Delphi Epidata API](https://cmu-delphi.github.io/delphi-epidata/api/fluview.html) at Carnegie Mellon University, which stores each CDC release (CDC's own download tool cannot be used by scripts). Retrieved 19 December 2026 and archived in `archive/`. CDC surveillance data are a work of the US federal government, in the public domain in the United States (17 U.S.C. 105).

## Upkeep

Living, updated weekly. CDC publishes FluView on Fridays; a GitHub Action (`.github/workflows/update.yml`) re-downloads the series every Saturday (`scripts/fetch.sh`), rebuilds the CSVs (`scripts/build.py`) and commits them when they change, after a data check.
