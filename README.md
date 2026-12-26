Net international migration to the United States turned negative in the year to July 2026: about 28,000 more people left than arrived, after a net 2.7 million arrivals in the year to July 2024. With births still outnumbering deaths by about 540,000, the population grew by only about 510,000 to 342.3 million, the smallest rise in any year since the 2020 Census. This dataset has the population on 1 July each year since 2020 and its components of change for the US, its regions and divisions, every state, DC and Puerto Rico, from the Census Bureau's Vintage 2026 estimates, released on 17 December 2026.

## What stands out

- **17 states and DC shrank.** Among them California, New York, Illinois, Pennsylvania and New Jersey; in 2024 every state but Hawaii, Vermont and West Virginia grew.
- **Texas still adds the most.** It gained about 190,000 people, then North Carolina (95,000) and Florida (79,000). Idaho grew fastest, by 1.4%.
- **Americans keep moving south.** North Carolina gained about 79,000 people from other states, and Texas, Florida and South Carolina about 64,000 each; California lost about 180,000 and New York 110,000.
- **13 states had more deaths than births,** Florida and Pennsylvania among them.

## Stories from this data

- [Why does California have so many homeless people?](https://datahub.io/blog/homelessness-lost-ground): Drugs, say some.

## Data

- `data/us-state-population.csv`: one row per area and year, 2020-2026 (462 rows): population on 1 July, change over the year, births, deaths, natural change, international migration, domestic migration, net migration and the unassigned residual.

## Caveats

- **These are estimates, and each vintage revises every year since 2020.** This is Vintage 2026; next December's Vintage 2027 will replace these figures, so compare years within one vintage.
- **2020 covers only 1 April to 1 July 2020** (from the 2020 Census base); later years run from 1 July to 1 July.
- **Puerto Rico is included as a territory** but is not part of the US, regional or divisional totals.

## Source and licence

US Census Bureau, [State Population Totals and Components of Change: 2020-2026](https://www.census.gov/data/tables/time-series/demo/popest/2020s-state-total.html), file `NST-EST2026-ALLDATA.csv`, retrieved 19 December 2026 and archived in `archive/`.

US Government work, public domain in the US. Cite: US Census Bureau, Vintage 2026 Population Estimates.

Changes made here: the wide file (one column per measure and year) reshaped to one row per area and year; the rate columns and group-quarters estimates left out; "Region" dropped from region names; Puerto Rico marked as a territory.

## Upkeep

Frozen snapshot of Vintage 2026 (retrieved 19 December 2026; SHA-256 of the source file in `datapackage.json`). The Census Bureau publishes a new vintage each December that revises all years; to update, download the new `NST-EST<year>-ALLDATA.csv` into `archive/`, set `VINTAGE` in `scripts/build.py` and rebuild.
