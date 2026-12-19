# Fact check: us-state-population

Claims to check: the README lede, "What stands out" and caveats, the `description` and the view.

Rebuild from the archive: `python3 scripts/build.py && git diff --stat data/` (must be unchanged). The build checks, for every area and year, that population change = this year minus last year, change = natural change + net migration + residual, natural change = births - deaths, and that the 50 states plus DC add up to the US.

Independent checks against `archive/NST-EST2026-ALLDATA.csv` (United States row): INTERNATIONALMIG2026 -28,344, 2024 2,734,459; NPOPCHG_2026 507,881 (2021 522,046: 2026 is the smallest full-year rise since the 2020 Census); POPESTIMATE2026 342,294,771; NATURALCHG2026 536,225. States (SUMLEV 040, excluding Puerto Rico) with NPOPCHG_2026 < 0: 17 plus DC; 2024: Hawaii, Vermont, West Virginia. NPOPCHG_2026 Texas 188,429, North Carolina 95,398, Florida 78,530; fastest growth Idaho 1.40%. DOMESTICMIG2026 North Carolina 79,085, Texas 63,990, Florida 63,565, South Carolina 63,420, California -178,820, New York -110,288. NATURALCHG2026 < 0 in 13 states incl. Florida and Pennsylvania (Puerto Rico too, not counted).

Claims not in the data: release date 17 December 2026 (Census page); licence (US Government work).
