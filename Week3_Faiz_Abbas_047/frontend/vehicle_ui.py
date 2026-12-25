import streamlit as st
import pandas as pd
from backend.vehicle_module import Vehicle
from file_handling.vehicle_storage import load_vehicles, add_vehicle, update_vehicle, delete_vehicle

def show_vehicle_ui():
    st.header("Vehicle Management")
    add_tab, manage_tab, pricing_tab = st.tabs(["Add Vehicle", "Manage Vehicles", "Pricing Calculator"])
    with add_tab:
        with st.form("add_vehicle_form"):
            vehicle_id=st.text_input("Vehicle ID"); brand=st.text_input("Brand"); model=st.text_input("Model")
            year=st.number_input("Year", min_value=1900, max_value=2100, value=2024)
            daily=st.number_input("Daily Rate (Rs.)", min_value=0.0, step=100.0)
            weekly=st.number_input("Weekly Rate (Rs., 0 = disabled)", min_value=0.0, step=500.0)
            submitted=st.form_submit_button("Add Vehicle")
        if submitted:
            try: add_vehicle(Vehicle(vehicle_id,brand,model,year,daily,True,weekly)); st.success("Vehicle added."); st.rerun()
            except Exception as e: st.error(str(e))
    with manage_tab:
        vehicles=load_vehicles()
        if vehicles:
            st.dataframe(pd.DataFrame([v.to_dict() for v in vehicles]), use_container_width=True)
            ids=[v.vehicle_id for v in vehicles]; selected=st.selectbox("Vehicle ID",ids,key="vehicle_manage_id")
            current=next(v for v in vehicles if v.vehicle_id==selected)
            with st.form("update_vehicle_form"):
                brand=st.text_input("Brand",current.brand); model=st.text_input("Model",current.model)
                year=st.number_input("Year",1900,2100,current.year); daily=st.number_input("Daily Rate",min_value=0.0,value=float(current.daily_rate))
                weekly=st.number_input("Weekly Rate",min_value=0.0,value=float(current.weekly_rate)); available=st.checkbox("Available",current.available)
                update=st.form_submit_button("Update Vehicle")
            if update:
                try: update_vehicle(selected,{"brand":brand,"model":model,"year":year,"daily_rate":daily,"weekly_rate":weekly,"available":available}); st.success("Vehicle updated."); st.rerun()
                except Exception as e: st.error(str(e))
            if st.button("Delete Selected Vehicle"):
                try: delete_vehicle(selected); st.success("Vehicle deleted."); st.rerun()
                except Exception as e: st.error(str(e))
        else: st.info("No vehicles found.")
    with pricing_tab:
        vehicles=load_vehicles()
        if vehicles:
            selected=st.selectbox("Choose vehicle",[v.vehicle_id for v in vehicles],key="pricing_vehicle")
            vehicle=next(v for v in vehicles if v.vehicle_id==selected)
            days=st.number_input("Rental duration (days)",min_value=1,value=1,step=1)
            st.metric("Estimated rental cost",f"Rs. {vehicle.calculate_rental_cost(days):,.2f}")
            st.caption("Weekly rate is applied to complete 7-day blocks when configured; remaining days use the daily rate.")
        else: st.info("Add a vehicle to use the pricing calculator.")
