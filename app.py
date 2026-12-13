
import streamlit as st
from datetime import date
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

if st.button("Click Me ❤️"):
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