
import streamlit as st
import pandas as pd

from backend.customer_module import Customer
from file_handling.customer_storage import (
    load_customers,
    add_customer,
    update_customer,
    delete_customer,
    search_customers,
    get_customer_rental_history
)


def show_customer_ui():
    st.header("Customer Management")

    add_tab, manage_tab, history_tab = st.tabs([
        "Register Customer",
        "Manage / Search",
        "Rental History"
    ])

    # Register Customer
    with add_tab:
        with st.form("customer_add_form"):
            customer_id = st.text_input("Customer ID")
            name = st.text_input("Full Name")
            phone = st.text_input("Phone")
            email = st.text_input("Email")
            notes = st.text_area("Additional Notes")

            submitted = st.form_submit_button("Register Customer")

        if submitted:
            try:
                add_customer(
                    Customer(customer_id, name, phone, email, notes)
                )
                st.success("Customer registered successfully.")
                st.rerun()

            except Exception as error:
                st.error(str(error))

    # Manage / Search Customers
    with manage_tab:
        query = st.text_input(
            "Search by ID, name, phone or email"
        )

        customers = search_customers(query)

        if customers:
            st.dataframe(
                pd.DataFrame([c.to_dict() for c in customers]),
                use_container_width=True
            )

            selected = st.selectbox(
                "Select Customer ID",
                [c.customer_id for c in customers],
                key="customer_manage_id"
            )

            current = next(
                c for c in customers
                if c.customer_id == selected
            )

            with st.form("customer_update_form"):
                new_name = st.text_input("Full Name", current.name)
                new_phone = st.text_input("Phone", current.phone)
                new_email = st.text_input("Email", current.email)
                new_notes = st.text_area("Additional Notes", current.notes)

                update = st.form_submit_button("Update Customer")

            if update:
                try:
                    update_customer(
                        selected,
                        {
                            "name": new_name,
                            "phone": new_phone,
                            "email": new_email,
                            "notes": new_notes
                        }
                    )

                    st.success("Customer updated successfully.")
                    st.rerun()

                except Exception as error:
                    st.error(str(error))

            if st.button("Delete Selected Customer"):
                try:
                    delete_customer(selected)
                    st.success("Customer deleted successfully.")
                    st.rerun()

                except Exception as error:
                    st.error(str(error))

        else:
            st.info("No matching customers found.")

    # Customer Rental History
    with history_tab:
        customers = load_customers()

        if customers:
            customer_id = st.selectbox(
                "Select Customer ID",
                [c.customer_id for c in customers],
                key="history_customer_id"
            )

            history = get_customer_rental_history(customer_id)

            if history:
                st.dataframe(
                    pd.DataFrame(history),
                    use_container_width=True
                )
            else:
                st.info("No rental history for this customer.")

        else:
            st.info("Register a customer first.")
