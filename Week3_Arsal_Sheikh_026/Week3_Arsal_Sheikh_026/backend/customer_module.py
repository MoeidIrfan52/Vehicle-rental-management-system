from dataclasses import dataclass, asdict

@dataclass
class Customer:
    customer_id: str
    name: str
    phone: str
    email: str = ""
    notes: str = ""

    def __post_init__(self):
        self.customer_id=str(self.customer_id).strip(); self.name=str(self.name).strip()
        self.phone=str(self.phone).strip(); self.email=str(self.email).strip(); self.notes=str(self.notes).strip()
        if not self.customer_id or not self.name or not self.phone:
            raise ValueError("Customer ID, name and phone are required.")
        if not self.phone.replace("+","").replace("-","").replace(" ","").isdigit():
            raise ValueError("Enter a valid phone number.")

    def to_dict(self): return asdict(self)

    @classmethod
    def from_dict(cls,data):
        return cls(data.get("customer_id",data.get("id","")),data.get("name",""),data.get("phone",""),data.get("email",""),data.get("notes",""))
