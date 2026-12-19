import streamlit as st
from backend.vehicle_module import Car, Bike
from file_handling.vehicle_storage import load_vehicles, save_vehicle

def show_vehicle_page():
    st.header("Vehicle Management")
    with st.form("faiz_vehicle_form"):
        vehicle_id = st.text_input("Vehicle ID")
        kind = st.selectbox("Vehicle Type", ["Car", "Bike"])
        brand = st.text_input("Brand")
        model = st.text_input("Model")
        rate = st.number_input("Daily Rate (Rs.)", min_value=1.0, step=100.0)
        extra = st.number_input("Seats for Car / Engine CC for Bike", min_value=1, value=4)
        submitted = st.form_submit_button("Save Vehicle")

    if submitted:
        if not all([vehicle_id.strip(), brand.strip(), model.strip()]):
            st.error("Please complete all fields.")
        else:
            try:
                vehicle = Car(vehicle_id, brand, model, rate, int(extra)) if kind == "Car" else Bike(vehicle_id, brand, model, rate, int(extra))
                record = {
                    "vehicle_id": vehicle.vehicle_id,
                    "type": vehicle.vehicle_type(),
                    "brand": brand,
                    "model": model,
                    "daily_rate": vehicle.daily_rate,
                    "extra": int(extra)
                }
                save_vehicle(record)
                st.success("Vehicle saved successfully.")
            except Exception as error:
                st.error(str(error))

    st.subheader("Vehicle Records")
    records = load_vehicles()
    if records:
        st.dataframe(records, use_container_width=True)
    else:
        st.info("No vehicle records found.")
