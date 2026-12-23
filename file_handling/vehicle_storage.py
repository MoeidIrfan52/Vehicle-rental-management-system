import json
from pathlib import Path
from backend.vehicle_module import Vehicle

DATA_FILE = Path(__file__).resolve().parents[1] / "data" / "vehicles.json"

def load_vehicles():
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    if not DATA_FILE.exists():
        DATA_FILE.write_text("[]", encoding="utf-8")
    with DATA_FILE.open("r", encoding="utf-8") as file:
        rows = json.load(file)
    return [Vehicle.from_dict(row) for row in rows]

def save_vehicles(vehicles):
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump([v.to_dict() if isinstance(v, Vehicle) else v for v in vehicles],
                  file, indent=4, ensure_ascii=False)

def add_vehicle(vehicle):
    vehicles = load_vehicles()
    if any(v.vehicle_id == vehicle.vehicle_id for v in vehicles):
        raise ValueError("A vehicle with this ID already exists.")
    vehicles.append(vehicle)
    save_vehicles(vehicles)

def update_vehicle(vehicle_id, updated_data):
    vehicles = load_vehicles()
    for index, vehicle in enumerate(vehicles):
        if vehicle.vehicle_id == str(vehicle_id):
            vehicles[index] = Vehicle.from_dict({**vehicle.to_dict(), **updated_data,
                                                   "vehicle_id": vehicle.vehicle_id})
            save_vehicles(vehicles)
            return
    raise ValueError("Vehicle not found.")

def delete_vehicle(vehicle_id):
    vehicles = load_vehicles()
    updated = [v for v in vehicles if v.vehicle_id != str(vehicle_id)]
    if len(updated) == len(vehicles):
        raise ValueError("Vehicle not found.")
    save_vehicles(updated)
