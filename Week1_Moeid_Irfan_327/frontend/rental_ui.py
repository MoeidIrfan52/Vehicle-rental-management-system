import streamlit as st
from backend.rental_module import Rental
from file_handling.rental_storage import load_rentals, save_rental

def show_rental_page():
    st.header("Rental Management")
    st.caption("Week 1: basic rental record setup. Booking and return workflow will be added in later weeks.")

    with st.form("moeid_rental_form"):
        rental_id = st.text_input("Rental ID")
        customer_id = st.text_input("Customer ID")
        vehicle_id = st.text_input("Vehicle ID")
        status = st.selectbox("Rental Status", list(Rental.VALID_STATUSES))
        submitted = st.form_submit_button("Save Rental Record")

    if submitted:
        if not all([rental_id.strip(), customer_id.strip(), vehicle_id.strip()]):
            st.error("Please enter all IDs.")
        else:
            try:
                rental = Rental(rental_id, customer_id, vehicle_id, status)
                save_rental(rental.to_dict())
                st.success("Rental record saved successfully.")
            except Exception as error:
                st.error(str(error))

    st.subheader("Rental History")
    records = load_rentals()
    if records:
        st.dataframe(records, use_container_width=True)
    else:
        st.info("No rental records found.")
