import pickle
import streamlit as st

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Course Recommendation System",
    page_icon="🎓",
    layout="centered"
)

# -----------------------------
# Custom Styling
# -----------------------------
st.markdown("""
<style>
.main {
    padding-top: 1rem;
}

.title {
    text-align: center;
    font-size: 42px;
    font-weight: bold;
    color: #2563EB;
}

.subtitle {
    text-align: center;
    font-size: 18px;
    color: #6B7280;
    margin-bottom: 20px;
}

.footer {
    text-align: center;
    color: gray;
    font-size: 14px;
    margin-top: 40px;
}

.stButton > button {
    width: 100%;
    border-radius: 10px;
    height: 3em;
    font-size: 16px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# -----------------------------
# Load Model Files
# -----------------------------
courses_list = pickle.load(open("courses.pkl", "rb"))
similarity = pickle.load(open("similarity.pkl", "rb"))

# -----------------------------
# Recommendation Function
# -----------------------------
def recommend(course):
    index = courses_list[courses_list['course_name'] == course].index[0]

    distances = sorted(
        list(enumerate(similarity[index])),
        reverse=True,
        key=lambda x: x[1]
    )

    recommended_course_names = []

    for i in distances[1:7]:
        course_name = courses_list.iloc[i[0]].course_name
        recommended_course_names.append(course_name)

    return recommended_course_names

# -----------------------------
# Header Section
# -----------------------------
st.markdown(
    '<p class="title">🎓 Course Recommendation System</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle">Discover courses similar to your interests using Machine Learning.</p>',
    unsafe_allow_html=True
)

# -----------------------------
# Sidebar
# -----------------------------
with st.sidebar:
    st.header("About")
    st.write(
        "This application recommends similar Coursera courses "
        "based on a pre-trained machine learning similarity model."
    )

    st.markdown("---")

    st.subheader("Tech Stack")
    st.markdown("""
    - Python
    - Streamlit
    - Scikit-Learn
    - Docker
    """)

# -----------------------------
# Course Selection
# -----------------------------
course_list = courses_list['course_name'].values

selected_course = st.selectbox(
    "Select a Course",
    course_list
)

# -----------------------------
# Recommendation Button
# -----------------------------
if st.button("Get Recommendations"):
    recommendations = recommend(selected_course)

    st.markdown("### Recommended Courses")

    for idx, course in enumerate(recommendations, start=1):
        st.success(f"{idx}. {course}")

# -----------------------------
# Footer
# -----------------------------
st.markdown("""
<hr>

<p class="footer">
Containerized and maintained by <strong>Shamel</strong><br>
Built using Python, Streamlit and Docker
</p>
""", unsafe_allow_html=True)

