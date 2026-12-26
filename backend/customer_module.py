
from dataclasses import dataclass, asdict

@dataclass
class Customer:
    customer_id: str
    name: str
    phone: str
    email: str = ""
    notes: str = ""

    def __post_init__(self):
        self.customer_id = str(self.customer_id).strip()
        self.name = self.name.strip()
        self.phone = self.phone.strip()
        self.email = self.email.strip()
        self.notes = self.notes.strip()

        if not self.customer_id or not self.name or not self.phone:
            raise ValueError("Customer ID, name and phone are required.")

        if not self.phone.replace("+", "").replace("-", "").replace(" ", "").isdigit():
            raise ValueError("Enter a valid phone number.")

    def to_dict(self):
        return asdict(self)

    @classmethod
    def from_dict(cls, data):
        return cls(
            customer_id=data.get("customer_id", data.get("id", "")),
            name=data.get("name", ""),
            phone=data.get("phone", ""),
            email=data.get("email", ""),
            notes=data.get("notes", "")
        )
