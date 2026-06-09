import streamlit as st

st.set_page_config(
    page_title="Deepraj Chowdhury",
    page_icon="🚀",
    layout="wide"
)

# -------------------------------
# Sidebar
# -------------------------------
st.sidebar.title("Deepraj Chowdhury")
st.sidebar.markdown("Software Engineer | AI Researcher")

menu = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Experience",
        "Education",
        "Projects",
        "Skills",
        "Patents",
        "Publications",
        "Achievements"
    ]
)

# -------------------------------
# Home
# -------------------------------
if menu == "Home":

    st.title("🚀 Deepraj Chowdhury")

    st.subheader("Software Engineer | AI Researcher | Inventor")

    col1, col2 = st.columns([3, 2])

    with col1:
        st.markdown("""
        ### About Me

        Electronics and Communication Engineering graduate from
        IIIT Naya Raipur with strong experience in:

        - Artificial Intelligence
        - Machine Learning
        - Computer Vision
        - Embedded Systems
        - Cybersecurity
        - XR / AR / VR Validation
        - Blockchain
        - Software Development

        Currently working as an Engineer (SDET) at Qualcomm India Pvt Ltd
        and actively contributing to AI, OpenCV, XR automation,
        robotics-based testing, and patent development.

        ### Contact

        📞 +91 9330547907

        📧 chowdhurydeepraj17@gmail.com

        🔗 LinkedIn:
        https://linkedin.com/in/deepraj-chowdhury-258370190

        📚 Google Scholar Profile Available
        """)

    with col2:
        st.info("""
        B.Tech (ECE)

        IIIT Naya Raipur

        CGPA: 9.0

        Publications: 8+

        Citations: 1060+

        H-Index: 17

        Patents: 3+

        Industry Experience: 4+ Years
        """)

# -------------------------------
# Experience
# -------------------------------
elif menu == "Experience":

    st.title("💼 Experience")

    experiences = [

        {
            "role": "Engineer (SDET)",
            "company": "Qualcomm India Pvt Ltd",
            "duration": "Jan 2025 - Present",
            "details": [
                "Patent contributor for optimized hand tracking using OpenCV for VR",
                "Developed ML and OpenCV-based bug validation systems",
                "Python automation for XR, VR and MR testing",
                "Developing applications and websites for XR content validation",
                "Robotics-based automation using Raspberry Pi and 3-Elephant Robots"
            ]
        },

        {
            "role": "Software Engineer",
            "company": "Carl Zeiss India Pvt Ltd",
            "duration": "Jan 2023 - Dec 2024",
            "details": [
                "Worked on PENTERO 800S Microscope",
                "Bug fixes using C++, Qt, QML",
                "Implemented PoCs using MQTT, OPC-UA, gRPC and GStreamer",
                "Developed MQTT Simulator",
                "Conducted KT sessions and release sanity testing",
                "Part of Best Team Award winning team"
            ]
        },

        {
            "role": "Research Intern",
            "company": "Copenhagen Business School",
            "duration": "May 2022 - July 2022",
            "details": [
                "Cybersecurity Research",
                "XAI Integration with Cybersecurity",
                "Symmetric Cryptographic Protocol Design"
            ]
        },

        {
            "role": "Prism Intern",
            "company": "Samsung Research",
            "duration": "Sep 2021 - Jan 2022",
            "details": [
                "Developed MIKEY-SAKKE based group communication",
                "NodeJS integration",
                "Dynamic key generation",
                "Certificate of Excellence recipient"
            ]
        },

        {
            "role": "Research Intern",
            "company": "Queen Mary University London",
            "duration": "Jun 2021 - Aug 2021",
            "details": [
                "Blockchain + AI Integration",
                "Fog Computing",
                "Serverless Cloud Computing",
                "Python-based AI development"
            ]
        }
    ]

    for exp in experiences:
        with st.expander(
            f"{exp['role']} | {exp['company']} ({exp['duration']})"
        ):
            for item in exp["details"]:
                st.write("•", item)

# -------------------------------
# Education
# -------------------------------
elif menu == "Education":

    st.title("🎓 Education")

    st.table({
        "Degree": [
            "B.Tech",
            "Senior Secondary",
            "Secondary"
        ],
        "Institute": [
            "IIIT Naya Raipur",
            "ISC",
            "ICSE"
        ],
        "Score": [
            "CGPA 9.0",
            "89%",
            "9.2"
        ],
        "Year": [
            "2019-2023",
            "2019",
            "2017"
        ]
    })

# -------------------------------
# Projects
# -------------------------------
elif menu == "Projects":

    st.title("🚀 Technical Projects")

    projects = {

        "EyeThing":
        "Next Generation Surveillance System with Battery Health Prediction using Deep Learning.",

        "DeCrypt":
        "3DES-inspired Symmetric Cryptography Algorithm.",

        "XAI-3DF":
        "Fault Detection Architecture using Machine Learning and Explainable AI.",

        "3AES":
        "Advanced Symmetric Encryption Algorithm using Triple AES Blocks."
    }

    for project, desc in projects.items():
        st.subheader(project)
        st.write(desc)

# -------------------------------
# Skills
# -------------------------------
elif menu == "Skills":

    st.title("🛠 Technical Skills")

    st.subheader("Programming Languages")
    st.write(
        "Python, C++, Java, C, SQL, Verilog, Embedded C, MATLAB"
    )

    st.subheader("AI / ML")
    st.write(
        "TensorFlow, Keras, AutoKeras, Scikit-Learn, Auto-Sklearn"
    )

    st.subheader("Development")
    st.write(
        "Qt, QML, MQTT, gRPC, GStreamer, OpenCV"
    )

    st.subheader("Cloud & Tools")
    st.write(
        "AWS, GitHub, ChatGPT, Mobly, UI Automator, FFMPEG"
    )

    st.subheader("XR Technologies")
    st.write(
        "AR, VR, MR, Unity SDK, Android XR"
    )

    st.subheader("Hardware")
    st.write(
        "Raspberry Pi, Arduino, NodeMCU, MSP430, 3-Elephant Robots"
    )

# -------------------------------
# Patents
# -------------------------------
elif menu == "Patents":

    st.title("📜 Patents")

    patents = [

        "SMART TRAFFIC SIGNAL MANAGEMENT SYSTEM FOR ROADWAYS (Patent No. 399825)",

        "AI Controlled Door Access System for Dwellings",

        "Cloud-based Distributed IoT Enabled Intelligent Colorimeter"
    ]

    for p in patents:
        st.write("✅", p)

# -------------------------------
# Publications
# -------------------------------
elif menu == "Publications":

    st.title("📚 Publications")

    st.metric("Citations", "1060+")
    st.metric("H-Index", "17")

    publications = [

        "Ultra-Wideband Microstrip Filter Using Interdigital Coupled Line Ring Resonator",

        "ABCanDroid: Early Breast Cancer Detection using Transfer Learning",

        "A Novel Intelligent Blockchain Framework with Intelligence Replication",

        "HealthCloud: Monitoring Heart Patients using ML and Cloud",

        "IoT-Pi: Lightweight Distributed Computing Framework",

        "FogDLearner: Deep Learning-based Cardiac Health Diagnosis",

        "Covacdiser: COVID-19 Vaccination Recommendation System",

        "AIBLOCK: Blockchain-based Lightweight Framework for Serverless Computing"
    ]

    for pub in publications:
        st.write("📄", pub)

# -------------------------------
# Achievements
# -------------------------------
elif menu == "Achievements":

    st.title("🏆 Achievements")

    achievements = [

        "Chairman's Gold Medal for Innovation",

        "1st Prize – EZIIM (Covacdiser Project)",

        "2nd Prize – IAM 2022 (nCare Project)",

        "Certificate of Excellence – Samsung Research",

        "Best Team Award – Carl Zeiss India"
    ]

    for ach in achievements:
        st.success(ach)