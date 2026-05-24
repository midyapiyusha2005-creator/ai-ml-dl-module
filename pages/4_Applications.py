import streamlit as st

st.set_page_config(page_title="Real World Applications", page_icon="🌍", layout="wide")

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
    background: linear-gradient(90deg, #fbbf24, #f87171, #a855f7, #fbbf24) !important;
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

h2 {
    color: #ffffff !important;
    font-family: 'Rajdhani', sans-serif !important;
    font-weight: 700 !important;
    border-left: 4px solid #fbbf24;
    padding-left: 16px;
    margin-left: 8px;
}

h3 {
    color: #fbbf24 !important;
    font-family: 'Rajdhani', sans-serif !important;
    font-weight: 600 !important;
}

p, li {
    color: #cccccc !important;
    font-size: 1rem !important;
    line-height: 1.8 !important;
}

hr {
    border-color: rgba(251,191,36,0.2) !important;
}

div[data-testid="stAlert"] {
    border-radius: 12px !important;
    border: none !important;
    padding: 20px !important;
}

div[data-testid="stHorizontalBlock"] > div {
    transition: transform 0.3s ease, box-shadow 0.3s ease;
    border-radius: 12px;
}

div[data-testid="stHorizontalBlock"] > div:hover {
    transform: scale(1.03);
    box-shadow: 0 8px 30px rgba(251,191,36,0.25);
    cursor: pointer;
}

.stProgress > div > div {
    background: linear-gradient(90deg, #fbbf24, #f87171) !important;
}
</style>
""", unsafe_allow_html=True)

st.title("Real World Applications")
st.markdown("---")

st.progress(80)
st.caption("Module Progress: 80%")

st.header("1. AI/ML/DL in Healthcare")
st.markdown("""
- **Medical Imaging** → Deep Learning models analyze X-rays, MRI scans, and CT scans to detect tumors, fractures, and diseases with accuracy matching or exceeding expert radiologists.
- **Drug Discovery** → AI models like AlphaFold predict protein structures, drastically reducing the time and cost of discovering new medicines from decades to months.
- **Patient Diagnosis** → ML algorithms analyze patient history, symptoms, and test results to assist doctors in making faster and more accurate diagnoses.
- **Personalized Treatment** → AI analyzes genetic data to recommend treatments tailored specifically to individual patients rather than using a one-size-fits-all approach.
- **Robot-Assisted Surgery** → AI-powered surgical robots assist surgeons with greater precision, smaller incisions, and faster recovery times for patients.
""")

st.header("2. AI/ML/DL in Finance")
st.markdown("""
- **Fraud Detection** → ML models analyze thousands of transactions per second and flag unusual patterns that indicate fraudulent activity in real time.
- **Algorithmic Trading** → AI systems analyze market data and execute trades at speeds impossible for humans, making split-second decisions based on patterns and predictions.
- **Credit Scoring** → ML models evaluate a person's creditworthiness more accurately by analyzing a wider range of data points beyond just credit history.
- **Risk Assessment** → Banks use AI to assess loan risks, investment risks, and market volatility with far greater precision than traditional statistical models.
- **Customer Service** → AI chatbots handle millions of customer queries simultaneously, providing instant responses for account inquiries, transactions, and support.
""")

st.header("3. AI/ML/DL in Technology")
st.markdown("""
- **Search Engines** → Google uses deep learning to understand the intent behind search queries and deliver the most relevant results from billions of pages.
- **Recommendation Systems** → Netflix, YouTube, and Spotify use ML to analyze your behavior and recommend content you are likely to enjoy.
- **Virtual Assistants** → Siri, Alexa, and Google Assistant use NLP and speech recognition to understand and respond to natural voice commands.
- **Spam Filtering** → Email providers use ML classifiers that continuously learn and adapt to new spam techniques to keep inboxes clean.
- **Code Assistance** → Tools like GitHub Copilot use large language models to suggest and auto-complete code, dramatically increasing developer productivity.
""")

st.header("4. AI/ML/DL in Transportation")
st.markdown("""
- **Self-Driving Cars** → Companies like Tesla and Waymo use computer vision, deep learning, and reinforcement learning to enable vehicles to navigate roads autonomously.
- **Traffic Management** → AI systems analyze real-time traffic data to optimize signal timings, reduce congestion, and improve overall city traffic flow.
- **Route Optimization** → Logistics companies use ML to calculate the most efficient delivery routes, saving fuel, time, and operational costs significantly.
- **Predictive Maintenance** → Airlines and railway companies use AI to predict equipment failures before they happen, preventing accidents and reducing downtime.
- **Ride Sharing** → Platforms like Uber and Lyft use ML to match drivers with riders, predict demand, and dynamically set prices based on real-time conditions.
""")

st.header("5. AI/ML/DL in Education")
st.markdown("""
- **Personalized Learning** → AI platforms analyze each student's strengths and weaknesses and adapt the curriculum to their individual pace and learning style.
- **Intelligent Tutoring** → AI tutors provide instant feedback, answer questions, and guide students through problems at any time of day without human teachers.
- **Automated Grading** → ML models can grade essays, assignments, and exams, freeing teachers to focus on more meaningful interactions with students.
- **Language Learning** → Apps like Duolingo use AI to personalize lessons, track progress, and adjust difficulty based on the learner's performance.
- **Early Intervention** → AI identifies students who are struggling early by analyzing performance patterns, allowing educators to intervene before they fall too far behind.
""")

st.header("6. AI/ML/DL in Entertainment & Creative Arts")
st.markdown("""
- **Content Generation** → AI tools like DALL·E and Midjourney generate stunning artwork, illustrations, and designs from simple text descriptions in seconds.
- **Music Composition** → AI models analyze musical patterns and compose original music in specific styles or genres, assisting musicians and composers.
- **Game Development** → AI creates intelligent non-player characters that adapt to player behavior, making games more challenging and immersive.
- **Film & VFX** → Deep learning is used for de-aging actors, creating realistic CGI characters, and automating time-consuming visual effects processes.
- **Streaming Optimization** → AI compresses and optimizes video streams in real time to deliver the best quality based on your internet connection speed.
""")

st.header("7. AI/ML/DL in Agriculture")
st.markdown("""
- **Crop Disease Detection** → Computer vision models analyze images of crops to identify diseases, pest infestations, and nutrient deficiencies early before they spread.
- **Yield Prediction** → ML models analyze weather patterns, soil data, and historical yields to predict harvest outcomes and help farmers plan better.
- **Precision Irrigation** → AI systems monitor soil moisture and weather forecasts to deliver exactly the right amount of water to crops, reducing waste significantly.
- **Autonomous Farming** → AI-powered tractors and drones can plant seeds, spray fertilizers, and harvest crops with minimal human intervention.
- **Supply Chain Optimization** → ML helps reduce food waste by predicting demand and optimizing the distribution of perishable goods from farm to consumer.
""")
st.markdown("---")
st.markdown("""
<div style='text-align:center; padding: 20px 0;'>
    <p style='color:#4b5563;font-family:Rajdhani,sans-serif;font-size:0.85rem;letter-spacing:2px;'>
        BUILT WITH PYTHON & STREAMLIT &nbsp;|&nbsp; AI/ML/DL LEARNING MODULE &nbsp;|&nbsp; 2026
    </p>
</div>
""", unsafe_allow_html=True)