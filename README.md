A baby born in the Community of Madrid in 2024 could expect to live 85.7 years, the highest of any region in Europe, and nearly 12 years longer than a baby born in north-west Bulgaria (Severozapaden, 73.9 years). This dataset gives life expectancy at birth for everyone, for men and for women, in the NUTS 2 regions of the EU and EFTA countries, the UK (to 2018) and some candidate countries, and for their countries and larger (NUTS 1) regions, each year since 1990 where Eurostat has figures.

## What stands out

- **The top regions are in Spain, Switzerland, Sweden and northern Italy**: after Madrid come Ticino (85.2 years), Stockholm, Trento and Bolzano (85.0 each). The bottom ones are in Bulgaria, Hungary, Serbia and the French overseas department of Mayotte.
- **Women outlive men everywhere, but by very different margins**: by 9.8 years in Latvia and 2.3 years in the Dutch province of Noord-Brabant.
- **By country, Switzerland and Liechtenstein (84.2 years) and Spain (84.0) lead**; Bulgaria (75.8) is lowest of the 35 countries with 2024 figures.

## Data

- `data/eu-regional-life-expectancy.csv`: one row per area and year: life expectancy at birth in years for everyone, men and women, with Eurostat's flags for breaks in series, estimates and provisional figures. Each row says whether the area is a country, a NUTS 1 region or a NUTS 2 region.

NUTS regions are the EU's standard statistical regions; NUTS 2 regions generally have between 800,000 and 3 million people. Coverage grows over time: about 130 NUTS 2 regions have figures for 1990 and about 270 for 2024. UK regions stop in 2018 and use the NUTS 2021 boundaries; Turkish regions are included for the years Eurostat has them, to 2023, so they are not in the 2024 comparisons.

## Source and licence

Eurostat, [Life expectancy by age, sex and NUTS 2 region](https://ec.europa.eu/eurostat/databrowser/view/demo_r_mlifexp/default/table) (demo_r_mlifexp), life expectancy at birth (age less than 1 year), data updated 10 December 2026. Eurostat data are licensed under [Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/). Source: Eurostat.

## Upkeep

Updated annually. Eurostat adds a year of regional figures each year; a GitHub Actions job checks monthly, rebuilds the file from Eurostat's API with `python3 scripts/build.py` (standard library only), runs a data check (no empty, shrunken or reshaped file) and commits to the main branch if it passes. The figures quoted above are for 2024.
