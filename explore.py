import gzip
import json

with gzip.open("nigeria_portal_full.jsonl.gz", "rt", encoding="utf-8") as f:
    line = f.readline()
    record = json.loads(line)
    print(json.dumps(record, indent=2))
