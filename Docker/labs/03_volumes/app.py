import os
from datetime import datetime, timezone

DATA_FILE = "/data/visits.log"

os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)

with open(DATA_FILE, "a") as f:
    f.write(f"visited at {datetime.now(timezone.utc).isoformat()}\n")

with open(DATA_FILE) as f:
    lines = f.readlines()

print(f"Total visits recorded in {DATA_FILE}: {len(lines)}")
for line in lines:
    print(" -", line.strip())
