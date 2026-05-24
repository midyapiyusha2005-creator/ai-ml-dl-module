import streamlit as st

st.set_page_config(page_title="Quiz", page_icon="📝", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Rajdhani:wght@400;600;700&display=swap');

.stApp {
    background: linear-gradient(135deg, #0a0015 0%, #0d0028 40%, #000d1a 100%);
    color: #e0e0e0;
    font-family: 'Rajdhani', sans-serif;
}
            
            .stApp {
    background: linear-gradient(135deg, #0a0015 0%, #0d0028 40%, #000d1a 100%);
    color: #e0e0e0;
    font-family: 'Rajdhani', sans-serif;
}

/* ADD THESE RIGHT HERE */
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

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0d0028 0%, #000d1a 100%);
    border-right: 1px solid rgba(168,85,247,0.3);
}

section[data-testid="stSidebar"] * {
    color: #e0e0e0 !important;
}

h1 {
    font-family: 'Orbitron', sans-serif !important;
    font-size: 2.2rem !important;
    font-weight: 900 !important;
    background: linear-gradient(90deg, #34d399, #06b6d4, #a855f7, #34d399) !important;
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

h2, h3 {
    color: #ffffff !important;
    font-family: 'Rajdhani', sans-serif !important;
    font-weight: 700 !important;
}

p, li {
    color: #cccccc !important;
    font-size: 1rem !important;
    line-height: 1.8 !important;
}

hr {
    border-color: rgba(52,211,153,0.2) !important;
}

div[data-testid="stAlert"] {
    border-radius: 12px !important;
    border: none !important;
    padding: 20px !important;
}

div[data-testid="stButton"] button {
    background: linear-gradient(135deg, #34d399, #06b6d4);
    color: white !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: bold !important;
    padding: 12px 40px !important;
    font-size: 1.1rem !important;
    font-family: 'Orbitron', sans-serif !important;
    transition: transform 0.2s ease, box-shadow 0.2s ease;
    letter-spacing: 1px;
}

div[data-testid="stButton"] button:hover {
    transform: scale(1.05);
    box-shadow: 0 0 25px rgba(52,211,153,0.5);
}

.stProgress > div > div {
    background: linear-gradient(90deg, #34d399, #06b6d4) !important;
}

div[data-testid="stRadio"] label {
    color: #cccccc !important;
}

div[data-testid="stRadio"] {
    background: rgba(255,255,255,0.03);
    border-radius: 10px;
    padding: 10px;
    border: 1px solid rgba(168,85,247,0.2);
}
</style>
""", unsafe_allow_html=True)

st.title("Test Your Knowledge!")
st.markdown("---")

st.progress(100)
st.caption("Module Progress: 100%")

st.markdown("<p style='color:#9ca3af;font-size:1.1rem;'>Answer all 10 questions carefully and hit Submit to see your score!</p>", unsafe_allow_html=True)
st.markdown("---")

score = 0
total = 10

st.subheader("Q1. What does AI stand for?")
q1 = st.radio("", ["Automated Intelligence", "Artificial Intelligence", "Advanced Integration", "Automated Integration"], key="q1", index=None)

st.markdown("---")
st.subheader("Q2. Which type of AI exists today?")
q2 = st.radio("", ["Super AI", "General AI", "Narrow AI", "All of the above"], key="q2", index=None)

st.markdown("---")
st.subheader("Q3. What is Machine Learning?")
q3 = st.radio("", ["A robot that thinks", "A subset of AI that learns from data", "A programming language", "A type of computer hardware"], key="q3", index=None)

st.markdown("---")
st.subheader("Q4. Which of these is a Supervised Learning example?")
q4 = st.radio("", ["Customer segmentation", "Anomaly detection", "Email spam detection", "Topic modeling"], key="q4", index=None)

st.markdown("---")
st.subheader("Q5. What is Overfitting?")
q5 = st.radio("", ["Model performs well on new data", "Model is too simple", "Model memorizes training data but fails on new data", "Model has too little data"], key="q5", index=None)

st.markdown("---")
st.subheader("Q6. What does CNN stand for?")
q6 = st.radio("", ["Central Neural Network", "Convolutional Neural Network", "Connected Node Network", "Computed Neuron Network"], key="q6", index=None)

st.markdown("---")
st.subheader("Q7. What is Backpropagation?")
q7 = st.radio("", ["A method to collect data", "An algorithm to train neural networks by adjusting weights", "A type of activation function", "A way to visualize data"], key="q7", index=None)

st.markdown("---")
st.subheader("Q8. What are GANs used for?")
q8 = st.radio("", ["Sorting data", "Generating realistic fake data like images and videos", "Cleaning datasets", "Measuring model accuracy"], key="q8", index=None)

st.markdown("---")
st.subheader("Q9. What is Transfer Learning?")
q9 = st.radio("", ["Training a model from scratch", "Moving data between servers", "Reusing a pre-trained model for a new task", "Transferring weights to a new computer"], key="q9", index=None)

st.markdown("---")
st.subheader("Q10. Which tool is developed by Google for building AI models?")
q10 = st.radio("", ["PyTorch", "Scikit-learn", "TensorFlow", "Keras only"], key="q10", index=None)

if st.button("Submit Quiz"):
    if q1 == "Artificial Intelligence": score += 1
    if q2 == "Narrow AI": score += 1
    if q3 == "A subset of AI that learns from data": score += 1
    if q4 == "Email spam detection": score += 1
    if q5 == "Model memorizes training data but fails on new data": score += 1
    if q6 == "Convolutional Neural Network": score += 1
    if q7 == "An algorithm to train neural networks by adjusting weights": score += 1
    if q8 == "Generating realistic fake data like images and videos": score += 1
    if q9 == "Reusing a pre-trained model for a new task": score += 1
    if q10 == "TensorFlow": score += 1

    st.markdown("---")
    st.header(f"Your Score: {score} / {total}")

    if score == 10:
        st.balloons()
        st.success("Perfect Score! You are an AI/ML/DL Master!")
    elif score >= 7:
        st.snow()
        st.success("Great job! You have a strong understanding of AI/ML/DL!")
    elif score >= 5:
        st.warning("Good effort! Review the sections you missed and try again!")
        st.info("Tip: Go back and re-read the sections where you were unsure!")
    else:
        st.error("Keep learning! Go back and review the modules carefully.")
        st.info("Tip: Start from the AI section and take notes this time!")

st.markdown("---")
st.markdown("""
<div style='text-align:center; padding: 20px 0;'>
    <p style='color:#4b5563;font-family:Rajdhani,sans-serif;font-size:0.85rem;letter-spacing:2px;'>
        BUILT WITH PYTHON & STREAMLIT &nbsp;|&nbsp; AI/ML/DL LEARNING MODULE &nbsp;|&nbsp; 2026
    </p>
</div>
""", unsafe_allow_html=True)