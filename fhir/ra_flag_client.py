"""
FHIR client: find people with a learning disability who have NO reasonable
adjustment recorded.

Reads a FHIR R4 Bundle (by default the synthetic one from make_synthetic_patients.py).
A real NHS system would fetch the same resources from a FHIR server

(GET /Patient, GET /Condition?code=..., GET /Flag?status=active); the logic is the same.

Usage:
    python fhir/ra_flag_client.py [path/to/bundle.json]
"""
import csv
import json
import sys
from datetime import date

LD_SNOMED = "110359009"  # Intellectual disability (disorder)


def load_resources(path):
    with open(path) as f:
        bundle = json.load(f)
    out = {}
    for entry in bundle.get("entry", []):
        r = entry["resource"]
        out.setdefault(r["resourceType"], []).append(r)
    return out


def patient_id(reference):
    # "Patient/synth-001" -> "synth-001"
    return reference.split("/", 1)[1]


def has_code(resource, system, code):
    return any(c.get("system") == system and c.get("code") == code
               for c in resource.get("code", {}).get("coding", []))


def is_active(condition):
    codings = condition.get("clinicalStatus", {}).get("coding", [])
    return any(c.get("code") == "active" for c in codings)


def age(birth_date):
    born = date.fromisoformat(birth_date)
    today = date.today()
    return today.year - born.year - ((today.month, today.day) < (born.month, born.day))


def main(path):
    res = load_resources(path)
    patients = {p["id"]: p for p in res.get("Patient", [])}

    ld = {
        patient_id(c["subject"]["reference"])
          for c in res.get("Condition", [])
          if is_active(c) and has_code(c, "http://snomed.info/sct", LD_SNOMED)
        }

    flagged = {patient_id(f["subject"]["reference"])
               for f in res.get("Flag", []) if f.get("status") == "active"}

    missing = sorted(ld - flagged)

    print(f"Patients: {len(patients)}")
    print(f"With a learning disability (SNOMED {LD_SNOMED}): {len(ld)}")
    print(f"  ...with a reasonable adjustment recorded: {len(ld & flagged)}")
    print(f"  ...with NO adjustment recorded: {len(missing)}")
    print()

    rows = []
    for pid in missing:
        p = patients[pid]
        n = p["name"][0]
        rows.append({
            "patient_id": pid,
            "name": " ".join(n.get("given", []) + [n.get("family", "")]),
            "age": age(p["birthDate"]),
            "gender": p.get("gender", ""),
            "action": "Review: record reasonable adjustments",
        })
        print(f"{pid}  {rows[-1]['name']:<16} age {rows[-1]['age']:>2}  -> review")

    out = "fhir/ra_gap_report.csv"
    with open(out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["patient_id", "name", "age", "gender", "action"])
        w.writeheader()
        w.writerows(rows)
    print(f"\nWrote {out}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "fhir/synthetic_bundle.json")
