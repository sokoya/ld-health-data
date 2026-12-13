# Closing the health check gap

People with a learning disability die on average much younger than the general population, often from avoidable causes. GP practices in England offer everyone aged 14 and over on the learning disability register an annual health check, but coverage varies widely between areas.

**Question:** which Integrated Care Boards (ICBs) are falling behind on learning disability health checks, and why?

## Status

| Stage | Status |
|---|---|
| 1. Load, clean and first look by ICB | Done (September 2026 data) |
| 2. Analysis notebook: what drives the variation | In progress |
| 3. Year-end coverage forecast | Planned |
| 4. FHIR demo with synthetic patients | Planned |
| 5. Clinical safety hazard log (DCB0129-style) | Planned |

## First finding (April to September 2026)

![Health check coverage by ICB](output/icb_coverage_202609.png)

- England coverage so far this financial year: **31.2%** of the 14+ register.
- ICBs range from **23.7% (Essex) to 37.7% (West Yorkshire)**, a 14-point gap.
- 14 to 17 year olds lag adults in nearly every ICB.

Counts are cumulative from April, so this is a mid-year position, not a year-end result. Compare it with September of a previous year, not with March.

## Data

Published, aggregate NHS England data only. No patient-level records.

- [Learning Disabilities Health Check Scheme](https://digital.nhs.uk/data-and-information/publications/statistical/learning-disabilities-health-check-scheme), monthly CSVs, practice level.

The raw CSVs are not stored in this repo. Download them into `data/` and run:

```bash
pip install -r requirements.txt
python load_clean_ldhc.py data/*.csv
```

Outputs go to `output/`.

## Method

1. Decode indicator codes into register counts (denominator) and completed checks (numerator).
2. Reshape from long format (one value per row) to one row per practice per month.
3. Sum numerators and denominators to ICB level, then divide. Practice percentages are never averaged, because small practices would distort the result.
4. Rank ICBs against the England figure.

## Limitations

See [`output/known_issues.md`](output/known_issues.md). The main ones:

- Indicator codes LDHCMI034/035 are read as checks for ages 14 to 17 and 18+. LDHCMI036/037 are not used until confirmed against the NHS England data dictionary.
- Practices that did not submit are missing from both numerator and denominator.
- Checks done at a PCN hub and recorded outside the practice are not counted.
- ICB boundaries changed on 1 April 2026, so this data does not line up directly with earlier years at ICB level.

## FHIR demo: reasonable adjustment gaps

This client reads synthetic FHIR records for 20 patients, finds the 9 with a SNOMED-coded learning disability (110359009), and lists the 6 who have no reasonable adjustment recorded. Without that record, other clinicians can't see that someone needs, for example, a longer appointment or easy read letters, so the person risks care that doesn't meet their needs.

Synthetic data only. Run: `python fhir/make_synthetic_patients.py` then `python fhir/ra_flag_client.py`


## Year-end coverage forecast (March 2027)

**Method.** A deliberately simple baseline. Last year, England coverage rose from 31.3% (September 2025) to 79.8% (March 2026), a ratio of 2.55. Each ICB's September 2026 coverage is multiplied by that ratio to forecast March 2027. The band uses the 10th and 90th percentile of the same ratio calculated for each of the 30 ICBs whose code did not change in April 2026 (2.37 to 2.83).

**What it shows.**
Model Answers
England is forecast to reach about 79.4% by March 2027 (band 73.9–88.0%), in line with last year's 79.8%, because September coverage is identical to last year (31.2% vs 31.3%) and most checks happen between January and March. Essex is the clearest risk at about 60.4%: even the top of its band (67.0%) is well below England, so it is unlikely to catch up without extra action, and Shropshire (62.3%) is close behind. The band reflects how much ICBs differed last year, not year-to-year uncertainty, so it should guide where to look rather than be treated as a precise prediction. Humber and Northyorkshire, Cornwall, Cheshire looks to be on the accurate projection.

**Limitations.**
- One year of history only. The band shows variation *between* ICBs, not year-to-year uncertainty, so it is not a confidence interval.
- Essex and the other 5 ICBs created in April 2026 have no history under their new codes; their forecast uses the England ratio.
- Assumes 2026-27 follows last year's seasonal shape, including the January–March surge.

Run: `python forecast_ldhc.py` (needs the Sep 2025, Mar 2026 and Sep 2026 CSVs).
Output: `output/icb_forecast_mar2027.csv`, `output/icb_forecast_mar2027.png`

## Author

Philip, MSc Data Science and AI (University of Hull).
