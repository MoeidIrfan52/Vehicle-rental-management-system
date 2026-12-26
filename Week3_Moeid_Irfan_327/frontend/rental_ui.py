
import streamlit as st
import pandas as pd
from datetime import date

from backend.rental_module import Rental
from file_handling.rental_storage import (
    load_rentals,
    add_rental,
    update_rental_status
)
from file_handling.customer_storage import load_customers
from file_handling.vehicle_storage import load_vehicles


def show_rental_ui():
    st.header("Advanced Rental Management")

    customers = load_customers()
    vehicles = load_vehicles()

    st.subheader("Create New Rental")

    available_vehicles = [v for v in vehicles if v.available]

    if not customers:
        st.warning("Register a customer first.")
    elif not available_vehicles:
        st.warning("No available vehicles found.")
    else:
        customer_options = {
            f"{c.customer_id} - {c.name}": c.customer_id
            for c in customers
        }

        vehicle_options = {
            f"{v.vehicle_id} - {v.brand} {v.model}": v.vehicle_id
            for v in available_vehicles
        }

        with st.form("advanced_rental_form"):
            rental_id = st.text_input("Rental ID")

            selected_customer = st.selectbox(
                "Select Customer",
                list(customer_options.keys())
            )

            selected_vehicle = st.selectbox(
                "Select Available Vehicle",
                list(vehicle_options.keys())
            )

            start_date = st.date_input(
                "Start Date",
                value=date.today(),
                min_value=date.today()
            )

            end_date = st.date_input(
                "End Date",
                value=date.today(),
                min_value=date.today()
            )

            submitted = st.form_submit_button("Create Rental")

        if submitted:
            try:
                rental = Rental(
                    rental_id=rental_id,
                    customer_id=customer_options[selected_customer],
                    vehicle_id=vehicle_options[selected_vehicle],
                    start_date=start_date.isoformat(),
                    end_date=end_date.isoformat()
                )

                add_rental(rental)
                st.success("Rental booking created successfully!")
                st.rerun()

            except Exception as error:
                st.error(str(error))

    st.divider()
    st.subheader("Rental Records")

    rentals = load_rentals()

    if rentals:
        st.dataframe(
            pd.DataFrame([r.to_dict() for r in rentals]),
            use_container_width=True
        )

        st.subheader("Manage Rental Status")

        active_rentals = [
            r for r in rentals
            if r.status in {"Booked", "Active"}
        ]

        if active_rentals:
            options = {
                f"{r.rental_id} - {r.status}": r.rental_id
                for r in active_rentals
            }

            selected = st.selectbox(
                "Select Rental",
                list(options.keys())
            )

            col1, col2 = st.columns(2)

            with col1:
                if st.button("Activate Rental"):
                    try:
                        update_rental_status(options[selected], "Active")
                        st.success("Rental activated!")
                        st.rerun()
                    except Exception as error:
                        st.error(str(error))

            with col2:
                if st.button("Complete Rental"):
                    try:
                        update_rental_status(options[selected], "Completed")
                        st.success("Rental completed!")
                        st.rerun()
                    except Exception as error:
                        st.error(str(error))

            if st.button("Cancel Rental"):
                try:
                    update_rental_status(options[selected], "Cancelled")
                    st.success("Rental cancelled!")
                    st.rerun()
                except Exception as error:
                    st.error(str(error))
        else:
            st.info("No active or booked rentals.")
    else:
        st.info("No rental records found.")
