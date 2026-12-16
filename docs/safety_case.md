# Clinical safety case summary: Closing the health check gap
Portfolio exercise modelled on DCB0129. Not reviewed by a Clinical Safety Officer.

## 1. What the system is
A forecast of each ICB's year-end learning disability health check coverage, with an uncertainty band. A FHIR client that lists patients with a SNOMED-coded learning disability who have no reasonable adjustment recorded.

## 2. Intended use
The forecast is for ICB commissioners and analysts, to decide where to focus effort before year-end (population-level planning). The FHIR client is for practice staff or learning disability liaison nurses, as a prompt to review a patient's record; it suggests a review and does not make a decision.

## 3. Not intended for
- Judging or ranking individual GP practices or staff.
- Deciding whether a person needs a reasonable adjustment; that is for the person, their carers and their clinician.
- Use with real patient data in its current form.

## 4. Hazards and residual risk
See hazard_log.md. Three hazards identified: H1 (forecast false reassurance), H2 (FHIR client misses patients), H3 (patient data exposure, information governance). With controls built, H3 would be acceptable (3); H1 and H2 would remain at 8, in the "reduce" band.

## 5. Conclusion
Not safe to deploy. The controls in the hazard log are designed but not yet built: the FHIR client must search the full SNOMED hierarchy and be tested against it (H2), the gap report must output pseudonymised IDs instead of names (H3), and the forecast needs more than one year of history before its band can be relied on (H1). Until then, it is a demonstration on synthetic data only.