import json
from pathlib import Path

FILE_PATH = Path(__file__).resolve().parent.parent / "data" / "customers.json"

def load_customers():
    FILE_PATH.parent.mkdir(parents=True, exist_ok=True)
    if not FILE_PATH.exists():
        FILE_PATH.write_text("[]", encoding="utf-8")
    try:
        return json.loads(FILE_PATH.read_text(encoding="utf-8") or "[]")
    except json.JSONDecodeError as error:
        raise ValueError("customers.json has invalid JSON.") from error

def save_customer(customer_record):
    records = load_customers()
    if any(item["customer_id"] == str(customer_record["customer_id"]) for item in records):
        raise ValueError("Customer ID already exists.")
    records.append(customer_record)
    FILE_PATH.write_text(json.dumps(records, indent=4), encoding="utf-8")
    return records
