import streamlit as st
import hashlib
import json
import os
from profile_page import profile_page


USERS_FILE = "users.json"


# ---------------------------
# FUNCTIONS
# ---------------------------
def hash_password(password: str) -> str:
    return hashlib.md5(password.encode()).hexdigest()

def load_users():
    if not os.path.exists(USERS_FILE):
        with open(USERS_FILE, "w") as f:
            json.dump({}, f)
    with open(USERS_FILE, "r") as f:
        return json.load(f)

def save_users(users):
    with open(USERS_FILE, "w") as f:
        json.dump(users, f)

# ---------------------------
# LOGIN
# ---------------------------
def login():
    st.title("🔐 Login")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        users = load_users()
        if username in users:
            if hash_password(password) == users[username]:
                st.session_state["authenticated"] = True
                st.session_state["user"] = username
                st.success("Login successful")
                st.rerun()
            else:
                st.error("Wrong password")
        else:
            st.error("User not found")

# ---------------------------
# REGISTER
# ---------------------------
def register():
    st.title("📝 Register")
    new_username = st.text_input("Choose a username")
    new_password = st.text_input("Choose a password", type="password")

    if st.button("Register"):
        users = load_users()
        if new_username in users:
            st.error("Username already exists")
        else:
            users[new_username] = hash_password(new_password)
            save_users(users)
            st.success("User registered! You can now login.")

# ---------------------------
# LOGOUT
# ---------------------------
def logout():
    st.session_state.clear()
    st.rerun()

# ---------------------------
# APP FLOW
# ---------------------------
if "authenticated" not in st.session_state:
    st.warning("Please login first")
    st.session_state["authenticated"] = False

menu = ["Login", "Register"]
choice = st.sidebar.selectbox("Menu", menu)

if not st.session_state["authenticated"]:
    st.warning("Please login first")
    if choice == "Login":
        login()
    else:
        register()
    st.stop()

# ---------------------------
# MAIN APP (Protected)
# ---------------------------
st.sidebar.success(f"Logged in as {st.session_state['user']}")
if st.sidebar.button("Logout"):
    logout()

st.title("🚀 Streamlit App (Protected)")
st.write("Only logged-in users can see this.")



username = st.session_state["user"]
profile_page(username)