import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.title("🏥 Doctor Patient System (Single Table)")

if "user" not in st.session_state:
    st.session_state.user = None


menu = st.sidebar.selectbox("Menu", ["Register", "Login", "Dashboard"])

# ---------------- REGISTER ---------------- #
if menu == "Register":

    st.header("📝 Register User")

    name = st.text_input("Name")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")
    role = st.selectbox("Role", ["doctor", "patient"])

    specialization = None
    age = None

    if role == "doctor":
        specialization = st.text_input("Specialization")

    if role == "patient":
        age = st.number_input("Age", min_value=0)

    if st.button("Register"):

        res = requests.post(f"{API_URL}/register", json={
            "name": name,
            "email": email,
            "password": password,
            "role": role,
            "specialization": specialization,
            "age": age
        })

        st.json(res.json())


# ---------------- LOGIN ---------------- #
elif menu == "Login":

    st.header("🔐 Login")

    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Login"):

        res = requests.post(f"{API_URL}/login", json={
            "email": email,
            "password": password
        })

        data = res.json()

        if data["success"]:
            st.session_state.user = data["user"]
            st.success("Login Successful")
        else:
            st.error("Invalid credentials")


# ---------------- DASHBOARD ---------------- #
elif menu == "Dashboard":

    if not st.session_state.user:
        st.warning("Login first")
        st.stop()

    user = st.session_state.user

    st.subheader(f"Welcome {user['name']} ({user['role']})")

    # ---------------- DOCTOR ---------------- #
    if user["role"] == "doctor":

        st.header("👨‍⚕️ Doctor Panel")

        patient_id = st.text_input("Patient ID to Assign")

        if st.button("Assign Patient"):

            res = requests.post(f"{API_URL}/assign", json={
                "doctor_id": user["id"],
                "patient_id": patient_id
            })

            st.json(res.json())

    # ---------------- PATIENT ---------------- #
    else:

        st.header("🧑‍🦽 Patient Panel")

        st.info(f"Your Doctor ID: {user.get('doctor_id')}")

    # ---------------- USERS ---------------- #
    if st.button("Load Users"):

        res = requests.get(f"{API_URL}/users")
        st.json(res.json())