
import json
from pathlib import Path
from backend.customer_module import Customer

DATA_FILE = Path(__file__).resolve().parents[1] / "data" / "customers.json"
RENTAL_FILE = Path(__file__).resolve().parents[1] / "data" / "rentals.json"


def load_customers():
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

    if not DATA_FILE.exists():
        DATA_FILE.write_text("[]", encoding="utf-8")

    with DATA_FILE.open("r", encoding="utf-8") as file:
        return [Customer.from_dict(row) for row in json.load(file)]


def save_customers(customers):
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(
            [c.to_dict() if isinstance(c, Customer) else c for c in customers],
            file,
            indent=4,
            ensure_ascii=False
        )


def add_customer(customer):
    customers = load_customers()

    if any(c.customer_id == customer.customer_id for c in customers):
        raise ValueError("A customer with this ID already exists.")

    customers.append(customer)
    save_customers(customers)


def update_customer(customer_id, updated_data):
    customers = load_customers()

    for index, customer in enumerate(customers):
        if customer.customer_id == str(customer_id):
            customers[index] = Customer.from_dict({
                **customer.to_dict(),
                **updated_data,
                "customer_id": customer.customer_id
            })
            save_customers(customers)
            return

    raise ValueError("Customer not found.")


def delete_customer(customer_id):
    customers = load_customers()

    if not any(c.customer_id == str(customer_id) for c in customers):
        raise ValueError("Customer not found.")

    if RENTAL_FILE.exists():
        with RENTAL_FILE.open("r", encoding="utf-8") as file:
            rentals = json.load(file)

        active_rentals = [
            rental for rental in rentals
            if str(rental.get("customer_id")) == str(customer_id)
            and str(rental.get("status", "")).casefold() != "cancelled"
        ]

        if active_rentals:
            raise ValueError(
                "Cannot delete a customer with active or completed rental records."
            )

    updated = [
        customer for customer in customers
        if customer.customer_id != str(customer_id)
    ]

    save_customers(updated)


def search_customers(query):
    query = str(query).strip().casefold()

    if not query:
        return load_customers()

    return [
        customer for customer in load_customers()
        if query in customer.customer_id.casefold()
        or query in customer.name.casefold()
        or query in customer.phone.casefold()
        or query in customer.email.casefold()
    ]


def get_customer_rental_history(customer_id):
    if not RENTAL_FILE.exists():
        return []

    with RENTAL_FILE.open("r", encoding="utf-8") as file:
        rentals = json.load(file)

    return [
        rental for rental in rentals
        if str(rental.get("customer_id")) == str(customer_id)
    ]
