import streamlit as st

st.set_page_config(page_title="Artificial Intelligence", page_icon="🤖", layout="wide")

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

h2 {
    color: #ffffff !important;
    font-family: 'Rajdhani', sans-serif !important;
    font-weight: 700 !important;
    border-left: 4px solid #a855f7;
    padding-left: 16px;
    margin-left: 8px;
}

h3 {
    color: #06b6d4 !important;
    font-family: 'Rajdhani', sans-serif !important;
    font-weight: 600 !important;
}

p, li {
    color: #cccccc !important;
    font-size: 1rem !important;
    line-height: 1.8 !important;
}

hr {
    border-color: rgba(168,85,247,0.2) !important;
}

div[data-testid="stAlert"] {
    border-radius: 12px !important;
    border: none !important;
    padding: 20px !important;
    background: rgba(168,85,247,0.1) !important;
}

div[data-testid="stButton"] button {
    background: linear-gradient(135deg, #a855f7, #06b6d4);
    color: white !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: bold !important;
    padding: 10px 30px !important;
    font-size: 1rem !important;
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}

div[data-testid="stButton"] button:hover {
    transform: scale(1.05);
    box-shadow: 0 0 20px rgba(168,85,247,0.5);
}

div[data-testid="stHorizontalBlock"] > div {
    transition: transform 0.3s ease, box-shadow 0.3s ease;
    border-radius: 12px;
}

div[data-testid="stHorizontalBlock"] > div:hover {
    transform: scale(1.03);
    box-shadow: 0 8px 30px rgba(168,85,247,0.25);
    cursor: pointer;
}

.stProgress > div > div {
    background: linear-gradient(90deg, #a855f7, #06b6d4) !important;
}
</style>
""", unsafe_allow_html=True)

st.title("Artificial Intelligence (AI)")
st.markdown("---")

st.progress(20)
st.caption("Module Progress: 20%")

st.header("1. What is AI?")
st.markdown("""
Artificial Intelligence is the science of building machines that can **think, reason, learn, and make decisions** the way humans do.
It combines computer science, mathematics, and data to create systems that can solve complex problems without being explicitly programmed for every situation.

AI is not just about robots — it powers the apps you use daily like Google, Netflix, and Spotify.
When Netflix recommends a show or Gmail filters your spam, that is AI working behind the scenes.

The ultimate goal of AI is to create systems that can **perceive their environment, understand context, and take actions** that maximize the chance of achieving a goal.
""")

st.header("2. Types of AI")
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div style='background:linear-gradient(135deg,rgba(168,85,247,0.15),rgba(13,0,40,0.9));border:1px solid rgba(168,85,247,0.6);border-radius:12px;padding:20px;'>
    <h3 style='color:#a855f7;'>Narrow AI</h3>
    <p style='color:#cccccc;'>Designed to perform one specific task and does it extremely well — often better than humans. It cannot think beyond its defined purpose.</p>
    <p style='color:#a855f7;font-weight:bold;'>Examples: Siri, Google Search, Chess AI, Face Recognition</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div style='background:linear-gradient(135deg,rgba(6,182,212,0.15),rgba(0,13,26,0.9));border:1px solid rgba(6,182,212,0.6);border-radius:12px;padding:20px;'>
    <h3 style='color:#06b6d4;'>General AI</h3>
    <p style='color:#cccccc;'>Can perform any intellectual task that a human can do. It would be able to reason, plan, learn across completely different domains.</p>
    <p style='color:#06b6d4;font-weight:bold;'>Status: Still in research phase!</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div style='background:linear-gradient(135deg,rgba(236,72,153,0.15),rgba(13,0,40,0.9));border:1px solid rgba(236,72,153,0.6);border-radius:12px;padding:20px;'>
    <h3 style='color:#ec4899;'>Super AI</h3>
    <p style='color:#cccccc;'>Would surpass all human intelligence combined — better than humans at science, creativity, and social skills.</p>
    <p style='color:#ec4899;font-weight:bold;'>Status: Does not exist yet!</p>
    </div>
    """, unsafe_allow_html=True)

st.header("3. How Does AI Think?")
st.markdown("""
AI thinks by combining **rules, data, and algorithms** to arrive at conclusions and decisions.

- **Rules** → Predefined conditions that tell AI what to do in specific situations. Example: "If email contains the word 'lottery', mark as spam."
- **Data** → AI is fed massive amounts of data to learn patterns. The more quality data it gets, the smarter it becomes.
- **Algorithms** → Step-by-step mathematical instructions that process data and produce outputs. Different problems use different algorithms.

Together, these three components allow AI to take raw input (like an image or sentence) and produce a meaningful output (like identifying a face or translating text).
""")
st.info("AI systems improve over time by processing large amounts of data and identifying patterns — similar to how humans learn through experience.")

st.header("4. Narrow AI vs General AI vs Super AI")
st.markdown("""
| Type | Capability | Example | Current Status |
|------|-----------|---------|----------------|
| Narrow AI | One specific task | ChatGPT, Siri, AlphaGo | Exists and widely used |
| General AI | Any human-like task | — | Under active research |
| Super AI | Beyond all human intelligence | — | Theoretical only |

Most AI we interact with today is **Narrow AI**. While it seems impressive, it has no real understanding — it simply recognizes patterns in data it was trained on.
""")

st.header("5. AI Algorithms Overview")
st.markdown("""
AI uses a wide variety of algorithms depending on the problem it is solving:

- **Search Algorithms** → Used to find the best possible solution among many options. Example: Google finds the most relevant page among billions.
- **Decision Trees** → AI makes decisions by asking a series of yes/no questions, like a flowchart. Used in medical diagnosis and fraud detection.
- **Neural Networks** → Inspired by the human brain, these are layers of connected nodes that process information. The foundation of modern AI.
- **Natural Language Processing Algorithms** → Allow AI to read, understand, and generate human language. Powers chatbots, translators, and voice assistants.
- **Reinforcement Learning** → AI learns by trial and error, receiving rewards for correct actions. Used to train game-playing AI like AlphaGo.
""")

st.header("6. Machine Perception")
st.markdown("""
Machine Perception is how AI **senses and interprets the real world** through data inputs similar to human senses:

- **Computer Vision** → AI analyzes images and videos to identify objects, faces, scenes, and movements. Used in self-driving cars, medical imaging, and security cameras.
- **Speech Recognition** → AI converts spoken words into text and understands meaning. Powers Siri, Alexa, Google Assistant, and transcription tools.
- **Text Understanding** → AI reads and comprehends written language, extracts meaning, and responds intelligently. Used in chatbots, search engines, and document analysis.
- **Sensor Perception** → AI processes data from physical sensors like temperature, pressure, or motion. Used in smart devices and industrial automation.
""")
st.info("Example: Your phone's Face ID uses Computer Vision to map your face and verify your identity in milliseconds.")

st.header("7. Natural Language Processing (NLP)")
st.markdown("""
NLP is the branch of AI that enables machines to **read, understand, interpret, and generate human language** in a meaningful way.

- **Tokenization** → Breaking down sentences into individual words or phrases so the AI can process them one at a time.
- **Sentiment Analysis** → Determining whether a piece of text expresses a positive, negative, or neutral emotion. Used in product reviews and social media monitoring.
- **Machine Translation** → Automatically converting text from one language to another while preserving meaning. Example: Google Translate.
- **Text Generation** → AI produces human-like text based on a given prompt. This is exactly how ChatGPT and Claude work.
- **Named Entity Recognition** → AI identifies names of people, places, organizations, and dates within text automatically.
""")
st.info("Every time you use Google Translate, get autocomplete suggestions, or chat with an AI assistant — that is NLP working in real time.")

st.header("8. AI Ethics & Future")
st.markdown("""
As AI becomes more powerful and widespread, it raises important ethical and societal questions:

- **Bias & Fairness** → AI trained on biased data can produce unfair outcomes. For example, facial recognition systems have shown higher error rates for darker skin tones.
- **Privacy** → AI systems collect and process enormous amounts of personal data, raising serious concerns about surveillance and data ownership.
- **Job Displacement** → Automation powered by AI may replace certain repetitive jobs, requiring society to rethink education and workforce training.
- **Accountability** → When an AI system makes a harmful decision, it is unclear who is legally and morally responsible.
- **Transparency** → Many AI models are black boxes — even their creators cannot fully explain why they make certain decisions.
""")
st.warning("The global AI community is working toward building systems that are fair, explainable, accountable, and designed to benefit all of humanity.")

st.header("9. Famous AI Models")
st.markdown("""
| AI Model | Company | What it does |
|----------|---------|--------------|
| ChatGPT | OpenAI | Advanced conversational AI for writing, coding, and reasoning |
| Gemini | Google | Multimodal AI that understands text, images, and audio |
| Claude | Anthropic | Safe and helpful AI assistant focused on accuracy and ethics |
| DALL·E | OpenAI | Generates highly realistic images from text descriptions |
| Midjourney | Midjourney Inc. | AI art generation tool popular among designers and creators |
| AlphaFold | DeepMind | Predicts protein structures, revolutionizing medical research |
| Whisper | OpenAI | Highly accurate speech recognition and transcription model |
""")

st.header("10. AI Tools & Platforms")
st.markdown("""
These are the most widely used tools and platforms for building and experimenting with AI:

- **TensorFlow** → Developed by Google, one of the most popular open-source frameworks for building and training AI models at scale.
- **PyTorch** → Developed by Meta, preferred by researchers for its flexibility and dynamic computation approach.
- **Hugging Face** → A platform hosting thousands of pre-trained AI models that developers can download and use immediately.
- **Google Colab** → A free cloud-based platform that lets you write and run AI code in your browser without any local setup.
- **Scikit-learn** → A beginner-friendly Python library for classical machine learning algorithms like regression and classification.
- **Keras** → A high-level neural network API that runs on top of TensorFlow, making deep learning more accessible.
""")

st.success("You have completed the AI section! Head to the Machine Learning section to continue your journey.")

st.markdown("---")
st.markdown("""
<div style='text-align:center; padding: 20px 0;'>
    <p style='color:#4b5563;font-family:Rajdhani,sans-serif;font-size:0.85rem;letter-spacing:2px;'>
        BUILT WITH PYTHON & STREAMLIT &nbsp;|&nbsp; AI/ML/DL LEARNING MODULE &nbsp;|&nbsp; 2026
    </p>
</div>
""", unsafe_allow_html=True)