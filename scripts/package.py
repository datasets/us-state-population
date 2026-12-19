"""Write datapackage.json (metadata only; data comes from scripts/build.py)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
F = lambda name, type_, desc, **kw: {"name": name, "type": type_, "description": desc, **kw}
PAGE = "https://www.census.gov/data/tables/time-series/demo/popest/2020s-state-total.html"
FILE = "https://www2.census.gov/programs-surveys/popest/datasets/2020-2026/state/totals/NST-EST2026-ALLDATA.csv"
N = lambda name, desc: F(name, "integer", desc)
pkg = {
    "name": "us-state-population",
    "title": "US State Population and Components of Change since 2020",
    "description": "Net international migration to the United States turned negative in the year to July 2026, at about minus 28,000 after 2.7 million two years earlier, so the population grew by only about 510,000, the least in any year since the 2020 Census. Texas added the most people; 17 states and the District of Columbia shrank. Population on 1 July each year since 2020 and its components (births, deaths, international and domestic migration) for the US, its regions and divisions, every state, DC and Puerto Rico, from the Census Bureau's Vintage 2026 estimates.",
    "status": "structured",
    "version": "2026.12.0",
    "keywords": [
        "US state population 2026", "Census population estimates Vintage 2026", "US population growth", "net international migration US",
        "domestic migration by state", "states losing population", "births and deaths by state", "Texas population growth",
        "California population decline", "components of population change", "US population July 2026", "state population estimates",
    ],
    "licenses": [{"name": "other-pd", "title": "US Government work (US Census Bureau), public domain in the US. Cite: US Census Bureau, Vintage 2026 Population Estimates.",
                  "path": "https://www.census.gov/about/policies/citation.html"}],
    "sources": [{"title": "US Census Bureau, State Population Totals and Components of Change: 2020-2026 (Vintage 2026, released 17 December 2026)", "path": PAGE}],
    "upkeep": {"mode": "frozen", "snapshot": "2026-12-19", "upstreamVersion": "Vintage 2026", "url": FILE,
               "sha256": "cacbfeec147ad84e830597f231ded7dfce786e671deb5fa7372be3463ab08aec"},
    "resources": [
        {"path": "data/us-state-population.csv", "name": "population", "title": "Population and components of change, US, regions, divisions, states and Puerto Rico, 2020-2026",
         "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": [
             F("year", "integer", "Population on 1 July of this year; changes and components cover the 12 months to 1 July (2020: 1 April to 1 July 2020 only)."),
             F("area", "string", "United States, a census region or division, a state, the District of Columbia, or Puerto Rico."),
             F("area_type", "string", "nation, region, division, state (the 50 states and DC) or territory (Puerto Rico, not in the US totals).",
               constraints={"enum": ["nation", "region", "division", "state", "territory"]}),
             F("fips", "string", "Two-digit state FIPS code (blank for the US, regions and divisions)."),
             N("population", "Resident population on 1 July."),
             N("change", "Change in population over the period (natural change plus net migration plus residual)."),
             N("births", "Births."), N("deaths", "Deaths."), N("natural_change", "Births minus deaths."),
             N("international_migration", "Net international migration (people arriving from abroad minus people leaving)."),
             N("domestic_migration", "Net movement from or to other states (zero for the US as a whole)."),
             N("net_migration", "International plus domestic migration."),
             N("residual", "Change the Census Bureau cannot assign to a component."),
         ], "primaryKey": ["year", "area"]}},
    ],
    "views": [{
        "name": "international-migration",
        "title": "Net international migration to the US turned negative in the year to July 2026, after 2.7 million two years earlier",
        "description": "Net international migration to the United States in each year to 1 July, 2021 to 2026, Census Bureau Vintage 2026 estimates. 2026: about -28,000, too small to see at this scale.",
        "resourceName": "population",
        "specType": "plot",
        "spec": {
            "height": 300, "marginLeft": 60,
            "x": {"type": "band", "tickFormat": "d", "label": "Year to 1 July"},
            "y": {"grid": True, "label": "Net international migration (people)"},
            "marks": [
                {"type": "barY", "x": "year", "y": "international_migration", "fill": "#4f46e5",
                 "filter": [{"field": "area", "eq": "United States"}, {"field": "year", "gte": 2021}]},
                {"type": "ruleY", "staticData": [{"y": 0}], "y": "y", "stroke": "#111827"},
            ],
        },
    }],
}
(ROOT / "datapackage.json").write_text(json.dumps(pkg, indent=2, ensure_ascii=False) + "\n")
