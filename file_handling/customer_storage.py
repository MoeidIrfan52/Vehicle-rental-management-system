import json
from pathlib import Path
from backend.customer_module import Customer

DATA_FILE = Path(__file__).resolve().parents[1] / "data" / "customers.json"

def load_customers():
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    if not DATA_FILE.exists():
        DATA_FILE.write_text("[]", encoding="utf-8")
    with DATA_FILE.open("r", encoding="utf-8") as file:
        return [Customer.from_dict(row) for row in json.load(file)]

def save_customers(customers):
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump([c.to_dict() if isinstance(c, Customer) else c for c in customers],
                  file, indent=4, ensure_ascii=False)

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
                **customer.to_dict(), **updated_data, "customer_id": customer.customer_id
            })
            save_customers(customers)
            return
    raise ValueError("Customer not found.")

def delete_customer(customer_id):
    customers = load_customers()
    updated = [c for c in customers if c.customer_id != str(customer_id)]
    if len(updated) == len(customers):
        raise ValueError("Customer not found.")
    save_customers(updated)
