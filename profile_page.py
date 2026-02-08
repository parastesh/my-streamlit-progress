# profile_page.py
import streamlit as st
import json
import os

PROFILE_FILE = "profiles.json"


 


# ---------------------------
# Load & Save Profiles
# ---------------------------
def load_profiles():
    if not os.path.exists(PROFILE_FILE):
        with open(PROFILE_FILE, "w") as f:
            json.dump({}, f)
    with open(PROFILE_FILE, "r") as f:
        return json.load(f)

def save_profiles(profiles):
    with open(PROFILE_FILE, "w") as f:
        json.dump(profiles, f, indent=4)

# ---------------------------
# Profile Page
# ---------------------------
def profile_page(username):
    st.title(f"🌟 Profile of {username}")
    profiles = load_profiles()
    user_profile = profiles.get(username, {})

    st.subheader("General Info")
    dob = st.date_input("Date of Birth", value=user_profile.get("dob"))
    hobbies = [
        st.text_input(f"Hobby {i+1}", value=user_profile.get("hobbies", [""]*3)[i])
        for i in range(3)
    ]
    routine = st.text_area("Typical Day / Week", value=user_profile.get("routine", ""))
    interesting_info = st.text_area("Interesting Info", value=user_profile.get("interesting", ""))

    if st.button("Save Profile"):
        profiles[username] = {
            "dob": str(dob),
            "hobbies": hobbies,
            "routine": routine,
            "interesting": interesting_info
        }
        save_profiles(profiles)
        st.success("Profile saved!")

    # ---------------------------
    # Tabs for hobbies
    # ---------------------------
    st.subheader("Hobby Pages")
    tabs = st.tabs([f"Hobby {i+1}" for i in range(3)])
    for i, tab in enumerate(tabs):
        with tab:
            st.write(f"### {hobbies[i]}")
            st.write("Here you can add content, links, articles, or images related to this hobby.")
            st.write("Example: favorite sites, videos, or personal notes.")

# ---------------------------
# Main App (Assuming Login)
# ---------------------------
username = st.session_state.get("user", "guest")
profile_page(username)
