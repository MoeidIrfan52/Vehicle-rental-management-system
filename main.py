
import streamlit as st

from frontend.vehicle_ui import show_vehicle_ui
from frontend.customer_ui import show_customer_ui
from frontend.rental_ui import show_rental_ui

st.set_page_config(
    page_title="Vehicle Rental Management System",
    page_icon="🚗",
    layout="wide"
)

st.title("Vehicle Rental Management System")

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Module",
    ["Dashboard", "Vehicle Management", "Customer Management", "Rental Booking"]
)

if page == "Dashboard":
    st.header("Welcome to Vehicle Rental Management System")
    st.write("Manage vehicles, customers and rental bookings from one place.")

elif page == "Vehicle Management":
    show_vehicle_ui()

elif page == "Customer Management":
    show_customer_ui()

elif page == "Rental Booking":
    show_rental_ui()
