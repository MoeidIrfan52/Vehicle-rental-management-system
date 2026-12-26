import streamlit as st
import pandas as pd
from datetime import date
from backend.rental_module import Rental
from file_handling.rental_storage import load_rentals,add_rental,update_rental_status
from file_handling.vehicle_storage import load_vehicles
from file_handling.customer_storage import load_customers

def show_rental_ui():
    st.header("Rental Booking and Management")
    booking_tab,manage_tab=st.tabs(["New Booking","Manage Rentals"])
    with booking_tab:
        customers=load_customers(); vehicles=[v for v in load_vehicles() if v.available]
        if not customers: st.warning("Register a customer before creating a booking.")
        elif not vehicles: st.warning("No available vehicles. Add or release a vehicle first.")
        else:
            customer_labels={f"{c.customer_id} - {c.name}":c.customer_id for c in customers}
            vehicle_labels={f"{v.vehicle_id} - {v.brand} {v.model}":v.vehicle_id for v in vehicles}
            with st.form("week3_rental_booking_form"):
                rid=st.text_input("Rental ID"); customer_label=st.selectbox("Customer",list(customer_labels)); vehicle_label=st.selectbox("Available Vehicle",list(vehicle_labels))
                start=st.date_input("Start Date",value=date.today()); end=st.date_input("End Date",value=date.today())
                submitted=st.form_submit_button("Create Rental")
            if submitted:
                try:
                    rental=Rental(rid,customer_labels[customer_label],vehicle_labels[vehicle_label],start.isoformat(),end.isoformat())
                    add_rental(rental); st.success("Booking saved and vehicle marked unavailable."); st.rerun()
                except Exception as e: st.error(str(e))
    with manage_tab:
        rentals=load_rentals()
        if rentals:
            st.dataframe(pd.DataFrame([r.to_dict() for r in rentals]),use_container_width=True)
            active=[r for r in rentals if r.status in {"Booked","Active"}]
            if active:
                rid=st.selectbox("Select Rental ID",[r.rental_id for r in active])
                selected=next(r for r in active if r.rental_id==rid)
                st.write(f"Current status: **{selected.status}**")
                col1,col2=st.columns(2)
                if col1.button("Mark Active"):
                    try: update_rental_status(rid,"Active"); st.success("Rental marked active."); st.rerun()
                    except Exception as e: st.error(str(e))
                if col2.button("Complete Rental"):
                    try: update_rental_status(rid,"Completed"); st.success("Rental completed; vehicle is available again."); st.rerun()
                    except Exception as e: st.error(str(e))
                if st.button("Cancel Rental"):
                    try: update_rental_status(rid,"Cancelled"); st.success("Rental cancelled; vehicle is available again."); st.rerun()
                    except Exception as e: st.error(str(e))
        else: st.info("No rental records found.")
