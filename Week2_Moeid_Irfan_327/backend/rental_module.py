from dataclasses import dataclass, asdict
from datetime import date

@dataclass
class Rental:
    rental_id: str
    customer_id: str
    vehicle_id: str
    start_date: str
    end_date: str
    status: str = "Booked"

    def __post_init__(self):
        self.rental_id = str(self.rental_id).strip()
        self.customer_id = str(self.customer_id).strip()
        self.vehicle_id = str(self.vehicle_id).strip()
        if not all([self.rental_id, self.customer_id, self.vehicle_id]):
            raise ValueError("Rental, customer and vehicle IDs are required.")
        start = date.fromisoformat(self.start_date)
        end = date.fromisoformat(self.end_date)
        if end < start:
            raise ValueError("End date cannot be before start date.")
        if self.status not in {"Booked", "Active", "Completed", "Cancelled"}:
            raise ValueError("Invalid rental status.")

    def to_dict(self):
        return asdict(self)

    @classmethod
    def from_dict(cls, data):
        return cls(
            rental_id=data.get("rental_id", data.get("id", "")),
            customer_id=data.get("customer_id", ""),
            vehicle_id=data.get("vehicle_id", ""),
            start_date=data.get("start_date", ""),
            end_date=data.get("end_date", ""),
            status=data.get("status", "Booked"),
        )
