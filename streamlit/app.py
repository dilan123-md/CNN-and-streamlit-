import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="My Python Website",
    page_icon="🌐",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
.main {
    background-color: #f5f7fa;
}

h1 {
    color: #0E76A8;
    text-align: center;
}

.stButton>button {
    background-color: #0E76A8;
    color: white;
    border-radius: 10px;
    height: 45px;
    width: 180px;
    font-size: 18px;
}

.stButton>button:hover {
    background-color: #004d73;
}

.card {
    background: white;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0px 4px 10px rgba(0,0,0,0.2);
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

# Header
st.title("🌐 Welcome to My Website")
st.write("### A Beautiful Website Designed Completely in Python")

# Navigation
menu = st.sidebar.selectbox(
    "Navigation",
    ["Home", "About", "Services", "Contact"]
)

# Home Page
if menu == "Home":
    st.image(
        "https://images.unsplash.com/photo-1498050108023-c5249f4df085?w=1200",
        use_container_width=True
    )

    st.write("---")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="card">
        <h3>🚀 Fast</h3>
        <p>Built entirely using Python.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="card">
        <h3>🎨 Beautiful</h3>
        <p>Modern UI with custom styling.</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="card">
        <h3>💻 Easy</h3>
        <p>No HTML or JavaScript needed.</p>
        </div>
        """, unsafe_allow_html=True)

    st.write("---")

    if st.button("Learn More"):
        st.success("Welcome! This website is created entirely with Python.")

# About
elif menu == "About":
    st.header("About Us")
    st.write("""
    This website demonstrates how to create a modern web application
    using only Python and Streamlit.
    """)

# Services
elif menu == "Services":
    st.header("Our Services")

    services = [
        "🌐 Website Development",
        "🤖 AI Projects",
        "📊 Data Analysis",
        "📈 Machine Learning",
        "🎨 UI Design"
    ]

    for service in services:
        st.success(service)

# Contact
elif menu == "Contact":
    st.header("Contact Us")

    name = st.text_input("Your Name")
    email = st.text_input("Email")
    message = st.text_area("Message")

    if st.button("Send Message"):
        st.success(f"Thank you, {name}! We received your message.")

st.write("---")
st.caption("© 2026 My Python Website | Designed with ❤️ using Streamlit")