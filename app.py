import streamlit as st

st.set_page_config(
    page_title="AI/ML/DL Learning Module",
    page_icon="🤖",
    layout="wide"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Rajdhani:wght@400;600;700&display=swap');

/* Base */
.stApp {
    background: linear-gradient(135deg, #0a0015 0%, #0d0028 40%, #000d1a 100%);
    color: #e0e0e0;
    font-family: 'Rajdhani', sans-serif;
}
            
            .block-container {
    padding-top: 0.5rem !important;
}

            /* Fade in animation */
@keyframes fadeIn {
    from { opacity: 0; transform: translateY(20px); }
    to { opacity: 1; transform: translateY(0); }
}

.block-container {
    animation: fadeIn 0.6s ease forwards;
}




header[data-testid="stHeader"] {
    background: transparent !important;
    height: 0 !important;
}

/* Animated star background */
.stApp::before {
    content: '';
    position: fixed;
    top: 0; left: 0;
    width: 100%; height: 100%;
    background-image: 
        radial-gradient(circle, #ffffff 1px, transparent 1px),
        radial-gradient(circle, #a855f7 1px, transparent 1px),
        radial-gradient(circle, #06b6d4 1px, transparent 1px);
    background-size: 200px 200px, 300px 300px, 150px 150px;
    background-position: 0 0, 100px 100px, 50px 150px;
    opacity: 0.08;
    pointer-events: none;
    z-index: 0;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0d0028 0%, #000d1a 100%);
    border-right: 1px solid rgba(168,85,247,0.3);
}

section[data-testid="stSidebar"] * {
    color: #e0e0e0 !important;
}

/* Title */
h1 {
    font-family: 'Orbitron', sans-serif !important;
    font-size: 2.5rem !important;
    font-weight: 900 !important;
    background: linear-gradient(90deg, #a855f7, #06b6d4, #ec4899, #a855f7) !important;
    background-size: 300% 300% !important;
    -webkit-background-clip: text !important;
    -webkit-text-fill-color: transparent !important;
    background-clip: text !important;
    animation: gradientShift 4s ease infinite !important;
}

@keyframes gradientShift {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

h2::before {
    content: '>> ';
    color: #a855f7;
}

h2 {
    color: #ffffff !important;
    font-family: 'Rajdhani', sans-serif !important;
    font-weight: 700 !important;
    border-left: none !important;
    padding-left: 0 !important;
    margin-left: 0 !important;
}

h3 {
    font-family: 'Rajdhani', sans-serif !important;
    font-weight: 600 !important;
}

p, li {
    color: #cccccc !important;
    font-size: 1rem !important;
    line-height: 1.8 !important;
}

/* Metric Cards */
div[data-testid="stMetric"] {
    background: linear-gradient(135deg, rgba(168,85,247,0.15), rgba(6,182,212,0.1));
    border-radius: 12px;
    padding: 20px;
    border: 1px solid rgba(168,85,247,0.5);
    text-align: center !important;
    box-shadow: 0 0 20px rgba(168,85,247,0.15);
    transition: transform 0.3s ease, box-shadow 0.3s ease;
}

div[data-testid="stMetric"]:hover {
    transform: scale(1.05);
    box-shadow: 0 0 30px rgba(168,85,247,0.4);
}

div[data-testid="stMetric"] label {
    color: #a855f7 !important;
    font-size: 0.85rem !important;
    font-weight: bold !important;
    text-transform: uppercase;
    letter-spacing: 2px;
}

div[data-testid="stMetricValue"] {
    color: #ffffff !important;
    font-size: 3.5rem !important;
    font-weight: 800 !important;
    font-family: 'Orbitron', sans-serif !important;
}

/* Divider */
hr {
    border-color: rgba(168,85,247,0.2) !important;
}

/* Button */
div[data-testid="stButton"] button {
    background: linear-gradient(135deg, #a855f7, #06b6d4);
    color: white !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: bold !important;
    padding: 10px 30px !important;
    font-size: 1rem !important;
    transition: transform 0.2s ease, box-shadow 0.2s ease;
    font-family: 'Rajdhani', sans-serif !important;
}

div[data-testid="stButton"] button:hover {
    transform: scale(1.05);
    box-shadow: 0 0 20px rgba(168,85,247,0.5);
}

/* Card hover */
div[data-testid="stHorizontalBlock"] > div {
    transition: transform 0.3s ease, box-shadow 0.3s ease;
    border-radius: 12px;
}

div[data-testid="stHorizontalBlock"] > div:hover {
    transform: scale(1.03);
    box-shadow: 0 8px 30px rgba(168,85,247,0.25);
    cursor: pointer;
}
</style>
""", unsafe_allow_html=True)


st.markdown("""
<style>
/* Custom Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0d0028 0%, #000d1a 100%);
    border-right: 1px solid rgba(168,85,247,0.3);
    padding-top: 1rem;
}

section[data-testid="stSidebar"] .stMarkdown p {
    color: #9ca3af !important;
    font-size: 0.8rem !important;
    text-transform: uppercase !important;
    letter-spacing: 2px !important;
    padding: 0 1rem !important;
}

section[data-testid="stSidebar"] a {
    color: #e0e0e0 !important;
    font-family: 'Rajdhani', sans-serif !important;
    font-size: 1rem !important;
    font-weight: 600 !important;
}

section[data-testid="stSidebar"] a:hover {
    color: #a855f7 !important;
}
</style>
""", unsafe_allow_html=True)

# Sidebar content
with st.sidebar:
    st.markdown("<p style='color:#a855f7;font-weight:bold;font-size:1.2rem;font-family:Orbitron,sans-serif;'>AI/ML/DL Module</p>", unsafe_allow_html=True)
    st.markdown("<p style='color:#9ca3af;font-size:0.8rem;'>NAVIGATION</p>", unsafe_allow_html=True)
    st.markdown("---")
    st.markdown("<p style='color:#9ca3af;font-size:0.85rem;'>Select a section from the menu above to get started!</p>", unsafe_allow_html=True)
    st.markdown("---")
    st.markdown("<p style='color:#9ca3af;font-size:0.75rem;text-align:center;'>Built with Streamlit & Python</p>", unsafe_allow_html=True)

st.markdown("""
<div style='text-align:center; padding: 20px 0 10px 0;'>
    <div style='display:inline-block; padding: 16px 40px; background: linear-gradient(135deg, rgba(168,85,247,0.2), rgba(6,182,212,0.2)); border: 1px solid rgba(168,85,247,0.5); border-radius: 50px; margin-bottom: 10px;'>
        <span style='font-family:Orbitron,sans-serif; font-size:0.85rem; color:#a855f7; letter-spacing:4px; text-transform:uppercase;'>Welcome</span>
    </div>
</div>
""", unsafe_allow_html=True)


# Header
st.title("AI / ML / DL Learning Module")
st.markdown("<p style='font-size:1.2rem; color:#9ca3af; font-family:Rajdhani,sans-serif;'>Your complete interactive guide to Artificial Intelligence, Machine Learning & Deep Learning</p>", unsafe_allow_html=True)
st.markdown("---")

# Stats Row
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("Topics Covered", "30+")
with col2:
    st.metric("Sections", "8")
with col3:
    st.metric("Quiz Questions", "10")
with col4:
    st.metric("Glossary Terms", "35+")
st.markdown("---")

# Welcome
st.header(" Welcome to the Module!")
st.markdown("""
This module is designed to take you from **zero to confident** in AI, ML, and Deep Learning.
Whether you are a student, professional, or simply curious — this guide breaks down complex 
concepts into clear, easy to understand explanations with real world examples.

By the end of this module you will understand:
- How AI thinks and makes decisions
- How machines learn from data
- How deep neural networks work
- Where AI/ML/DL is used in the real world
""")

st.markdown("---")

# Navigation Cards
st.header("What's Inside?")

col1, col2, col3 = st.columns(3)
with col1:
    st.markdown("""
    <div style='background:linear-gradient(135deg,rgba(168,85,247,0.15),rgba(13,0,40,0.9));border:1px solid rgba(168,85,247,0.6);border-radius:12px;padding:25px;box-shadow:0 0 20px rgba(168,85,247,0.2);transition:transform 0.3s;'>
    <h3 style='color:#a855f7;font-family:Rajdhani,sans-serif;font-size:1.3rem;'> Artificial Intelligence</h3>
    <p style='color:#cccccc;font-size:0.9rem;line-height:1.7;'>Learn what AI is, how it thinks, types of AI, NLP, Machine Perception, Ethics and famous AI models.</p>
    <p style='color:#a855f7;font-weight:bold;font-size:0.85rem;'>✦ 10 detailed topics covered</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div style='background:linear-gradient(135deg,rgba(6,182,212,0.15),rgba(0,13,26,0.9));border:1px solid rgba(6,182,212,0.6);border-radius:12px;padding:25px;box-shadow:0 0 20px rgba(6,182,212,0.2);'>
    <h3 style='color:#06b6d4;font-family:Rajdhani,sans-serif;font-size:1.3rem;'> Machine Learning</h3>
    <p style='color:#cccccc;font-size:0.9rem;line-height:1.7;'>Understand how machines learn from data, key algorithms, training & testing and overfitting.</p>
    <p style='color:#06b6d4;font-weight:bold;font-size:0.85rem;'>✦ 6 detailed topics covered</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div style='background:linear-gradient(135deg,rgba(236,72,153,0.15),rgba(13,0,40,0.9));border:1px solid rgba(236,72,153,0.6);border-radius:12px;padding:25px;box-shadow:0 0 20px rgba(236,72,153,0.2);'>
    <h3 style='color:#ec4899;font-family:Rajdhani,sans-serif;font-size:1.3rem;'> Deep Learning</h3>
    <p style='color:#cccccc;font-size:0.9rem;line-height:1.7;'>Explore neural networks, CNN, RNN, GANs, Transfer Learning and Backpropagation.</p>
    <p style='color:#ec4899;font-weight:bold;font-size:0.85rem;'>✦ 10 detailed topics covered</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)
with col1:
    st.markdown("""
    <div style='background:linear-gradient(135deg,rgba(251,191,36,0.15),rgba(13,0,40,0.9));border:1px solid rgba(251,191,36,0.6);border-radius:12px;padding:25px;box-shadow:0 0 20px rgba(251,191,36,0.2);'>
    <h3 style='color:#fbbf24;font-family:Rajdhani,sans-serif;font-size:1.3rem;'> Real World Applications</h3>
    <p style='color:#cccccc;font-size:0.9rem;line-height:1.7;'>See how AI/ML/DL is transforming Healthcare, Finance, Technology, Transport and Education.</p>
    <p style='color:#fbbf24;font-weight:bold;font-size:0.85rem;'>✦ 7 industries covered</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div style='background:linear-gradient(135deg,rgba(52,211,153,0.15),rgba(0,13,26,0.9));border:1px solid rgba(52,211,153,0.6);border-radius:12px;padding:25px;box-shadow:0 0 20px rgba(52,211,153,0.2);'>
    <h3 style='color:#34d399;font-family:Rajdhani,sans-serif;font-size:1.3rem;'> Quiz</h3>
    <p style='color:#cccccc;font-size:0.9rem;line-height:1.7;'>Test your knowledge with 10 carefully designed questions covering all sections of the module.</p>
    <p style='color:#34d399;font-weight:bold;font-size:0.85rem;'>✦ Instant score & feedback</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div style='background:linear-gradient(135deg,rgba(248,113,113,0.15),rgba(13,0,40,0.9));border:1px solid rgba(248,113,113,0.6);border-radius:12px;padding:25px;box-shadow:0 0 20px rgba(248,113,113,0.2);'>
    <h3 style='color:#f87171;font-family:Rajdhani,sans-serif;font-size:1.3rem;'> Glossary & Cheat Sheet</h3>
    <p style='color:#cccccc;font-size:0.9rem;line-height:1.7;'>Quick reference for 35+ key terms and a summarized cheat sheet of everything in the module.</p>
    <p style='color:#f87171;font-weight:bold;font-size:0.85rem;'>✦ Perfect for revision</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")
st.markdown("<p style='text-align:center;color:#9ca3af;font-family:Rajdhani,sans-serif;'>Use the sidebar on the left to navigate between sections. Start with AI and work your way through!</p>", unsafe_allow_html=True)

st.markdown("---")
st.markdown("""
<div style='text-align:center; padding: 20px 0;'>
    <p style='color:#4b5563;font-family:Rajdhani,sans-serif;font-size:0.85rem;letter-spacing:2px;'>
        BUILT WITH PYTHON & STREAMLIT &nbsp;|&nbsp; AI/ML/DL LEARNING MODULE &nbsp;|&nbsp; 2026
    </p>
</div>
""", unsafe_allow_html=True)