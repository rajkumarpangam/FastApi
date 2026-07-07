
import streamlit as st
import requests
 
API = "http://127.0.0.1:8000"
STATUSES = ["Applied", "Interview Scheduled", "Selected", "Rejected"]
 
st.title("Interview Application Tracker")
 
menu = st.sidebar.selectbox("Menu", ["View Applications", "Add Application", "Update Status", "Delete Application"])
 
# ----------------------------------
# VIEW APPLICATIONS
# ----------------------------------
 
if menu == "View Applications":
    st.header("All Applications")
 
    apps = requests.get(f"{API}/applications").json()
 
    if len(apps) == 0:
        st.warning("No applications found.")
    else:
        for app in apps:
            st.write("----------------------------------")
            st.write("ID      :", app["id"])
            st.write("Company :", app["company_name"])
            st.write("Role    :", app["role"])
            st.write("Status  :", app["status"])
 
# ----------------------------------
# ADD APPLICATION
# ----------------------------------
 
elif menu == "Add Application":
    st.header("Add Application")
 
    company = st.text_input("Company Name")
    role    = st.text_input("Role")
    status  = st.selectbox("Status", STATUSES)
 
    if st.button("Add"):
        response = requests.post(f"{API}/applications", json={
            "company_name": company,
            "role": role,
            "status": status
        })
        st.success(response.json()["message"])
 
# ----------------------------------
# UPDATE STATUS
# ----------------------------------
 
elif menu == "Update Status":
    st.header("Update Status")
 
    app_id     = st.number_input("Application ID", min_value=1, step=1)
    new_status = st.selectbox("New Status", STATUSES)
 
    if st.button("Update"):
        response = requests.put(f"{API}/applications/{app_id}", json={
            "company_name": "",
            "role": "",
            "status": new_status
        })
        st.success(response.json()["message"])
 
# ----------------------------------
# DELETE APPLICATION
# ----------------------------------
 
elif menu == "Delete Application":
    st.header("Delete Application")
 
    app_id = st.number_input("Application ID", min_value=1, step=1)
 
    if st.button("Delete"):
        response = requests.delete(f"{API}/applications/{app_id}")
        st.success(response.json()["message"])