"""
Make a small set of SYNTHETIC patients as a FHIR R4 Bundle (JSON).
No real people. Fixed random seed, so every run gives the same patients.

Each patient may have:
  - a Condition: learning disability, SNOMED CT 110359009 "Intellectual disability (disorder)"
  - a Flag: a reasonable adjustment recorded (for example "needs longer appointment")
Some patients with a learning disability deliberately have NO flag: that is the gap
the client that would be fixed shortly.
"""
import json
import random
from datetime import date

random.seed(42)
N = 20

GIVEN = ["Amira", "Ben", "Chloe", "David", "Ella", "Femi", "Grace", "Harry", "Isla", "Jack"]
FAMILY = ["Ahmed", "Brown", "Clarke", "Davies", "Evans", "Green", "Hughes", "Khan", "Patel", "Taylor"]
ADJUSTMENTS = [
    "Longer appointment needed",
    "Easy read letters",
    "First or last appointment of the day",
    "Carer to attend appointments",
]


def birth_date():
    # Age 14 to 80, matching the health check register (14 and over)
    age = random.randint(14, 80)
    return date(date.today().year - age, random.randint(1, 12), random.randint(1, 28)).isoformat()


entries = []
for i in range(1, N + 1):
    pid = f"synth-{i:03d}"
    entries.append({"resource": {
        "resourceType": "Patient",
        "id": pid,
        "name": [{"use": "usual",
                  "given": [random.choice(GIVEN)],
                  "family": random.choice(FAMILY)}],
        "gender": random.choice(["female", "male"]),
        "birthDate": birth_date(),
    }})

    has_ld = random.random() < 0.5
    if has_ld:
        entries.append({"resource": {
            "resourceType": "Condition",
            "id": f"cond-{i:03d}",
            "subject": {"reference": f"Patient/{pid}"},
            "clinicalStatus": {"coding": [{
                "system": "http://terminology.hl7.org/CodeSystem/condition-clinical",
                "code": "active"}]},
            "code": {"coding": [{
                "system": "http://snomed.info/sct",
                "code": "110359009",
                "display": "Intellectual disability (disorder)"}]},
        }})
        # About 60% of people with a learning disability have an adjustment recorded
        if random.random() < 0.6:
            entries.append({"resource": {
                "resourceType": "Flag",
                "id": f"flag-{i:03d}",
                "status": "active",
                "subject": {"reference": f"Patient/{pid}"},
                "code": {"text": random.choice(ADJUSTMENTS)},
            }})

bundle = {"resourceType": "Bundle", "type": "collection", "entry": entries}

with open("fhir/synthetic_bundle.json", "w") as f:
    json.dump(bundle, f, indent=2)

counts = {}
for e in entries:
    t = e["resource"]["resourceType"]
    counts[t] = counts.get(t, 0) + 1
print("Wrote fhir/synthetic_bundle.json")
print("Resources:", counts)
