# Hazard log: Closing the health check gap
Portfolio exercise modelled on DCB0129. Not reviewed by a Clinical Safety Officer (CSO).

Severity: 1 Minor, 2 Significant, 3 Considerable, 4 Major, 5 Catastrophic

Likelihood: 1 Very low, 2 Low, 3 Medium, 4 High, 5 Very high

Risk = Severity x Likelihood (1-25). Accept if 1-6; reduce if 8-12; unacceptable if 15+.


| ID | Hazard                                           | Cause | Possible harm | Severity | Likelihood | Risk | Controls | Residual risk |
|----|--------------------------------------------------|-------|----------|------------|------|----------|---------------|

| H1 | Forecast shows an ICB as on track when it is not | One year of history; assumes last year's Jan-Mar surge repeats | ICB relaxes its push; fewer health checks; health problems missed | 4 | 3 | 12 | Band shown on every chart; README says the band is not a confidence interval; re-run monthly as new data arrives | 4 x 2 = 8 |

| H2 | FHIR client misses a patient with a learning disability | Client matches only SNOMED 110359009; patients coded with descendant or related LD codes are not found | Patient left off the work list; adjustments never recorded; health check fails or is not attended | 4 | 3 | 12 | Search the full SNOMED hierarchy (<<110359009); test patient coded with a child concept; README lists the codes covered | 4 x 2 = 8 |


| H3 | Gap report exposes patient-identifiable data (information governance; cross-ref UK GDPR / DSPT) | Report is written as a plain CSV containing names, age and gender | File is shared, copied or committed; a person's learning disability is disclosed, causing distress or discrimination | 3 | 3 | 9 | Output pseudonymised patient IDs only (no names); report path in .gitignore; role-based access in any real deployment | 3 x 1 = 3 |


All patient data in this project is synthetic. fhir/ra_gap_report.csv contains made-up names only.