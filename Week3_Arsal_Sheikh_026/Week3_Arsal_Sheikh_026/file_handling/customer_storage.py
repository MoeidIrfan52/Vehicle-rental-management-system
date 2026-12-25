import json
from pathlib import Path
from backend.customer_module import Customer

DATA_FILE=Path(__file__).resolve().parents[1]/"data"/"customers.json"
RENTAL_FILE=Path(__file__).resolve().parents[1]/"data"/"rentals.json"

def load_customers():
    DATA_FILE.parent.mkdir(parents=True,exist_ok=True)
    if not DATA_FILE.exists(): DATA_FILE.write_text("[]",encoding="utf-8")
    with DATA_FILE.open("r",encoding="utf-8") as f: return [Customer.from_dict(x) for x in json.load(f)]

def save_customers(customers):
    DATA_FILE.parent.mkdir(parents=True,exist_ok=True)
    with DATA_FILE.open("w",encoding="utf-8") as f: json.dump([c.to_dict() if isinstance(c,Customer) else c for c in customers],f,indent=4,ensure_ascii=False)

def add_customer(customer):
    rows=load_customers()
    if any(c.customer_id==customer.customer_id for c in rows): raise ValueError("A customer with this ID already exists.")
    rows.append(customer); save_customers(rows)

def update_customer(customer_id,updated_data):
    rows=load_customers()
    for i,c in enumerate(rows):
        if c.customer_id==str(customer_id): rows[i]=Customer.from_dict({**c.to_dict(),**updated_data,"customer_id":c.customer_id}); save_customers(rows); return
    raise ValueError("Customer not found.")

def delete_customer(customer_id):
    rows=load_customers(); updated=[c for c in rows if c.customer_id!=str(customer_id)]
    if len(rows)==len(updated): raise ValueError("Customer not found.")
    if RENTAL_FILE.exists():
        with RENTAL_FILE.open("r",encoding="utf-8") as f: rentals=json.load(f)
        if any(str(r.get("customer_id"))==str(customer_id) and r.get("status")!="Cancelled" for r in rentals):
            raise ValueError("Cannot delete a customer with active or completed rental records.")
    save_customers(updated)

def search_customers(query):
    q=str(query).strip().casefold()
    if not q: return load_customers()
    return [c for c in load_customers() if q in c.customer_id.casefold() or q in c.name.casefold() or q in c.phone.casefold() or q in c.email.casefold()]

def get_customer_rental_history(customer_id):
    if not RENTAL_FILE.exists(): return []
    with RENTAL_FILE.open("r",encoding="utf-8") as f: rentals=json.load(f)
    return [r for r in rentals if str(r.get("customer_id"))==str(customer_id)]
