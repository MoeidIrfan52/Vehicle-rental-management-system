import streamlit as st
import pandas as pd
from backend.vehicle_module import Vehicle
from file_handling.vehicle_storage import (
    load_vehicles, add_vehicle, update_vehicle, delete_vehicle
)

def show_vehicle_ui():
    st.header("Vehicle Management")
    tab_add, tab_manage = st.tabs(["Add Vehicle", "Manage Vehicles"])

    with tab_add:
        with st.form("add_vehicle_form"):
            vehicle_id = st.text_input("Vehicle ID")
            brand = st.text_input("Brand")
            model = st.text_input("Model")
            year = st.number_input("Year", min_value=1900, max_value=2100, value=2024)
            daily_rate = st.number_input("Daily Rate (Rs.)", min_value=0.0, step=100.0)
            submitted = st.form_submit_button("Add Vehicle")
        if submitted:
            try:
                add_vehicle(Vehicle(vehicle_id, brand, model, year, daily_rate))
                st.success("Vehicle added successfully.")
            except Exception as error:
                st.error(str(error))

    with tab_manage:
        vehicles = load_vehicles()
        if vehicles:
            st.dataframe(pd.DataFrame([v.to_dict() for v in vehicles]), use_container_width=True)
            ids = [v.vehicle_id for v in vehicles]
            selected = st.selectbox("Select Vehicle ID", ids)
            current = next(v for v in vehicles if v.vehicle_id == selected)
            with st.form("update_vehicle_form"):
                new_brand = st.text_input("Brand", current.brand)
                new_model = st.text_input("Model", current.model)
                new_year = st.number_input("Year", 1900, 2100, current.year)
                new_rate = st.number_input("Daily Rate", min_value=0.0, value=float(current.daily_rate))
                available = st.checkbox("Available", value=current.available)
                update = st.form_submit_button("Update Vehicle")
            if update:
                try:
                    update_vehicle(selected, {"brand": new_brand, "model": new_model,
                        "year": new_year, "daily_rate": new_rate, "available": available})
                    st.success("Vehicle updated.")
                    st.rerun()
                except Exception as error:
                    st.error(str(error))
            if st.button("Delete Selected Vehicle"):
                try:
                    delete_vehicle(selected)
                    st.success("Vehicle deleted.")
                    st.rerun()
                except Exception as error:
                    st.error(str(error))
        else:
            st.info("No vehicles found. Add a vehicle first.")
