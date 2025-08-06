import streamlit as st
import requests

st.title("E-Commerce Module Demo")

st.header("Product Recommendations")
user_id = st.number_input("Enter User ID", min_value=1, value=1)

if st.button("Get Recommendations"):
    # TODO: Replace with actual API endpoint
    response = requests.get(f"http://localhost:8000/api/recommendations?userId={user_id}")
    recommendations = response.json().get('data', [])
    st.write("Recommendations:", recommendations)

st.header("Customer Dashboard")
# TODO: Add dashboard visualization
st.write("Customer data will be displayed here.")
