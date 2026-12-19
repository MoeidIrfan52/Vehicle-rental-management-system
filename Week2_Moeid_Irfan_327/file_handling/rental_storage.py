import json
from pathlib import Path
from backend.rental_module import Rental

DATA_FILE = Path(__file__).resolve().parents[1] / "data" / "rentals.json"

def load_rentals():
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    if not DATA_FILE.exists():
        DATA_FILE.write_text("[]", encoding="utf-8")
    with DATA_FILE.open("r", encoding="utf-8") as file:
        return [Rental.from_dict(row) for row in json.load(file)]

def save_rentals(rentals):
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump([r.to_dict() if isinstance(r, Rental) else r for r in rentals],
                  file, indent=4, ensure_ascii=False)

def add_rental(rental):
    rentals = load_rentals()
    if any(r.rental_id == rental.rental_id for r in rentals):
        raise ValueError("A rental with this ID already exists.")
    rentals.append(rental)
    save_rentals(rentals)

def update_rental_status(rental_id, status):
    rentals = load_rentals()
    for rental in rentals:
        if rental.rental_id == str(rental_id):
            rental.status = status
            Rental.from_dict(rental.to_dict())  # validate status and dates
            save_rentals(rentals)
            return
    raise ValueError("Rental not found.")
