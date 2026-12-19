import json
from pathlib import Path

FILE_PATH = Path(__file__).resolve().parent.parent / "data" / "rentals.json"

def load_rentals():
    FILE_PATH.parent.mkdir(parents=True, exist_ok=True)
    if not FILE_PATH.exists():
        FILE_PATH.write_text("[]", encoding="utf-8")
    try:
        return json.loads(FILE_PATH.read_text(encoding="utf-8") or "[]")
    except json.JSONDecodeError as error:
        raise ValueError("rentals.json has invalid JSON.") from error

def save_rental(rental_record):
    records = load_rentals()
    if any(item["rental_id"] == str(rental_record["rental_id"]) for item in records):
        raise ValueError("Rental ID already exists.")
    records.append(rental_record)
    FILE_PATH.write_text(json.dumps(records, indent=4), encoding="utf-8")
    return records
