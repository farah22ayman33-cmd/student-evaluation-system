import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

# إعدادات الصفحة الأساسية
st.set_page_config(page_title="Student Performance Evaluation System", page_icon="🎓", layout="centered")

# تنسيق الألوان والتصميم (Dark Navy & White Theme مع زر بنص أبيض دائم)
st.markdown("""
    <style>
    /* خلفية الموقع الرئيسية بلون كحلي داكن واحترافي */
    .stApp {
        background: linear-gradient(135deg, #0F172A 0%, #1E293B 100%);
        direction: ltr;
        text-align: left;
    }

    /* توحيد ألوان النصوص والعناوين باللون الأبيض والرمادي الفاتح جداً */
    h1, h2, h3, h4, h5, h6, p, label, .stMarkdown {
        color: #F8FAFC !important;
    }

    /* تصميم صندوق الهيدر الرئيسي */
    .header-box {
        background-color: #1E293B;
        padding: 24px 20px;
        border-radius: 14px;
        border: 1px solid #334155;
        text-align: center;
        margin-bottom: 28px;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
    }
    .header-title {
        color: #FFFFFF !important;
        font-size: 24px;
        font-weight: 800;
        letter-spacing: 0.3px;
        margin: 0;
    }
    .header-subtitle {
        color: #94A3B8 !important;
        font-size: 14px;
        font-weight: 500;
        margin-top: 6px;
    }

    /* تنسيق الأزرار بخلفية كحلي داكن ونص أبيض واضح */
    .stButton>button {
        width: 100%;
        background-color: #1E3A8A;
        color: #FFFFFF !important;
        border-radius: 8px;
        font-size: 15px !important;
        font-weight: 700 !important;
        padding: 0.55rem 1rem;
        border: 1px solid #38BDF8;
        transition: all 0.2s ease-in-out;
    }
    
    .stButton>button p, .stButton>button span, .stButton>button div {
        color: #FFFFFF !important;
    }

    .stButton>button:hover {
        background-color: #2563EB;
        border-color: #FFFFFF;
        color: #FFFFFF !important;
        box-shadow: 0 4px 12px rgba(56, 189, 248, 0.25);
    }
    
    .stButton>button:hover p, .stButton>button:hover span, .stButton>button:hover div {
        color: #FFFFFF !important;
    }

    /* تنسيق حقول الإدخال والقوائم المنسدلة */
    .stTextInput>div>div>input, .stSelectbox>div>div>div {
        background-color: #1E293B !important;
        color: #FFFFFF !important;
        border: 1px solid #475569 !important;
        border-radius: 8px !important;
    }
    .stTextInput>div>div>input:focus {
        border-color: #38BDF8 !important;
        box-shadow: 0 0 0 1px #38BDF8 !important;
    }

    /* تنسيق صناديق التقارير (الصفحة 3 و 4) */
    .report-box, .plan-box {
        direction: ltr;
        text-align: left;
        background-color: #1E293B;
        padding: 24px;
        border-radius: 14px;
        border: 1px solid #334155;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
    }

    /* تصميم عناصر الـ Flowchart المتسلسلة */
    .flow-node {
        background-color: #0F172A;
        border: 1px solid #38BDF8;
        padding: 12px 18px;
        border-radius: 10px;
        color: #F8FAFC;
        font-weight: 600;
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 6px;
    }
    .flow-arrow {
        text-align: center;
        color: #38BDF8;
        font-size: 16px;
        margin: 2px 0;
    }
    </style>
""", unsafe_allow_html=True)

# الهيدر في أعلى الصفحة
st.markdown("""
    <div class="header-box">
        <div class="header-title">Student Performance Evaluation System</div>
        <div class="header-subtitle">Academic Rule-Based Expert System</div>
    </div>
""", unsafe_allow_html=True)

# إدارة التنقل بين الـ 4 صفحات
if 'page' not in st.session_state:
    st.session_state.page = 'page1'

# --- الصفحة الأولى: إدخال بيانات الطالب ---
if st.session_state.page == 'page1':
    st.subheader("1. Student Information")
    st.write("Please enter your details below to start:")
    
    student_name = st.text_input("Student Name", placeholder="Enter letters/text only (e.g. Mohamed Salah)")
    student_id = st.text_input("Student ID", placeholder="Enter exactly 4 digits (e.g. 1023)", max_chars=4)
    student_year = st.selectbox("Academic Year", ["First Year", "Second Year", "Third Year", "Fourth Year"])
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    if st.button("Next"):
        is_string_only = student_name.strip().replace(" ", "").isalpha()
        
        if student_name.strip() == "" or student_id.strip() == "":
            st.error("Please fill in your name and ID before proceeding.")
        elif not is_string_only:
            st.error("Student Name must contain letters (text) only, no numbers allowed.")
        elif not student_id.isdigit() or len(student_id) != 4:
            st.error("Student ID must be exactly 4 numeric digits (e.g., 1234).")
        else:
            st.session_state.student_name = student_name.strip()
            st.session_state.student_id = student_id
            st.session_state.student_year = student_year
            st.session_state.page = 'page2'
            st.rerun()

# --- الصفحة الثانية: إدخال درجات الـ 9 مواد ---
elif st.session_state.page == 'page2':
    st.subheader("2. Enter Course Scores (9 Subjects)")
    st.write(f"Student: **{st.session_state.student_name}** | ID: **{st.session_state.student_id}**")
    
    st.markdown("---")
    st.write("Enter your scores out of 100 directly for all 9 subjects:")
    
    ai_input = st.text_input("Artificial Intelligence", placeholder="Enter score (0-100)")
    prog_input = st.text_input("Programming", placeholder="Enter score (0-100)")
    logic_input = st.text_input("Digital Logic", placeholder="Enter score (0-100)")
    math_input = st.text_input("Mathematics", placeholder="Enter score (0-100)")
    db_input = st.text_input("Databases", placeholder="Enter score (0-100)")
    ml_input = st.text_input("Machine Learning", placeholder="Enter score (0-100)")
    dl_input = st.text_input("Deep Learning", placeholder="Enter score (0-100)")
    os_input = st.text_input("Operating Systems", placeholder="Enter score (0-100)")
    net_input = st.text_input("Computer Networks", placeholder="Enter score (0-100)")
        
    st.markdown("<br>", unsafe_allow_html=True)
    
    col_back, col_next = st.columns(2)
    with col_back:
        if st.button("Back"):
            st.session_state.page = 'page1'
            st.rerun()
    with col_next:
        if st.button("Analyze Performance"):
            try:
                scores = {
                    "Artificial Intelligence": float(ai_input),
                    "Programming": float(prog_input),
                    "Digital Logic": float(logic_input),
                    "Mathematics": float(math_input),
                    "Databases": float(db_input),
                    "Machine Learning": float(ml_input),
                    "Deep Learning": float(dl_input),
                    "Operating Systems": float(os_input),
                    "Computer Networks": float(net_input)
                }
                if any(s < 0 or s > 100 for s in scores.values()):
                    st.error("All scores must be between 0 and 100.")
                else:
                    st.session_state.scores = scores
                    st.session_state.page = 'page3'
                    st.rerun()
            except ValueError:
                st.error("Please enter valid numeric values for all grades.")

# --- الصفحة الثالثة: تحليل الدرجات (الـ Flowchart المتسلسل والرسم البياني) ---
elif st.session_state.page == 'page3':
    st.markdown('<div class="report-box">', unsafe_allow_html=True)
    
    st.markdown("## 3. Student Performance Report & Analysis")
    st.write(f"**Student Name:** {st.session_state.student_name} | **ID:** {st.session_state.student_id} | **Academic Year:** {st.session_state.student_year}")
    st.markdown("---")
    
    scores_dict = st.session_state.scores
    values = list(scores_dict.values())
    
    total_score = sum(values)
    max_total = len(scores_dict) * 100
    percentage = (total_score / max_total) * 100
    
    best_course = max(scores_dict, key=scores_dict.get)
    worst_course = min(scores_dict, key=scores_dict.get)
    
    def get_grade(score):
        if score >= 85: return "Excellent"
        elif score >= 75: return "Very Good"
        elif score >= 65: return "Good"
        elif score >= 50: return "Pass"
        else: return "Fail (< 50%)"

    if percentage >= 85:
        overall_level = "Excellent"
    elif percentage >= 75:
        overall_level = "Very Good"
    elif percentage >= 65:
        overall_level = "Good"
    elif percentage >= 50:
        overall_level = "Pass"
    else:
        overall_level = "Fail"

    m1, m2 = st.columns(2)
    m1.metric("Total Score", f"{total_score} / {max_total}")
    m2.metric("Percentage", f"{percentage:.2f}%")
    
    st.success(f"**Overall System Evaluation:** {overall_level}")
    
    st.markdown("### Smart Analysis Details")
    st.write(f"**Highest Performing Course:** {best_course} (Score: {scores_dict[best_course]} - Grade: {get_grade(scores_dict[best_course])})")
    st.write(f"**Course Needing Most Improvement:** {worst_course} (Score: {scores_dict[worst_course]} - Grade: {get_grade(scores_dict[worst_course])})")
    
    st.markdown("---")
    
    # --- مخطط التدفق الترتيبي للمواد (من الأعلى للأقل) ---
    st.markdown("### 📊 Ranked Flowchart of Courses (Highest to Lowest):")
    
    sorted_courses = sorted(scores_dict.items(), key=lambda x: x[1], reverse=True)
    
    for i, (course, score) in enumerate(sorted_courses):
        grade_text = get_grade(score)
        st.markdown(f"""
            <div class="flow-node">
                <span>{i+1}. {course}</span>
                <span>{score} / 100 &nbsp;({grade_text})</span>
            </div>
        """, unsafe_allow_html=True)
        if i < len(sorted_courses) - 1:
            st.markdown('<div class="flow-arrow">⬇️</div>', unsafe_allow_html=True)

    st.markdown("---")
    
    # --- الرسم البياني الأفقي (Horizontal Bar Chart) ---
    st.markdown("### 📊 Horizontal Bar Chart of Scores:")
    
    fig, ax = plt.subplots(figsize=(8, 5))
    fig.patch.set_facecolor('#1E293B')
    ax.set_facecolor('#0F172A')
    
    courses_list = list(scores_dict.keys())
    scores_list = list(scores_dict.values())
    
    bar_colors = ['#38BDF8', '#34D399', '#FBBF24', '#F87171', '#A78BFA', '#F472B6', '#60A5FA', '#4ADE80', '#FB923C']
    
    y_pos = np.arange(len(courses_list))
    bars = ax.barh(y_pos, scores_list, color=bar_colors[:len(courses_list)], height=0.6, edgecolor='#334155')
    
    ax.set_yticks(y_pos)
    ax.set_yticklabels(courses_list, color='#F8FAFC', fontsize=9, fontweight='bold')
    ax.set_xlim(0, 100)
    ax.set_xlabel('Scores (0 - 100)', color='#F8FAFC', fontsize=11, fontweight='bold')
    
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color('#334155')
    ax.spines['bottom'].set_color('#334155')
    ax.tick_params(colors='#F8FAFC', which='both')
    
    for bar in bars:
        width = bar.get_width()
        ax.text(width + 1.5, bar.get_y() + bar.get_height()/2, f'{width:.1f}', 
                va='center', ha='left', color='#F8FAFC', fontsize=9, fontweight='bold')

    plt.tight_layout()
    st.pyplot(fig)

    st.markdown("</div>", unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    col_b, col_n = st.columns(2)
    with col_b:
        if st.button("Back to Scores"):
            st.session_state.page = 'page2'
            st.rerun()
    with col_n:
        if st.button("View Weekly Study Plan"):
            st.session_state.page = 'page4'
            st.rerun()

# --- الصفحة الرابعة: خطة أسبوعية للمواد الأقل من 50% ---
elif st.session_state.page == 'page4':
    st.markdown('<div class="plan-box">', unsafe_allow_html=True)
    
    scores_dict = st.session_state.scores
    failed_courses = {c: s for c, s in scores_dict.items() if s < 50}
    
    st.markdown("## 4. Proposed Weekly Study Plan")
    st.write(f"**Student Name:** {st.session_state.student_name} | **ID:** {st.session_state.student_id}")
    st.markdown("---")
    
    if failed_courses:
        st.warning("Notice: Courses with scores below the passing threshold (50%) were found. The system has prepared this remedial plan:")
        for c, s in failed_courses.items():
            st.markdown(f"• **Course: {c}** (Current Score: {s} / 100):")
            st.markdown("""
- **Days (1 & 2):** Review basic core concepts, theory lessons, and introductory video lectures.
- **Days (3 & 4):** Solve basic exercises and step-by-step lecture examples.
- **Day (5):** Solve past exams and analyze common mistakes.
- **Days (6 & 7):** Comprehensive self-assessment test and final review to ensure passing threshold.
            """)
            st.markdown("---")
    else:
        st.success("Great job! No courses registered below 50%. Your performance is excellent across all subjects.")
        st.markdown("""
            **Excellence Maintenance Plan:**
- **Two days a week:** Additional review of top-performing subjects to secure mastery.
- **Remaining week:** Transition to practical projects and advanced applications.
        """)
        
    st.markdown("</div>", unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    if st.button("Back to Report"):
        st.session_state.page = 'page3'
        st.rerun()