
import streamlit as st
from datetime import date

#BACKGROUND COLOR CSS
st.markdown("""
<style>
.stApp {
    background-color: #00FFFF;
}
</style>
""", unsafe_allow_html=True)

#CSS FOR BUTTON STYLING
st.markdown("""
<style>
.stButton > button {
    background-color: #ff4b8b;
    color: white;
    border-radius: 20px;
    font-size: 22px;
    transition: all 0.3s;
}

.stButton > button:hover {
    background-color: #ff6aa3;
    transform: scale(1.05);
}
</style>
""", unsafe_allow_html=True)
#CSS ENDS


st.set_page_config(
    page_title="For My Lady ❤️",
    page_icon="❤️",
    layout="centered"
)

st.title("❤️ For My Lady ❤️")

st.write("""
Every day with you is special.

I made this little website just for you Nani.
""")
st.image("Nani.jpg", use_container_width=True)
st.divider()

if st.button("Click Me 🩵", type="primary"):
    st.balloons()

    st.success("""
    My little miss "delete-messages-natingnating"
    You make my days brighter and my world better.

    ❤️
    """)
    

today = date.today()
anniversary = date(2026, 12, 21)

days_left = (anniversary - today).days

st.metric("Days Until Leave ❤️", days_left)
