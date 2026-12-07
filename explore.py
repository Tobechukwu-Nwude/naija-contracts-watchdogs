import gzip
import json

supplier_names = set()
rows = []
total = 0
tender_count = 0
awards_count = 0
contracts_count = 0
planning_count = 0
space_count = 0
award_total = 0
date_count = 0
supplier_count = 0

with gzip.open("nigeria_portal_full.jsonl.gz", "rt", encoding="utf-8") as f:
    for line in f:
        record = json.loads(line)
        total += 1

        if "tender" in record:
            tender_count += 1

        if "awards" in record:
            awards_count += 1
            award_total += len(record["awards"])
            for award in record["awards"]:
                if "date" in award:
                    date_count += 1
                for supplier in award["suppliers"]:
                    if "name" in supplier:
                        supplier_count += 1
                        supplier_names.add(supplier["name"].strip())

                    rows.append({"buyer": record["buyer"].get("name"),
                                 "supplier": supplier.get("name"),
                                 "date": award.get("date"),
                                 "amount": award["value"].get("amount")}
                                )

        if "contracts" in record:
            contracts_count += 1

        if "planning" in record:
            planning_count += 1

        if "name" in record["buyer"]:
            if record["buyer"]["name"].endswith(" "):
                space_count += 1

print("Total records: ", total)
print("With tender: ", tender_count)
print("Records that have awards: ", awards_count)
print("Total number of  awards: ", award_total)
print("With contracts: ", contracts_count)
print("With planning keys: ", planning_count)
print("Number of names that end with spaces", space_count)
print("The number of awards that have dates: ", date_count)
print("The number of awards that have suppliers: ", supplier_count)
print("The number of individual supplier names: ", len(supplier_names))
print(rows[2])
print("There are ",len(rows),"rows in the record")
