import json
from pathlib import Path

FILE_PATH = Path(__file__).resolve().parent.parent / "data" / "vehicles.json"

def load_vehicles():
    FILE_PATH.parent.mkdir(parents=True, exist_ok=True)
    if not FILE_PATH.exists():
        FILE_PATH.write_text("[]", encoding="utf-8")
    try:
        return json.loads(FILE_PATH.read_text(encoding="utf-8") or "[]")
    except json.JSONDecodeError as error:
        raise ValueError("vehicles.json has invalid JSON.") from error

def save_vehicle(vehicle_record):
    records = load_vehicles()
    if any(item["vehicle_id"] == str(vehicle_record["vehicle_id"]) for item in records):
        raise ValueError("Vehicle ID already exists.")
    records.append(vehicle_record)
    FILE_PATH.write_text(json.dumps(records, indent=4), encoding="utf-8")
    return records
