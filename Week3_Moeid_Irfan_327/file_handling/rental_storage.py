
import json
from pathlib import Path
from datetime import date

from backend.rental_module import Rental
from file_handling.customer_storage import load_customers
from file_handling.vehicle_storage import load_vehicles, update_vehicle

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
        json.dump(
            [r.to_dict() if isinstance(r, Rental) else r for r in rentals],
            file,
            indent=4,
            ensure_ascii=False
        )


def add_rental(rental):
    customers = load_customers()
    vehicles = load_vehicles()

    if not any(c.customer_id == rental.customer_id for c in customers):
        raise ValueError("Customer ID does not exist. Please register customer first.")

    vehicle = next(
        (v for v in vehicles if v.vehicle_id == rental.vehicle_id),
        None
    )

    if vehicle is None:
        raise ValueError("Vehicle not found.")

    if not vehicle.available:
        raise ValueError("This vehicle is currently unavailable.")

    if date.fromisoformat(rental.start_date) < date.today():
        raise ValueError("Rental start date cannot be in the past.")

    rentals = load_rentals()

    if any(r.rental_id == rental.rental_id for r in rentals):
        raise ValueError("A rental with this ID already exists.")

    if any(
        r.vehicle_id == rental.vehicle_id
        and r.status in {"Booked", "Active"}
        for r in rentals
    ):
        raise ValueError("This vehicle already has an active or booked rental.")

    rentals.append(rental)
    save_rentals(rentals)

    try:
        update_vehicle(rental.vehicle_id, {"available": False})
    except Exception:
        rentals = [r for r in rentals if r.rental_id != rental.rental_id]
        save_rentals(rentals)
        raise


def update_rental_status(rental_id, status):
    if status not in Rental.VALID_STATUSES:
        raise ValueError("Invalid rental status.")

    rentals = load_rentals()

    rental = next(
        (r for r in rentals if r.rental_id == str(rental_id)),
        None
    )

    if rental is None:
        raise ValueError("Rental not found.")

    if rental.status in {"Completed", "Cancelled"}:
        raise ValueError("This rental is already closed.")

    old_status = rental.status
    rental.status = status
    save_rentals(rentals)

    if status in {"Completed", "Cancelled"}:
        try:
            update_vehicle(rental.vehicle_id, {"available": True})
        except Exception:
            rental.status = old_status
            save_rentals(rentals)
            raise

    elif status == "Active":
        try:
            update_vehicle(rental.vehicle_id, {"available": False})
        except Exception:
            rental.status = old_status
            save_rentals(rentals)
            raise
