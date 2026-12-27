import streamlit as st
from datetime import date
from streamlit_calendar import calendar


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

# ==========================================
# SHARED EVENTS CALENDAR
# ==========================================


st.divider()

st.header("📅 Calendar 🩵")

st.write("""
Welcome to our special calendar!

Here we can keep track of:

❤️ Anniversaries
🎂 Birthdays
💌 Special memories
🎉 Upcoming events
🌸 Important dates
""")

# Create temporary event storage
if "events" not in st.session_state:
    st.session_state.events = []

# Event information
st.subheader("📌 Pin a Special Date")

event_title = st.text_input(
    "Event name",
    placeholder="e.g. Our Anniversary ❤️"
)

event_date = st.date_input(
    "Choose event date",
    key="calendar_event_date"
)

event_type = st.selectbox(
    "Event category",
    [
        "❤️ Anniversary",
        "🎂 Birthday",
        "💌 Special Memory",
        "🎉 Celebration",
        "📌 Other"
    ]
)

# Add event
if st.button("📌 Pin Event", type="primary"):

    if event_title.strip():

        new_event = {
            "title": f"{event_type} - {event_title}",
            "start": event_date.isoformat(),
            "allDay": True
        }

        st.session_state.events.append(new_event)

        st.success("Event pinned successfully! 🩵")

    else:
        st.warning("Please enter an event name.")

# Display calendar
st.subheader("🗓️ Our Calendar")

calendar_options = {
    "initialView": "dayGridMonth",
    "height": 550,
    "headerToolbar": {
        "left": "prev,next today",
        "center": "title",
        "right": "dayGridMonth,listMonth"
    }
}

calendar(
    events=st.session_state.events,
    options=calendar_options,
    key="our_shared_calendar"
)

# Display saved events
st.subheader("📌 Pinned Events")

for index, event in enumerate(st.session_state.events):

    st.write(
        f"📅 {event['start']} - {event['title']}"
    )

    if st.button(
        "🗑️ Delete",
        key=f"delete_event_{index}"
    ):
        st.session_state.events.pop(index)
        st.rerun()
