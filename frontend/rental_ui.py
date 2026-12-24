import streamlit as st
import pandas as pd
from datetime import date
from backend.rental_module import Rental
from file_handling.rental_storage import load_rentals, add_rental
from file_handling.vehicle_storage import load_vehicles, update_vehicle

def _vehicle_id(vehicle):
    if hasattr(vehicle, "vehicle_id"):
        return str(vehicle.vehicle_id)
    return str(vehicle.get("vehicle_id", vehicle.get("id", "")))

def _vehicle_available(vehicle):
    if hasattr(vehicle, "available"):
        return bool(vehicle.available)
    return bool(vehicle.get("available", True))

def _vehicle_label(vehicle):
    if hasattr(vehicle, "display_details"):
        return f"{_vehicle_id(vehicle)} - {vehicle.display_details()}"
    return f"{_vehicle_id(vehicle)} - {vehicle.get('brand', '')} {vehicle.get('model', '')}"

def show_rental_ui():
    st.header("Rental Booking")
    vehicles = load_vehicles()
    available_vehicles = [v for v in vehicles if _vehicle_available(v)]
    if not available_vehicles:
        st.warning("No available vehicles found. Add or mark a vehicle as available first.")
    else:
        vehicle_options = {_vehicle_label(v): _vehicle_id(v) for v in available_vehicles}
        with st.form("week2_rental_booking_form"):
            rental_id = st.text_input("Rental ID")
            customer_id = st.text_input("Customer ID")
            selected_label = st.selectbox("Available Vehicle", list(vehicle_options))
            start_date = st.date_input("Start Date", value=date.today())
            end_date = st.date_input("End Date", value=date.today())
            submitted = st.form_submit_button("Create Rental")
        if submitted:
            try:
                vehicle_id = vehicle_options[selected_label]

                rental = Rental(
                    rental_id,
                    customer_id,
                    vehicle_id,
                    start_date.isoformat(),
                    end_date.isoformat()
                )

                add_rental(rental)

                update_vehicle(vehicle_id, {"available": False})

                st.success("Rental booking saved successfully.")
                st.rerun()

            except Exception as error:
                st.error(str(error))

    st.subheader("Rental Records")
    rentals = load_rentals()
    if rentals:
        st.dataframe(pd.DataFrame([r.to_dict() for r in rentals]), use_container_width=True)
    else:
        st.info("No rental records found.")
