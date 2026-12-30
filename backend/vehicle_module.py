from dataclasses import dataclass, asdict


@dataclass
class Vehicle:
    vehicle_id: str
    brand: str
    model: str
    year: int
    daily_rate: float
    available: bool = True
    weekly_rate: float = 0.0

    def __post_init__(self):
        self.vehicle_id = str(self.vehicle_id).strip()
        self.brand = str(self.brand).strip()
        self.model = str(self.model).strip()
        self.year = int(self.year)
        self.daily_rate = float(self.daily_rate)
        self.weekly_rate = float(self.weekly_rate or 0)
        self.available = bool(self.available)

        if not self.vehicle_id or not self.brand or not self.model:
            raise ValueError("Vehicle ID, brand and model are required.")

        if self.year < 1900:
            raise ValueError("Enter a valid vehicle year.")

        if self.daily_rate < 0 or self.weekly_rate < 0:
            raise ValueError("Rental rates cannot be negative.")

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
            weekly_rate=data.get("weekly_rate", 0)
        )

    def calculate_rental_cost(self, days):
        days = int(days)

        if days < 1:
            raise ValueError("Rental duration must be at least one day.")

        weeks, remaining_days = divmod(days, 7)

        if self.weekly_rate > 0:
            return (
                weeks * self.weekly_rate
                + remaining_days * self.daily_rate
            )

        return days * self.daily_rate

    def display_details(self):
        status = "Available" if self.available else "Rented"

        return (
            f"{self.brand} {self.model} ({self.year}) "
            f"- Rs. {self.daily_rate:.2f}/day - {status}"
        )