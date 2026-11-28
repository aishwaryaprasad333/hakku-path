
import streamlit as st

# ==========================================
# HAKKU PATH - HUMAN RIGHTS AWARENESS
# ==========================================

st.set_page_config(
    page_title="Hakku Path",
    page_icon="⚖️",
    layout="wide"
)

# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>
.main {
    background-color: #f7f8fc;
}
h1 {
    color: #243b64;
}
h2, h3 {
    color: #34527a;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------

st.title("⚖️ HAKKU PATH")
st.subheader("Human Rights Awareness Platform")

st.markdown(
    "**Know Your Rights | Understand the Law | Build Awareness**"
)

st.write("""
Hakku Path is an educational platform designed to spread
awareness about human rights, constitutional rights,
women's rights, children's rights and important Indian laws.
""")

st.divider()

# ---------------- NAVIGATION ----------------

menu = st.sidebar.selectbox(
    "Select a Section",
    [
        "Home",
        "Six Fundamental Rights",
        "Women's Rights",
        "Children's Rights",
        "Legal Awareness",
        "Human Rights Awareness Quiz",
        "About Us"
    ]
)

# ==========================================
# HOME
# ==========================================

if menu == "Home":

    st.header("Welcome to Hakku Path!")

    st.write("""
    Everyone deserves dignity, equality, freedom and justice.

    Human rights are basic rights and freedoms that belong
    to every person.
    """)

    st.subheader("Our Main Objectives")

    st.markdown("""
    - Spread awareness about human rights.
    - Explain the six Fundamental Rights of India.
    - Educate people about women's rights.
    - Create awareness about children's rights.
    - Provide information about important Indian laws.
    - Test knowledge through interactive quizzes.
    """)

    st.subheader("Explore Our Sections")

    col1, col2 = st.columns(2)

    with col1:
        st.info("⚖️ Six Fundamental Rights")
        st.info("👩 Women's Rights")
        st.info("👧 Children's Rights")

    with col2:
        st.info("📚 Legal Awareness")
        st.info("📝 Interactive Quiz")
        st.info("ℹ️ About Us")

    st.success("Knowledge of rights is the first step towards justice.")

# ==========================================
# SIX FUNDAMENTAL RIGHTS
# ==========================================

elif menu == "Six Fundamental Rights":

    st.header("The Six Fundamental Rights of India")

    st.write("""
    Part III of the Indian Constitution (Articles 12–35)
    contains the Fundamental Rights.
    """)

    rights = [
        (
            "1. Right to Equality",
            "Articles 14–18",
            """
            - Article 14: Equality before law.
            - Article 15: Prohibition of discrimination.
            - Article 16: Equality of opportunity in public employment.
            - Article 17: Abolition of untouchability.
            - Article 18: Abolition of titles.

            This right ensures equal treatment under the law.
            """
        ),
        (
            "2. Right to Freedom",
            "Articles 19–22 and Article 21A",
            """
            - Article 19: Six freedoms, including speech and expression.
            - Article 20: Protection in respect of conviction for offences.
            - Article 21: Protection of life and personal liberty.
            - Article 21A: Free and compulsory education for children aged 6–14.
            - Article 22: Protection against certain forms of arrest and detention.

            These rights protect individual liberty and freedom,
            subject to constitutional restrictions.
            """
        ),
        (
            "3. Right Against Exploitation",
            "Articles 23–24",
            """
            - Article 23: Prohibits human trafficking and forced labour.
            - Article 24: Prohibits employment of children below 14
              in factories, mines and hazardous employment.

            This right protects people from exploitation.
            """
        ),
        (
            "4. Right to Freedom of Religion",
            "Articles 25–28",
            """
            - Article 25: Freedom of conscience and religion.
            - Article 26: Freedom to manage religious affairs.
            - Article 27: Freedom from taxes for promotion of a particular religion.
            - Article 28: Freedom regarding religious instruction in certain institutions.

            These freedoms are subject to constitutional limitations.
            """
        ),
        (
            "5. Cultural and Educational Rights",
            "Articles 29–30",
            """
            - Article 29: Protection of interests of sections of citizens
              with distinct language, script or culture.
            - Article 30: Rights of religious and linguistic minorities
              to establish and administer educational institutions.

            These rights protect cultural identity and educational interests.
            """
        ),
        (
            "6. Right to Constitutional Remedies",
            "Article 32",
            """
            - Article 32: Right to approach the Supreme Court
              for enforcement of Fundamental Rights.
            - Courts can issue constitutional writs to protect rights.

            Dr. B. R. Ambedkar described Article 32 as the
            heart and soul of the Constitution.
            """
        )
    ]

    for title, articles, explanation in rights:
        with st.expander(title):
            st.subheader(articles)
            st.markdown(explanation)

    st.success("All six Fundamental Rights are covered!")

# ==========================================
# WOMEN'S RIGHTS
# ==========================================

elif menu == "Women's Rights":

    st.header("Women's Rights in India")

    st.write("""
    Women have constitutional rights and legal protections
    to ensure equality, dignity, safety and opportunities.
    """)

    st.subheader("Important Rights")

    st.markdown("""
    1. Right to Equality.
    2. Right against discrimination.
    3. Right to education.
    4. Right to equal opportunity.
    5. Protection against domestic violence.
    6. Protection against workplace sexual harassment.
    7. Maternity-related legal protections.
    8. Right to participate in public life.
    """)

    st.subheader("Important Laws")

    st.markdown("""
    - Protection of Women from Domestic Violence Act, 2005.
    - Sexual Harassment of Women at Workplace Act, 2013.
    - Dowry Prohibition Act, 1961.
    - Maternity Benefit Act, 1961, as amended.
    """)

    st.info(
        "Constitutional Articles 14, 15 and 16 "
        "are important for equality and non-discrimination."
    )

# ==========================================
# CHILDREN'S RIGHTS
# ==========================================

elif menu == "Children's Rights":

    st.header("Children's Rights in India")

    st.write("""
    Every child deserves education, protection, health,
    dignity and opportunities to develop.
    """)

    st.subheader("Important Rights")

    st.markdown("""
    - Right to Education.
    - Right to equality.
    - Right to protection from exploitation.
    - Right to protection from abuse.
    - Right to development.
    - Right to care and dignity.
    """)

    st.subheader("Important Constitutional Articles")

    st.markdown("""
    - Article 21A: Free and compulsory education for ages 6–14.
    - Article 24: Protection against certain forms of child labour.
    - Article 39(e): Protection of the health and strength of workers
      and children from abuse.
    - Article 39(f): Opportunities for children to develop
      in a healthy manner and in conditions of freedom and dignity.
    """)

    st.subheader("Important Laws")

    st.markdown("""
    - Right of Children to Free and Compulsory Education Act, 2009.
    - Protection of Children from Sexual Offences Act, 2012.
    - Juvenile Justice (Care and Protection of Children) Act, 2015.
    - Child and Adolescent Labour (Prohibition and Regulation) Act, 1986.
    """)

# ==========================================
# LEGAL AWARENESS
# ==========================================

elif menu == "Legal Awareness":

    st.header("Legal Awareness in India")

    st.write("""
    Legal awareness means understanding laws, rights,
    responsibilities and available legal protections.
    """)

    st.subheader("Important Indian Laws")

    laws = {
        "Right to Information Act, 2005":
        "Allows citizens to request information from public authorities, subject to legal exemptions.",

        "Consumer Protection Act, 2019":
        "Protects consumers against unfair trade practices and provides consumer dispute redressal mechanisms.",

        "Protection of Women from Domestic Violence Act, 2005":
        "Provides legal protection and remedies for women facing domestic violence.",

        "POCSO Act, 2012":
        "Protects children from sexual offences.",

        "Right to Education Act, 2009":
        "Provides for free and compulsory elementary education for children aged 6–14.",

        "Sexual Harassment of Women at Workplace Act, 2013":
        "Provides protection against sexual harassment at the workplace."
    }

    for law, description in laws.items():
        with st.expander(law):
            st.write(description)

    st.warning(
        "This platform provides general educational information, "
        "not personalized legal advice."
    )

    st.subheader("Where to Seek Legal Help")

    st.write("""
    The National Legal Services Authority (NALSA) works
    to provide legal services and legal aid to eligible people.

    Official website:
    https://nalsa.gov.in/
    """)

# ==========================================
# HUMAN RIGHTS AWARENESS QUIZ
# ==========================================

elif menu == "Human Rights Awareness Quiz":

    st.header("📝 Human Rights Awareness Quiz")

    st.write("""
    Welcome to the Hakku Path Quiz!

    Test your knowledge of Fundamental Rights,
    Women's Rights, Children's Rights and Indian laws.
    """)

    questions = [
        {
            "q": "1. Which document guarantees Fundamental Rights in India?",
            "options": [
                "Indian Constitution",
                "School Handbook",
                "Newspaper",
                "Driving Licence"
            ],
            "answer": "Indian Constitution",
            "explanation": "The Constitution of India guarantees Fundamental Rights."
        },
        {
            "q": "2. Which Article provides the Right to Equality?",
            "options": [
                "Article 14",
                "Article 21",
                "Article 32",
                "Article 51"
            ],
            "answer": "Article 14",
            "explanation": "Article 14 guarantees equality before law and equal protection of laws."
        },
        {
            "q": "3. Which Article protects life and personal liberty?",
            "options": [
                "Article 14",
                "Article 19",
                "Article 21",
                "Article 25"
            ],
            "answer": "Article 21",
            "explanation": "Article 21 protects life and personal liberty."
        },
        {
            "q": "4. Which Article provides education for children aged 6–14?",
            "options": [
                "Article 15",
                "Article 21A",
                "Article 24",
                "Article 32"
            ],
            "answer": "Article 21A",
            "explanation": "Article 21A provides free and compulsory education for children aged 6–14."
        },
        {
            "q": "5. Which right prohibits human trafficking and forced labour?",
            "options": [
                "Right to Equality",
                "Right Against Exploitation",
                "Right to Religion",
                "Cultural Rights"
            ],
            "answer": "Right Against Exploitation",
            "explanation": "Articles 23–24 protect people against certain forms of exploitation."
        },
        {
            "q": "6. Which Articles deal with freedom of religion?",
            "options": [
                "Articles 14–18",
                "Articles 19–22",
                "Articles 25–28",
                "Articles 29–30"
            ],
            "answer": "Articles 25–28",
            "explanation": "Articles 25–28 provide freedom of religion."
        },
        {
            "q": "7. Which Article allows people to approach the Supreme Court to enforce Fundamental Rights?",
            "options": [
                "Article 17",
                "Article 21",
                "Article 32",
                "Article 40"
            ],
            "answer": "Article 32",
            "explanation": "Article 32 provides the right to constitutional remedies."
        },
        {
            "q": "8. Which Act protects women from domestic violence?",
            "options": [
                "RTI Act",
                "Domestic Violence Act, 2005",
                "RTE Act",
                "Consumer Protection Act"
            ],
            "answer": "Domestic Violence Act, 2005",
            "explanation": "The Protection of Women from Domestic Violence Act was passed in 2005."
        },
        {
            "q": "9. What does POCSO stand for?",
            "options": [
                "Protection of Children from Sexual Offences",
                "Protection of Citizens and Social Organisations",
                "Public Organisation Safety Council",
                "Protection of Civil and Social Order"
            ],
            "answer": "Protection of Children from Sexual Offences",
            "explanation": "POCSO is the Protection of Children from Sexual Offences Act, 2012."
        },
        {
            "q": "10. What does RTI stand for?",
            "options": [
                "Right to Information",
                "Right to Identity",
                "Right to Income",
                "Right to Inspection"
            ],
            "answer": "Right to Information",
            "explanation": "RTI stands for Right to Information."
        },
        {
            "q": "11. Which Act provides free and compulsory education for children aged 6–14?",
            "options": [
                "RTE Act, 2009",
                "RTI Act, 2005",
                "POCSO Act, 2012",
                "Dowry Prohibition Act"
            ],
            "answer": "RTE Act, 2009",
            "explanation": "The Right of Children to Free and Compulsory Education Act was passed in 2009."
        },
        {
            "q": "12. Which Articles protect cultural and educational rights?",
            "options": [
                "Articles 14–18",
                "Articles 23–24",
                "Articles 25–28",
                "Articles 29–30"
            ],
            "answer": "Articles 29–30",
            "explanation": "Articles 29–30 protect cultural and educational interests."
        }
    ]

    if "quiz_result" not in st.session_state:
        st.session_state.quiz_result = None

    with st.form("hakku_path_quiz"):

        st.subheader("Enter Your Name")

        student_name = st.text_input(
            "Your Name",
            placeholder="Enter your name"
        )

        st.divider()

        selected_answers = []

        for i, question in enumerate(questions):

            st.markdown(f"**{question['q']}**")

            selected = st.radio(
                "Choose your answer:",
                question["options"],
                index=None,
                key=f"quiz_question_{i}",
                label_visibility="collapsed"
            )

            selected_answers.append(selected)

            st.divider()

        submitted = st.form_submit_button(
            "Submit My Quiz",
            use_container_width=True
        )

        if submitted:

            if not student_name.strip():
                st.error("Please enter your name.")

            elif any(answer is None for answer in selected_answers):
                st.error("Please answer all 12 questions before submitting.")

            else:

                score = sum(
                    1 for i, answer in enumerate(selected_answers)
                    if answer == questions[i]["answer"]
                )

                st.session_state.quiz_result = {
                    "name": student_name.strip(),
                    "score": score,
                    "answers": selected_answers
                }

    # ---------------- QUIZ RESULT ----------------

    if st.session_state.quiz_result is not None:

        result = st.session_state.quiz_result

        st.divider()
        st.header("Your Quiz Result")

        st.subheader(f"Well done, {result['name']}!")

        score = result["score"]

        st.metric(
            "Your Score",
            f"{score} / {len(questions)}"
        )

        percentage = (score / len(questions)) * 100

        st.progress(percentage / 100)

        st.write(f"Percentage: {percentage:.1f}%")

        if percentage >= 80:
            st.success("Excellent! You have a strong understanding of human rights.")

        elif percentage >= 50:
            st.info("Good effort! Keep learning about your rights.")

        else:
            st.warning("Keep practising! Learning your rights is important.")

        st.subheader("Answer Review")

        for i, question in enumerate(questions):

            user_answer = result["answers"][i]
            correct_answer = question["answer"]

            if user_answer == correct_answer:
                st.success(f"Q{i+1}: Correct! {correct_answer}")
            else:
                st.error(
                    f"Q{i+1}: Your answer: {user_answer} | "
                    f"Correct answer: {correct_answer}"
                )

            st.caption(question["explanation"])

        if st.button("Retake Quiz", use_container_width=True):
            st.session_state.quiz_result = None
            st.rerun()

# ==========================================
# ABOUT US
# ==========================================

elif menu == "About Us":

    st.header("About Hakku Path")

    st.subheader("Our Project")

    st.write("""
    Hakku Path is a Human Rights Awareness project developed
    as part of a community-based academic activity.

    The main purpose is to educate people about their
    constitutional rights, legal protections and responsibilities.
    """)

    st.subheader("Our Vision")

    st.write("""
    To create an informed society where everyone understands
    their rights and knows the importance of equality,
    freedom, dignity and justice.
    """)

    st.subheader("Our Mission")

    st.markdown("""
    - Spread human rights awareness.
    - Make legal information easier to understand.
    - Encourage education about constitutional rights.
    - Promote equality and social responsibility.
    """)

    st.subheader("Developed By")

    st.write("Team Hakku Path")
    st.write("Community-Based Project")
    st.write("Human Rights Awareness")

    st.info("Learn your rights. Share awareness. Build a better society.")

# ---------------- FOOTER ----------------

st.divider()

st.markdown(
    "<center>⚖️ Hakku Path | Human Rights Awareness "
    "| Educational Project</center>",
    unsafe_allow_html=True
)
