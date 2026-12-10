import uuid
import requests

url = "https://sandbox.api.service.nhs.uk/personal-demographics/FHIR/R4/Patient/9000000009"
r = requests.get(url, headers={"X-Request-ID": str(uuid.uuid4())}, timeout=30)


def current_name(names):
    """Return the name with no end date; fall back to the first one."""
    for n in names:
        if "end" not in n.get("period", {}):
            return n, "current"
    return names[0], "historic (no current name in record)"


print("Status:", r.status_code)

p = r.json()
print("Resource:", p["resourceType"], "| NHS number:", p["id"])
name, status = current_name(p["name"])
full = " ".join(name.get("prefix", []) + name.get("given", []) + [name.get("family", "")])
print("Name:", full, f"[{status}]")
# print("Name details:", name)
# print("Name:", p["name"][0]) LM23GTF
print("Born:", p.get("birthDate"), "| Gender:", p.get("gender"))