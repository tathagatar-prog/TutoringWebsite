import streamlit as st
import base64
from PIL import Image

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Tutoring Computer Science & Application",
    page_icon="🎓",
    layout="wide",
)

# =====================================================
# BACKGROUND IMAGE
# =====================================================

def get_base64(file):
    with open(file, "rb") as f:
        return base64.b64encode(f.read()).decode()

bg = get_base64("background.jpg")

st.markdown(
    f"""
<style>

.stApp {{
    background-image: url("data:image/png;base64,{bg}");
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}}

[data-testid="stHeader"]{{
background:rgba(0,0,0,0);
}}

[data-testid="stSidebar"]{{
background:rgba(7,17,34,.90);
backdrop-filter:blur(15px);
}}

section.main>div{{
padding-top:0rem;
}}

.block-container{{
padding-top:1rem;
padding-left:3rem;
padding-right:3rem;
}}

.hero{{
background:rgba(10,15,35,.65);
backdrop-filter:blur(15px);
padding:45px;
border-radius:25px;
box-shadow:0px 0px 40px rgba(0,0,0,.4);
animation:fade 1.5s;
}}

.big-title{{
font-size:58px;
font-weight:800;
color:white;
}}

.sub-title{{
font-size:28px;
color:#8BE9FD;
}}

.normal-text{{
font-size:20px;
color:white;
line-height:1.8;
}}

.stats-card{{
background:rgba(255,255,255,.08);
padding:25px;
border-radius:18px;
text-align:center;
backdrop-filter:blur(12px);
transition:.4s;
}}

.stats-card:hover{{
transform:translateY(-10px);
background:rgba(255,255,255,.15);
}}

.stats-number{{
font-size:40px;
font-weight:bold;
color:#38BDF8;
}}

.stats-text{{
color:white;
font-size:18px;
}}

.section-title{{
font-size:42px;
font-weight:bold;
color:white;
text-align:center;
margin-top:40px;
margin-bottom:20px;
}}

.course-card{{
background:rgba(255,255,255,.08);
padding:25px;
border-radius:20px;
color:white;
min-height:320px;
height:auto;
overflow:hidden;
transition:.4s;
margin-bottom:30px;
}}

.course-card:hover{{
background:rgba(255,255,255,.15);
transform:scale(1.03);
}}

.contact-card{{
background:rgba(0,0,0,.45);
padding:30px;
border-radius:20px;
color:white;
}}

.footer{{
text-align:center;
color:white;
padding:25px;
}}

@keyframes fade{{
from{{
opacity:0;
transform:translateY(60px);
}}

to{{
opacity:1;
transform:translateY(0px);
}}
}}

</style>

""",
    unsafe_allow_html=True,
)

# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.image("logo.png", width=180)

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "",
    [
        "🏠 Home",
        "🏆 Achievements",
        "📚 Courses",
        "📸 Gallery",
        "☎ Contact"
    ]
)

st.sidebar.markdown("---")

st.sidebar.success("⭐ 4.9 Google Rating")

st.sidebar.info("76+ Reviews")

st.sidebar.markdown("---")

st.sidebar.write("📍 Barasat, Kolkata")

st.sidebar.write("📞 70035 85265")

st.sidebar.write("✉ tutoringassignments@gmail.com")

# =====================================================
# HERO
# =====================================================

if page=="🏠 Home":

    st.write("")

    col1,col2=st.columns([1,2])

    with col1:

        logo=Image.open("logo.png")

        st.image(logo,width=320)

    with col2:

        st.markdown("""

<div class='hero'>

<div class='big-title'>
Tutoring Computer Science & Application
</div>



<div class='sub-title'>

Empowering Students Through Practical Learning

</div>



<div class='normal-text'>

⭐⭐⭐⭐⭐ <b>4.9 (76 Reviews)</b>



We provide professional coaching for

✔ B.Tech (CSE)

✔ AIML

✔ Cyber Security

✔ MCA

✔ BCA

✔ M.Tech

✔ AI Research

✔ Machine Learning

✔ Data Science

✔ Interview Preparation

</div>

</div>

""",unsafe_allow_html=True)

    st.write("")
    st.write("")

    c1,c2,c3=st.columns(3)

    with c1:
        st.link_button(
            "📚 View Complete Syllabus",
            "https://drive.google.com/drive/folders/14YrfZfSeHQJeDCVTV_PPC58N3Q0mQ6HV?usp=sharing",
            use_container_width=True
        )

    with c2:
        st.link_button(
            "💬 WhatsApp",
            "https://wa.me/917003585265",
            use_container_width=True
        )

    with c3:
        st.link_button(
            "📞 Call Now",
            "tel:+917003585265",
            use_container_width=True
        )

    st.write("")
    st.write("")

    st.markdown(
        "<div class='section-title'>Why Choose Us?</div>",
        unsafe_allow_html=True
    )

    a,b,c,d=st.columns(4)

    with a:
        st.markdown("""

<div class='stats-card'>

<div class='stats-number'>10+</div>

<div class='stats-text'>

Years Experience

</div>

</div>

""",unsafe_allow_html=True)

    with b:
        st.markdown("""

<div class='stats-card'>

<div class='stats-number'>5000+</div>

<div class='stats-text'>

Students

</div>

</div>

""",unsafe_allow_html=True)

    with c:
        st.markdown("""

<div class='stats-card'>

<div class='stats-number'>150+</div>

<div class='stats-text'>

Placements

</div>

</div>

""",unsafe_allow_html=True)

    with d:
        st.markdown("""

<div class='stats-card'>

<div class='stats-number'>4.9★</div>

<div class='stats-text'>

Google Rating

</div>

</div>

""",unsafe_allow_html=True)

    st.write("")
    st.write("")
    
# =====================================================
# ABOUT SECTION
# =====================================================

    st.markdown(
        "<div class='section-title'>About Our Institute</div>",
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class='hero'>

        <div class='normal-text'>

        <b>Tutoring Computer Science & Application</b> is one of the
        leading Computer Science coaching institutes in Barasat, Kolkata,
        dedicated to providing high-quality education in Computer Science,
        Artificial Intelligence, Data Science, Programming, Research,
        and University Examination preparation.

        

        We believe that education should be practical rather than
        theoretical. Every course includes coding practice, assignments,
        projects, interview preparation, university notes, and research
        guidance.

        

        Our vision is to create highly skilled software engineers,
        researchers, and technology professionals ready for industry and
        higher education.

        </div>

        </div>
        """,
        unsafe_allow_html=True,
    )

    st.write("")
    st.write("")

# =====================================================
# MISSION & VISION
# =====================================================

    st.markdown(
        "<div class='section-title'>Mission & Vision</div>",
        unsafe_allow_html=True,
    )

    left,right = st.columns(2)

    with left:

        st.markdown("""
        <div class='course-card'>

        <h2>🎯 Our Mission</h2>

        <hr>

        ✔ Deliver quality education

        

        ✔ Practical coding sessions

        

        ✔ Industry-oriented curriculum

        

        ✔ Research guidance

        

        ✔ University examination support

        

        ✔ Placement preparation

        </div>
        """,unsafe_allow_html=True)

    with right:

        st.markdown("""
        <div class='course-card'>

        <h2>🚀 Our Vision</h2>

        <hr>

        Become one of the best Computer Science coaching institutes in
        Eastern India by producing highly skilled engineers,
        software developers, AI researchers,
        and successful university rank holders.

        

        We aim to bridge the gap between academics and industry.

        </div>
        """,unsafe_allow_html=True)

    st.write("")
    st.write("")

# =====================================================
# STUDENT ACHIEVEMENTS
# =====================================================

    st.markdown(
        "<div class='section-title'>Student Achievements</div>",
        unsafe_allow_html=True,
    )

    c1,c2,c3 = st.columns(3)

    with c1:

        st.markdown("""

        <div class='course-card'>

        <h2>🏆 University Toppers</h2>

        <hr>

        ⭐ Multiple students secured
        top university ranks.

        

        📚 Excellent semester results.

        </div>

        """,unsafe_allow_html=True)

    with c2:

        st.markdown("""

        <div class='course-card'>

        <h2>💼 Placement Success</h2>

        <hr>

        Students placed in

        

        ✔ TCS

        

        ✔ Cognizant

        

        ✔ Capgemini

        

        ✔ Wipro

        

        ✔ Accenture

        </div>

        """,unsafe_allow_html=True)

    with c3:

        st.markdown("""

        <div class='course-card'>

        <h2>📑 Research Support</h2>

        <hr>

        Guidance for

        

        ✔ IEEE

        

        ✔ Springer

        

        ✔ Scopus

        

        ✔ SCI

        

        ✔ Q1/Q2 Journals

        </div>

        """,unsafe_allow_html=True)

    st.write("")
    st.write("")

# =====================================================
# WHY STUDENTS LOVE US
# =====================================================

    st.markdown(
        "<div class='section-title'>Why Students Love Us ❤️</div>",
        unsafe_allow_html=True,
    )

    r1,r2,r3 = st.columns(3)

    with r1:

        st.success("✅ Practical Coding Sessions")

        st.success("✅ Live Programming")

        st.success("✅ Individual Attention")

        st.success("✅ Doubt Clearing")

        st.success("✅ Mock Interviews")

    with r2:

        st.info("📖 Complete Notes")

        st.info("📂 Study Materials")

        st.info("💻 Mini Projects")

        st.info("📈 Placement Training")

        st.info("🎓 University Guidance")

    with r3:

        st.warning("⭐ Google Rating 4.9")

        st.warning("⭐ 76+ Reviews")

        st.warning("⭐ Friendly Environment")

        st.warning("⭐ Affordable Fees")

        st.warning("⭐ Research Mentoring")

    st.write("")
    st.write("")

# =====================================================
# STUDENT TESTIMONIALS
# =====================================================

    st.markdown(
        "<div class='section-title'>Student Testimonials</div>",
        unsafe_allow_html=True,
    )

    t1,t2 = st.columns(2)

    with t1:

        st.markdown("""

        <div class='hero'>

        ⭐⭐⭐⭐⭐

        

        "The teaching style is excellent.
        Practical coding sessions helped me
        secure good marks in university exams."

        

        <b>- B.Tech CSE Student</b>

        </div>

        """,unsafe_allow_html=True)

    with t2:

        st.markdown("""

        <div class='hero'>

        ⭐⭐⭐⭐⭐

        

        "One of the best coaching institutes
        for Computer Science and Research.
        Every topic is explained from basics."

        

        <b>- MCA Student</b>

        </div>

        """,unsafe_allow_html=True)

    st.write("")
    st.write("")
    
# =====================================================
# COURSES SECTION
# =====================================================

elif page == "📚 Courses":

    st.markdown(
        "<div class='section-title'>Courses Offered</div>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<center><h4 style='color:white;'>Choose your favourite course</h4></center>",
        unsafe_allow_html=True
    )

    search = st.text_input("🔍 Search Course")

    courses = [

        ("Python Programming","Programming Basics to Advanced"),
        ("Java Programming","Core Java + OOP + JDBC"),
        ("C Programming","University & Placement"),
        ("C++ Programming","OOP + STL"),
        ("Data Structures","Arrays, Linked List, Trees"),
        ("DBMS","SQL + Normalization"),
        ("Operating System","Scheduling + Deadlock"),
        ("Computer Networks","TCP/IP + Routing"),
        ("Software Engineering","UML + SDLC"),
        ("Machine Learning","Regression + Classification"),
        ("Deep Learning","TensorFlow + CNN"),
        ("Artificial Intelligence","Search + Expert Systems"),
        ("Data Science","Python + ML + Visualization"),
        ("Cloud Computing","AWS + Azure Concepts"),
        ("Cyber Security","Network Security"),
        ("B.Tech CSE","Semester Preparation"),
        ("MCA","Complete University Guidance"),
        ("BCA","Complete Notes"),
        ("Research Guidance","IEEE | Springer | Scopus")

    ]

    if search:

        courses = [

            c for c in courses

            if search.lower() in c[0].lower()

        ]

    cols = st.columns(3)

    for i,(course,desc) in enumerate(courses):

        with cols[i%3]:

            st.markdown(f"""

            <div class='course-card'>

            <h2>📘 {course}</h2>

            <hr>

            {desc}

            

            </div>

            """,unsafe_allow_html=True)

            st.link_button(

                "📂 View Syllabus",

                "https://drive.google.com/drive/folders/16UJ_Pv27YNJp5FufUeNIQG6kRsKc8Bdc?usp=drive_link",

                use_container_width=True

            )

    st.write("")
    st.write("")

# =====================================================
# RESEARCH GUIDANCE
# =====================================================

    st.markdown(
        "<div class='section-title'>Research & Publication Guidance</div>",
        unsafe_allow_html=True
    )

    left,right = st.columns([2,1])

    with left:

        st.markdown("""

<div class='hero'>

<h2>🎓 Research Support</h2>

<hr>

✔ IEEE Conference Papers



✔ Springer Publications



✔ Scopus Indexed Journals



✔ SCI / SCIE Journals



✔ AI & Machine Learning Research



✔ Final Year Projects



✔ PhD Guidance

</div>

""",unsafe_allow_html=True)

    with right:

        st.image(
            "logo.png",
            use_container_width=True
        )

# =====================================================
# DOWNLOAD MATERIAL
# =====================================================

    st.markdown(
        "<div class='section-title'>Study Materials</div>",
        unsafe_allow_html=True
    )

    st.info(
        "Click below to access Notes, Assignments, Previous Year Questions, Practicals and Syllabus."
    )

    st.link_button(

        "📂 Open Google Drive",

        "https://drive.google.com/drive/folders/14YrfZfSeHQJeDCVTV_PPC58N3Q0mQ6HV?usp=sharing",

        use_container_width=True

    )

    st.write("")
    st.write("")

# =====================================================
# GALLERY
# =====================================================

elif page=="📸 Gallery":

    st.markdown(
        "<div class='section-title'>Gallery</div>",
        unsafe_allow_html=True
    )

    st.info(
        "Replace these placeholders with your classroom and student achievement photos."
    )

    g1,g2,g3 = st.columns(3)

    with g1:

        st.image("background.jpg",caption="Smart Classroom",use_container_width=True)

    with g2:

        st.image("background.jpg",caption="Programming Session",use_container_width=True)

    with g3:

        st.image("background.jpg",caption="Student Achievement",use_container_width=True)

    st.write("")

    g4,g5,g6 = st.columns(3)

    with g4:

        st.image("background.jpg",caption="Research Guidance",use_container_width=True)

    with g5:

        st.image("background.jpg",caption="Coding Practice",use_container_width=True)

    with g6:

        st.image("background.jpg",caption="Workshop",use_container_width=True)

    st.write("")

    st.success("📸 You can replace background.jpg with actual student photos anytime.")
    
# =====================================================
# CONTACT PAGE
# =====================================================

elif page == "☎ Contact":

    st.markdown(
        "<div class='section-title'>Contact Us</div>",
        unsafe_allow_html=True
    )

    left,right = st.columns([2,1])

    with left:

        st.markdown("""

<div class='hero'>

<h2>🏫 Tutoring Computer Science & Application</h2>

<hr>

<h4>📍 Address</h4>

496/2, Amarabati Road

Choto Bazar

Barasat

Kolkata - 700126



<h4>📞 Mobile</h4>

+91 70035 85265



<h4>📧 Email</h4>

tutoringassignments@gmail.com



<h4>⭐ Google Rating</h4>

4.9 ★ (76 Reviews)

</div>

""",unsafe_allow_html=True)

    with right:

        st.image("logo.png",use_container_width=True)

    st.write("")

# =====================================================
# QUICK CONTACT
# =====================================================

    st.markdown(
        "<div class='section-title'>Quick Contact</div>",
        unsafe_allow_html=True
    )

    c1,c2,c3 = st.columns(3)

    with c1:

        st.link_button(

            "📞 Call Now",

            "tel:+917003585265",

            use_container_width=True

        )

    with c2:

        st.link_button(

            "💬 WhatsApp",

            "https://wa.me/917003585265",

            use_container_width=True

        )

    with c3:

        st.link_button(

            "📂 Course Materials",

            "https://drive.google.com/drive/folders/14YrfZfSeHQJeDCVTV_PPC58N3Q0mQ6HV?usp=sharing",

            use_container_width=True

        )

    st.write("")
    st.write("")

# =====================================================
# ENQUIRY FORM
# =====================================================

    st.markdown(
        "<div class='section-title'>Enquiry Form</div>",
        unsafe_allow_html=True
    )

    with st.form("contact"):

        name = st.text_input("Your Name")

        phone = st.text_input("Mobile Number")

        email = st.text_input("Email")

        subject = st.selectbox(

            "Interested Course",

            [

                "Python",

                "Java",

                "Machine Learning",

                "Deep Learning",

                "Data Science",

                "Artificial Intelligence",

                "Cloud Computing",

                "Cyber Security",

                "B.Tech",

                "MCA",

                "BCA",

                "Research Guidance"

            ]

        )

        message = st.text_area("Your Query")

        submit = st.form_submit_button("Submit")

        if submit:

            st.success("✅ Thank you for contacting us.")

            st.info("We will contact you shortly.")

    st.write("")
    st.write("")

# =====================================================
# LOCATION
# =====================================================

    st.markdown(
        "<div class='section-title'>Our Location</div>",
        unsafe_allow_html=True
    )

    st.components.v1.html("""

<iframe
src="https://maps.google.com/maps?q=496/2 Amarabati Road Barasat Kolkata&t=&z=15&ie=UTF8&iwloc=&output=embed"
width="100%"
height="450"
style="border-radius:20px;border:none;">
</iframe>

""",height=470)

# =====================================================
# FOOTER
# =====================================================

st.write("")
st.write("")

st.markdown("""

<hr>

<div class='footer'>

<h3>🎓 Tutoring Computer Science & Application</h3>

Computer Science | AI | ML | Data Science | Research



📍 Barasat, Kolkata



📞 +91 70035 85265



📧 tutoringassignments@gmail.com



© 2026 All Rights Reserved

</div>

""",unsafe_allow_html=True)