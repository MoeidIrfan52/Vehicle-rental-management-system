from dataclasses import dataclass, asdict
from typing import Optional

@dataclass
class Vehicle:
    vehicle_id: str
    brand: str
    model: str
    year: int
    daily_rate: float
    available: bool = True

    def __post_init__(self):
        self.vehicle_id = str(self.vehicle_id).strip()
        self.brand = self.brand.strip()
        self.model = self.model.strip()
        if not self.vehicle_id or not self.brand or not self.model:
            raise ValueError("Vehicle ID, brand and model are required.")
        if int(self.year) < 1900:
            raise ValueError("Enter a valid vehicle year.")
        if float(self.daily_rate) < 0:
            raise ValueError("Daily rate cannot be negative.")
        self.year = int(self.year)
        self.daily_rate = float(self.daily_rate)
        self.available = bool(self.available)

    def to_dict(self):
        return asdict(self)

    @classmethod
    def from_dict(cls, data):
        return cls(
            vehicle_id=data.get("vehicle_id", data.get("id", "")),
            brand=data.get("brand", ""),
            model=data.get("model", ""),
            year=data.get("year", 2024),
            daily_rate=data.get("daily_rate", data.get("price_per_day", 0)),
            available=data.get("available", True),
        )

    def display_details(self):
        status = "Available" if self.available else "Rented"
        return f"{self.brand} {self.model} ({self.year}) - Rs. {self.daily_rate:.2f}/day - {status}"
