import streamlit as st
import pandas as pd
from backend.customer_module import Customer
from file_handling.customer_storage import (
    load_customers, add_customer, update_customer, delete_customer
)

def show_customer_ui():
    st.header("Customer Management")
    add_tab, manage_tab = st.tabs(["Register Customer", "Manage Customers"])

    with add_tab:
        with st.form("customer_add_form"):
            customer_id = st.text_input("Customer ID")
            name = st.text_input("Full Name")
            phone = st.text_input("Phone")
            email = st.text_input("Email")
            submitted = st.form_submit_button("Register Customer")
        if submitted:
            try:
                add_customer(Customer(customer_id, name, phone, email))
                st.success("Customer registered successfully.")
            except Exception as error:
                st.error(str(error))

    with manage_tab:
        customers = load_customers()
        if customers:
            st.dataframe(pd.DataFrame([c.to_dict() for c in customers]), use_container_width=True)
            selected = st.selectbox("Select Customer ID", [c.customer_id for c in customers])
            current = next(c for c in customers if c.customer_id == selected)
            with st.form("customer_update_form"):
                new_name = st.text_input("Full Name", current.name)
                new_phone = st.text_input("Phone", current.phone)
                new_email = st.text_input("Email", current.email)
                update = st.form_submit_button("Update Customer")
            if update:
                try:
                    update_customer(selected, {"name": new_name, "phone": new_phone, "email": new_email})
                    st.success("Customer updated.")
                    st.rerun()
                except Exception as error:
                    st.error(str(error))
            if st.button("Delete Selected Customer"):
                try:
                    delete_customer(selected)
                    st.success("Customer deleted.")
                    st.rerun()
                except Exception as error:
                    st.error(str(error))
        else:
            st.info("No customers registered yet.")
