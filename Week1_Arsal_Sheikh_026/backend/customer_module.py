class Customer:
    def __init__(self, customer_id, name, phone, email):
        self._customer_id = str(customer_id)
        self.name = name.strip()
        self.phone = phone.strip()
        self.email = email.strip()

    @property
    def customer_id(self):
        return self._customer_id

    def is_valid(self):
        return bool(
            self.customer_id and self.name and self.phone
            and self.email and "@" in self.email
        )

    def to_dict(self):
        return {
            "customer_id": self.customer_id,
            "name": self.name,
            "phone": self.phone,
            "email": self.email
        }

    def display_details(self):
        return f"{self.name} | {self.phone} | {self.email}"
