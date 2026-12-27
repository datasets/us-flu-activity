How bad is this flu season compared with the last 29? This dataset gives the share of doctor visits for influenza-like illness in the US every week since October 1997, nationally and for the ten HHS regions, as CDC reports it from its outpatient surveillance network, and each season's peak. It is updated weekly.

## What stands out

- **The last two winters had the highest peaks in CDC's series since 1997.** Flu-like illness reached 8.3% of outpatient visits in the week of 21 December 2025, and 7.8% in the week of 2 February 2025. Both are above the 2009 swine flu pandemic's peak of 7.7%, the highest before them, though the margin is small and the measure has changed (see Method).
- **This season started high.** In the week of 6 December 2026 the share was 4.5%, the third highest for that week of the year since 1997, after 2022 (6.9%) and 2003 (5.4%).
- **The summer floor is higher than before 2020, but coming down.** In late summer (weeks 31 to 35) the share averaged under 1% every year from 2003 to 2019, except in the 2009 pandemic (about 2%). It averaged 2.1% in 2021 and had come down to 1.2% by 2026.

## Data

- `data/seasons.csv`: each season's national peak (the highest weekly share) and the week it came.
- `data/weekly.csv`: every week since the 1997-98 season, nationally and for each HHS region: the weighted and unweighted share of visits for influenza-like illness, the number of such visits, all visits and the number of reporting providers.

A flu season runs from MMWR week 40 (early October) to week 39 of the next year; weeks start on Sunday.

## Method and caveats

Influenza-like illness means a fever of 100°F (37.8°C) or more with a cough or sore throat, as recorded by about 4,000 outpatient providers in ILINet. It is a measure of symptoms, not of confirmed flu: RSV, COVID-19 and other viruses cause the same symptoms. Until the 2020-21 season CDC counted only illness without a known cause other than influenza; since 2021-22 diagnosed COVID-19 and other known causes count too. That change, the higher background level since 2020 and a network that now includes more emergency and urgent-care sites all push recent seasons up, so "highest since 1997" partly reflects how the measure has changed. The weighted share, CDC's headline measure, weights each state by its population. The network has grown from about 200 providers in 1997 to about 4,000, and until the 2002-03 season reported only from October to May. CDC revises recent weeks as late reports come in, and occasionally older ones.

## Source and licence

CDC, [U.S. Outpatient Influenza-like Illness Surveillance Network (ILINet)](https://www.cdc.gov/fluview/), downloaded from CDC's [FluView Interactive](https://gis.cdc.gov/grasp/fluview/fluportaldashboard.html) service. Retrieved 19 December 2026 and archived in `archive/`. CDC surveillance data are a work of the US federal government, in the public domain in the United States (17 U.S.C. 105).

## Upkeep

Living, updated weekly. CDC publishes FluView on Fridays; a GitHub Action (`.github/workflows/update.yml`) re-downloads the series every Saturday (`scripts/fetch.sh`), rebuilds the CSVs (`scripts/build.py`) and commits them when they change, after a data check.
