# Data source

## Source
- USAspending.gov, Award Data Archive: https://www.usaspending.gov/download_center/award_data_archive
- New Full + Delta files published by the 15th of each month
- Licence: US federal data, publicly available for free. Raw files are NOT
  committed to this repo; only code and derived results are published.

## Slice (first load)
- Agency: Department of the Interior (agency code 014)
- Fiscal year: FY2025 (Oct 2024 - Sep 2025), a closed year with stable totals
- Award type: Contracts

## Snapshot 2026-11-06 (downloaded 2026-12-08)
| File | Zip size (bytes) | CSV inside | CSV size (bytes) |
|---|---|---|---|
| FY2025_014_Contracts_Full_20261106.zip | 15,950,031 | FY2025_014_Contracts_Full_20261107_1.csv | 96,426,889 |
| FY(All)_014_Contracts_Delta_20261106.zip | 3,407,456 | FY(All)_014_Contracts_Delta_20261106_1.csv | 23,348,824 |

SHA-256 checksums are stored next to the zips in data/raw/2026-11-06/SHA256SUMS.txt.
Raw zips are read-only.

## Findings
- Delta files contain `correction_delete_ind`: C = modified, D = deleted, blank = added
- Delta files are per agency and cover ALL fiscal years: the pipeline must filter to the slice
- The archive keeps only the latest release, so the pipeline keeps its own dated snapshots
- Files are split into parts (`_1.csv`); bronze must read all parts
- The zip name date (20261106) and the inner Full CSV date (20261107) differ:
  record both, and never rely on file names for logic

## Folder layout (local, not in git)
- data/raw/<as-of date>/: original zips (read-only) + checksums
- data/landing/<as-of date>/: extracted CSVs

## Open items
- [ ] Answer-key totals from USAspending for the same filters
- [ ] Download the next monthly release (after 15 Dec) as snapshot 2