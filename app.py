import streamlit as st

from chatbot import get_response
from database import (
    create_table,
    add_donor,
    search_donors,
    get_donor_count
)

# Page configuration
st.set_page_config(
    page_title="Smart Blood Donation System",
    page_icon="🩸",
    layout="wide"
)

# Initialize database
create_table()

# Application heading
st.title("🩸 Smart Blood Donation and Management System")
st.caption("An AI-assisted healthcare coordination prototype")

# Sidebar navigation
st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select a section",
    [
        "Home",
        "AI Chatbot",
        "Donor Registration",
        "Find Donors",
        "About Project"
    ]
)

st.sidebar.metric(
    "Registered Donors",
    get_donor_count()
)

# HOME PAGE
if page == "Home":

    st.header("Welcome to Smart Blood Donation")

    st.write("""
    Our project aims to simplify blood donation coordination
    through a digital platform and an intelligent chatbot.
    """)

    col1, col2, col3 = st.columns(3)

    col1.metric("Main Modules", "3")
    col2.metric("Database", "SQLite")
    col3.metric("Chatbot", "ML-based")

    st.subheader("Project Objectives")

    st.write("""
    - Improve access to blood donation information.
    - Provide an interactive chatbot.
    - Maintain registered donor records.
    - Help users search consenting donors by city and blood group.
    """)

    st.info(
        "This is an educational prototype, not a medical "
        "or emergency blood donation service."
    )


# CHATBOT PAGE
elif page == "AI Chatbot":

    st.header("🤖 Blood Donation Assistant")

    st.write(
        "Ask questions about blood groups, eligibility "
        "and blood donation preparation."
    )

    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Display previous messages
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.write(message["content"])

    # User input
    user_input = st.chat_input(
        "Ask your question here..."
    )

    if user_input:

        st.session_state.messages.append({
            "role": "user",
            "content": user_input
        })

        response = get_response(user_input)

        st.session_state.messages.append({
            "role": "assistant",
            "content": response
        })

        st.rerun()

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()


# DONOR REGISTRATION PAGE
elif page == "Donor Registration":

    st.header("📝 Donor Registration")

    st.warning(
        "Use fictional information for testing. "
        "Do not enter real personal information in this prototype."
    )

    with st.form("donor_registration"):

        name = st.text_input("Full Name")

        blood_group = st.selectbox(
            "Select Blood Group",
            [
                "A+", "A-", "B+", "B-",
                "AB+", "AB-", "O+", "O-"
            ]
        )

        city = st.text_input("City")

        contact = st.text_input("Contact Number")

        consent = st.checkbox(
            "I consent to sharing my contact details "
            "in donor search results."
        )

        submit = st.form_submit_button(
            "Register Donor"
        )

    if submit:

        digits = (
            contact.strip()
            .replace("+", "")
            .replace("-", "")
            .replace(" ", "")
        )

        if not name.strip() or not city.strip():
            st.error("Please fill in all required fields.")

        elif not digits.isdigit() or len(digits) < 7:
            st.error("Please enter a valid contact number.")

        else:

            add_donor(
                name.strip(),
                blood_group,
                city.strip(),
                contact.strip(),
                consent
            )

            st.success(
                "Donor registered successfully!"
            )


# FIND DONORS PAGE
elif page == "Find Donors":

    st.header("🔍 Search Blood Donors")

    st.warning(
        "This search does not verify donor availability "
        "or medical compatibility."
    )

    blood_group = st.selectbox(
        "Required Blood Group",
        [
            "A+", "A-", "B+", "B-",
            "AB+", "AB-", "O+", "O-"
        ]
    )

    city = st.text_input("Enter City")

    if st.button("Search Donors"):

        if not city.strip():

            st.error("Please enter a city.")

        else:

            donors = search_donors(
                blood_group,
                city.strip()
            )

            if donors:

                st.success(
                    f"{len(donors)} donor record(s) found."
                )

                for donor in donors:

                    with st.container(border=True):

                        st.write(
                            f"**Name:** {donor['name']}"
                        )

                        st.write(
                            f"**Blood Group:** {donor['blood_group']}"
                        )

                        st.write(
                            f"**City:** {donor['city']}"
                        )

                        st.write(
                            f"**Contact:** {donor['contact']}"
                        )

            else:

                st.info(
                    "No consenting donors found."
                )


# ABOUT PROJECT PAGE
elif page == "About Project":

    st.header("About the Project")

    st.write("""
    Smart Blood Donation and Management System using
    an AI Chatbot is an educational project designed
    to demonstrate how artificial intelligence and
    software technologies can support blood donation
    information and donor coordination.
    """)

    st.subheader("Technologies Used")

    st.markdown("""
    - Python
    - Streamlit
    - Machine Learning
    - Natural Language Processing techniques
    - TF-IDF Vectorization
    - Logistic Regression
    - SQLite Database
    """)

    st.subheader("Future Enhancements")

    st.markdown("""
    - Improved NLP and conversational capabilities.
    - Secure user authentication.
    - Donor availability management.
    - Administrative dashboard.
    - Privacy and security improvements.
    """)

    st.caption(
        "Version 1.0 | Academic demonstration project"
    )