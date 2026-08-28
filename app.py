import streamlit as st

st.set_page_config(page_title="Health & Wellness App", layout="wide")
st.title("🌿 Welcome to Your Health & Wellness Hub")

menu = ["Home", "Health Advice", "Reels", "Kids Zone", "Community Chat"]
choice = st.sidebar.selectbox("Navigation", menu)

if choice == "Home":
    st.write("### 🏠 Hello! How are you feeling today?")
    st.write("Welcome to your all-in-one health, wellness, and entertainment app!")
    st.write("Use the sidebar to navigate through daily health advice, upload reels, play games, or chat with others.")

elif choice == "Health Advice":
    st.write("### 🍎 Personalized Health & Energy Advice")
    energy = st.slider("How energetic are you feeling today?", 1, 10, 5)
    food = st.text_input("What did you eat today?")
    if st.button("Get Health Tips"):
        st.success(f"Great! With energy level {energy}, make sure to stay hydrated and take balanced meals.")

elif choice == "Reels":
    st.write("### 🎬 Watch & Share Reels")
    st.info("Reels section is coming soon!")

elif choice == "Kids Zone":
    st.write("### 🎮 Fun & Learning for Kids")
    st.info("Interactive kids games and stories will appear here.")

elif choice == "Community Chat":
    st.write("### 💬 Community & Voice Rooms")
    st.write("1. 🧘 Morning Yoga Room (3 users)")
    st.button("Join Room 1")
    st.write("2. 🥗 Healthy Eating Discussion (5 users)")
    st.button("Join Room 2")