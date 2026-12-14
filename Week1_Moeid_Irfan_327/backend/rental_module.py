class Rental:
    VALID_STATUSES = ("Pending", "Active", "Completed")

    def __init__(self, rental_id, customer_id, vehicle_id, status="Pending"):
        if status not in self.VALID_STATUSES:
            raise ValueError("Invalid rental status.")
        self._rental_id = str(rental_id)
        self.customer_id = str(customer_id)
        self.vehicle_id = str(vehicle_id)
        self.status = status

    @property
    def rental_id(self):
        return self._rental_id

    def to_dict(self):
        return {
            "rental_id": self.rental_id,
            "customer_id": self.customer_id,
            "vehicle_id": self.vehicle_id,
            "status": self.status
        }

    def display_details(self):
        return f"Rental {self.rental_id} | Customer {self.customer_id} | Vehicle {self.vehicle_id} | {self.status}"
