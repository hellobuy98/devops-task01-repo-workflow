import csv, re, sys

FIELDS = ["run_id", "stage", "status", "duration_seconds", "version"]
errors, seen = [], set()

with open("practice-data.csv", newline="", encoding="utf-8-sig") as f:
    reader = csv.DictReader(f)
    if reader.fieldnames != FIELDS:
        sys.exit("FAIL: file is empty or header is wrong")
    rows = list(reader)

if not rows:
    sys.exit("FAIL: no data rows")

for line, row in enumerate(rows, start=2):
    for field in FIELDS:
        if not (row[field] or "").strip():
            errors.append(f"line {line}: missing {field}")
    run_id = row["run_id"] or ""
    duration = row["duration_seconds"] or ""
    if run_id and not re.fullmatch(r"RUN-\d{4}", run_id):
        errors.append(f"line {line}: bad run_id {run_id}")
    if run_id in seen:
        errors.append(f"line {line}: duplicate run_id {run_id}")
    seen.add(run_id)
    if duration and not re.fullmatch(r"[0-9]+", duration):
        errors.append(f"line {line}: duration_seconds must be a whole number, 0 or more")

if errors:
    sys.exit("FAIL:\n" + "\n".join(errors))
print(f"PASS: {len(rows)} records valid")
