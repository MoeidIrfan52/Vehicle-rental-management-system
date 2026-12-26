import json
from pathlib import Path
from backend.rental_module import Rental,VALID_STATUSES
from file_handling.vehicle_storage import load_vehicles,update_vehicle
from file_handling.customer_storage import load_customers

DATA_FILE=Path(__file__).resolve().parents[1]/"data"/"rentals.json"
def load_rentals():
    DATA_FILE.parent.mkdir(parents=True,exist_ok=True)
    if not DATA_FILE.exists(): DATA_FILE.write_text("[]",encoding="utf-8")
    with DATA_FILE.open("r",encoding="utf-8") as f: return [Rental.from_dict(x) for x in json.load(f)]
def save_rentals(rows):
    DATA_FILE.parent.mkdir(parents=True,exist_ok=True)
    with DATA_FILE.open("w",encoding="utf-8") as f: json.dump([r.to_dict() if isinstance(r,Rental) else r for r in rows],f,indent=4,ensure_ascii=False)
def add_rental(rental):
    rows=load_rentals()
    if any(r.rental_id==rental.rental_id for r in rows): raise ValueError("A rental with this ID already exists.")
    if not any(c.customer_id==rental.customer_id for c in load_customers()): raise ValueError("Customer ID does not exist. Register the customer first.")
    vehicles=load_vehicles(); vehicle=next((v for v in vehicles if v.vehicle_id==rental.vehicle_id),None)
    if vehicle is None: raise ValueError("Vehicle not found.")
    if not vehicle.available: raise ValueError("This vehicle is not available.")
    rows.append(rental); save_rentals(rows)
    update_vehicle(rental.vehicle_id,{"available":False})
def update_rental_status(rental_id,status):
    if status not in VALID_STATUSES: raise ValueError("Invalid rental status.")
    rows=load_rentals(); target=next((r for r in rows if r.rental_id==str(rental_id)),None)
    if target is None: raise ValueError("Rental not found.")
    if target.status=="Cancelled" or target.status=="Completed": raise ValueError("A cancelled or completed rental cannot be changed.")
    old_status=target.status; target.status=status; Rental.from_dict(target.to_dict()); save_rentals(rows)
    if status in {"Cancelled","Completed"} and old_status not in {"Cancelled","Completed"}:
        update_vehicle(target.vehicle_id,{"available":True})
