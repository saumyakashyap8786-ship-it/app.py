import streamlit as st import requests from streamlit_lottie import st_lottie

st.set_page_config(page_title="Doraemon Magic App", page_icon="🐱")

def load_lottieurl(url): r = requests.get(url) if r.status_code != 200: return None return r.json()

doraemon_anim = load_lottieurl("")

st.title("Doraemon Magic World! ✨") st.subheader("Namaste! Main hoon Doraemon!")

if doraemon_anim: st_lottie(doraemon_anim, height=400, key="doraemon") else: st.write("Doraemon pocket se nikal raha hai...")

user_name = st.text_input("Apna naam likho:")

if st.button("Magic Gadget Dekho!"): if user_name: st.balloons() st.success(f"Arre {user_name}! Doraemon ne tumhare liye 'Anywhere Door' khol diya hai! 🚪✨") else: st.warning("Pehle apna naam toh likho!")
