import streamlit as st
from backend.customer_module import Customer
from file_handling.customer_storage import load_customers, save_customer

def show_customer_page():
    st.header("Customer Management")
    with st.form("arsal_customer_form"):
        customer_id = st.text_input("Customer ID")
        name = st.text_input("Full Name")
        phone = st.text_input("Phone Number")
        email = st.text_input("Email Address")
        submitted = st.form_submit_button("Save Customer")

    if submitted:
        customer = Customer(customer_id, name, phone, email)
        if not customer.is_valid():
            st.error("Enter all details and a valid email address.")
        else:
            try:
                save_customer(customer.to_dict())
                st.success("Customer saved successfully.")
            except Exception as error:
                st.error(str(error))

    st.subheader("Customer Records")
    records = load_customers()
    if records:
        st.dataframe(records, use_container_width=True)
    else:
        st.info("No customer records found.")
