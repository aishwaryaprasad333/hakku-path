import streamlit as st

st.set_page_config(
    page_title="Human Rights Awareness",
    page_icon="⚖️",
    layout="wide"
)

st.title("⚖️ HUMAN RIGHTS AWARENESS")
st.subheader("Know Your Rights. Protect Your Future.")

st.write("""
Welcome to our Human Rights Awareness application.
Learn about fundamental rights, legal awareness,
important laws and how to seek help.
""")

menu = st.sidebar.selectbox(
    "Select a Section",
    [
        "Home",
        "Fundamental Rights",
        "Women Rights",
        "Children Rights",
        "Consumer Rights",
        "Legal Awareness",
        "Emergency Helplines",
        "About Us"
    ]
)

if menu == "Home":
    st.header("Welcome")
    st.info("Everyone deserves equality, dignity and justice.")
    st.write("Explore the sections to understand your legal rights.")

elif menu == "Fundamental Rights":
    st.header("Fundamental Rights")
    st.write("Rights guaranteed by the Constitution of India.")
    rights = {
        "Right to Equality": "Equality before the law.",
        "Right to Freedom": "Freedom of speech and expression, subject to constitutional restrictions.",
        "Right against Exploitation": "Protection against human trafficking and forced labour.",
        "Right to Freedom of Religion": "Freedom of conscience and religion.",
        "Cultural and Educational Rights": "Protection of cultural and educational interests.",
        "Right to Constitutional Remedies": "Right to approach courts to protect fundamental rights."
    }
    for title, description in rights.items():
        st.subheader(title)
        st.write(description)

elif menu == "Women Rights":
    st.header("Women's Rights")
    st.write("""
    - Protection against domestic violence.
    - Equal opportunities.
    - Protection against workplace harassment.
    - Legal support and access to justice.
    """)

elif menu == "Children Rights":
    st.header("Children's Rights")
    st.write("""
    - Right to education.
    - Protection against child labour.
    - Protection against abuse and exploitation.
    - Right to health and development.
    """)

elif menu == "Consumer Rights":
    st.header("Consumer Rights")
    st.write("""
    - Right to safety.
    - Right to information.
    - Right to choose.
    - Right to be heard.
    - Right to seek redressal.
    - Right to consumer awareness.
    """)

elif menu == "Legal Awareness":
    st.header("Legal Awareness")
    st.write("""
    Understand laws, know your rights and learn
    how to approach the appropriate legal authorities.
    """)
    st.warning("This application provides general legal awareness, not legal advice.")

elif menu == "Emergency Helplines":
    st.header("Important Helpline Numbers")
    st.write("Emergency: 112")
    st.write("Women Helpline: 181")
    st.write("Child Helpline: 1098")

elif menu == "About Us":
    st.header("About Our Project")
    st.write("""
    Project: Human Rights Awareness with Legal Systems

    Developed by: Engineering Students

    Objective: To spread legal awareness and
    help people understand their fundamental rights.
    """)

st.divider()
st.caption("Human Rights Awareness Project | India")