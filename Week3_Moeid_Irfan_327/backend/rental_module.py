
from dataclasses import dataclass
from datetime import date
from typing import ClassVar


@dataclass
class Rental:
    VALID_STATUSES: ClassVar[set] = {
        "Booked",
        "Active",
        "Completed",
        "Cancelled"
    }

    rental_id: str
    customer_id: str
    vehicle_id: str
    start_date: str
    end_date: str
    status: str = "Booked"

    def __post_init__(self):
        if not self.rental_id:
            raise ValueError("Rental ID is required.")

        try:
            start = date.fromisoformat(self.start_date)
            end = date.fromisoformat(self.end_date)
        except ValueError:
            raise ValueError("Invalid date format. Use YYYY-MM-DD.")

        if end < start:
            raise ValueError("End date cannot be before start date.")

        if self.status not in self.VALID_STATUSES:
            raise ValueError("Invalid rental status.")
    @classmethod
    def from_dict(cls, data):
        return cls(
            rental_id=data["rental_id"],
            customer_id=data["customer_id"],
            vehicle_id=data["vehicle_id"],
            start_date=data["start_date"],
            end_date=data["end_date"],
            status=data.get("status", "Booked")
        )

    def to_dict(self):
        return {
            "rental_id": self.rental_id,
            "customer_id": self.customer_id,
            "vehicle_id": self.vehicle_id,
            "start_date": self.start_date,
            "end_date": self.end_date,
            "status": self.status
        }