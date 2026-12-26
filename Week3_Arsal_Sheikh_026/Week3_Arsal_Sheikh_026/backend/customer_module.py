from dataclasses import dataclass, asdict

@dataclass
class Customer:
    customer_id: str
    name: str
    phone: str
    email: str = ""
    notes: str = ""

    def to_dict(self):
        return asdict(self)

    @classmethod
    def from_dict(cls, data):
        return cls(
            customer_id=str(data.get("customer_id", "")),
            name=data.get("name", ""),
            phone=data.get("phone", ""),
            email=data.get("email", ""),
            notes=data.get("notes", "")
        )