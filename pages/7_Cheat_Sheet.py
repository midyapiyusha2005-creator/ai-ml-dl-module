import streamlit as st

st.set_page_config(page_title="Cheat Sheet", page_icon="📋", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Rajdhani:wght@400;600;700&display=swap');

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
.block-container {
    padding-top: 1rem !important;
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
    background: linear-gradient(90deg, #06b6d4, #a855f7, #fbbf24, #06b6d4) !important;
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
    border-left: 4px solid #06b6d4;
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
    border-color: rgba(6,182,212,0.2) !important;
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
    box-shadow: 0 8px 30px rgba(6,182,212,0.25);
    cursor: pointer;
}
</style>
""", unsafe_allow_html=True)

st.title("AI / ML / DL Cheat Sheet")
st.markdown("---")
st.markdown("<p style='color:#9ca3af;font-size:1.1rem;'>A quick reference summary of everything covered in this module!</p>", unsafe_allow_html=True)

# AI Section
st.header("Artificial Intelligence (AI)")
col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div style='background:linear-gradient(135deg,rgba(168,85,247,0.15),rgba(13,0,40,0.9));border:1px solid rgba(168,85,247,0.6);border-radius:12px;padding:20px;'>
    <p style='color:#a855f7;font-weight:bold;font-size:1.1rem;margin-bottom:10px;'>Types of AI</p>
    <p style='color:#cccccc;margin:0;'>• Narrow AI → One specific task<br>• General AI → Any human task (research)<br>• Super AI → Beyond humans (theoretical)</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div style='background:linear-gradient(135deg,rgba(6,182,212,0.15),rgba(0,13,26,0.9));border:1px solid rgba(6,182,212,0.6);border-radius:12px;padding:20px;'>
    <p style='color:#06b6d4;font-weight:bold;font-size:1.1rem;margin-bottom:10px;'>Key AI Concepts</p>
    <p style='color:#cccccc;margin:0;'>• Machine Perception → AI senses the world<br>• NLP → AI understands language<br>• AI Ethics → Fairness, privacy, accountability</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ML Section
st.header("Machine Learning (ML)")
col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div style='background:linear-gradient(135deg,rgba(52,211,153,0.15),rgba(0,13,26,0.9));border:1px solid rgba(52,211,153,0.6);border-radius:12px;padding:20px;'>
    <p style='color:#34d399;font-weight:bold;font-size:1.1rem;margin-bottom:10px;'>Types of ML</p>
    <p style='color:#cccccc;margin:0;'>• Supervised → Labeled data<br>• Unsupervised → No labels<br>• Reinforcement → Trial & error</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div style='background:linear-gradient(135deg,rgba(251,191,36,0.15),rgba(13,0,40,0.9));border:1px solid rgba(251,191,36,0.6);border-radius:12px;padding:20px;'>
    <p style='color:#fbbf24;font-weight:bold;font-size:1.1rem;margin-bottom:10px;'>Key ML Algorithms</p>
    <p style='color:#cccccc;margin:0;'>• Linear Regression → Predict numbers<br>• Decision Trees → Yes/No decisions<br>• Random Forest → Many trees combined<br>• KNN → Classify by neighbors<br>• SVM → Find best boundary</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# DL Section
st.header("Deep Learning (DL)")
col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div style='background:linear-gradient(135deg,rgba(236,72,153,0.15),rgba(13,0,40,0.9));border:1px solid rgba(236,72,153,0.6);border-radius:12px;padding:20px;'>
    <p style='color:#ec4899;font-weight:bold;font-size:1.1rem;margin-bottom:10px;'>Neural Network Layers</p>
    <p style='color:#cccccc;margin:0;'>• Input Layer → Receives raw data<br>• Hidden Layers → Learns patterns<br>• Output Layer → Produces result</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div style='background:linear-gradient(135deg,rgba(168,85,247,0.15),rgba(13,0,40,0.9));border:1px solid rgba(168,85,247,0.6);border-radius:12px;padding:20px;'>
    <p style='color:#a855f7;font-weight:bold;font-size:1.1rem;margin-bottom:10px;'>Key DL Concepts</p>
    <p style='color:#cccccc;margin:0;'>• CNN → For images & videos<br>• RNN/LSTM → For sequences & text<br>• GAN → Generates realistic fake data<br>• Transfer Learning → Reuse pre-trained models<br>• Backpropagation → How models learn</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Activation Functions
st.header("Activation Functions")
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""
    <div style='background:linear-gradient(135deg,rgba(6,182,212,0.15),rgba(0,13,26,0.9));border:1px solid rgba(6,182,212,0.6);border-radius:12px;padding:16px;text-align:center;'>
    <p style='color:#06b6d4;font-weight:bold;font-size:1.1rem;margin-bottom:6px;'>ReLU</p>
    <p style='color:#cccccc;font-size:0.9rem;margin:0;'>Output = max(0, input)<br>Best for hidden layers</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div style='background:linear-gradient(135deg,rgba(168,85,247,0.15),rgba(13,0,40,0.9));border:1px solid rgba(168,85,247,0.6);border-radius:12px;padding:16px;text-align:center;'>
    <p style='color:#a855f7;font-weight:bold;font-size:1.1rem;margin-bottom:6px;'>Sigmoid</p>
    <p style='color:#cccccc;font-size:0.9rem;margin:0;'>Output = 0 to 1<br>Best for binary output</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div style='background:linear-gradient(135deg,rgba(236,72,153,0.15),rgba(13,0,40,0.9));border:1px solid rgba(236,72,153,0.6);border-radius:12px;padding:16px;text-align:center;'>
    <p style='color:#ec4899;font-weight:bold;font-size:1.1rem;margin-bottom:6px;'>Softmax</p>
    <p style='color:#cccccc;font-size:0.9rem;margin:0;'>Output = probabilities<br>Best for multi-class</p>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div style='background:linear-gradient(135deg,rgba(251,191,36,0.15),rgba(13,0,40,0.9));border:1px solid rgba(251,191,36,0.6);border-radius:12px;padding:16px;text-align:center;'>
    <p style='color:#fbbf24;font-weight:bold;font-size:1.1rem;margin-bottom:6px;'>Tanh</p>
    <p style='color:#cccccc;font-size:0.9rem;margin:0;'>Output = -1 to 1<br>Centered at zero</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Key Differences
st.header("AI vs ML vs DL")
st.markdown("""
| | AI | ML | DL |
|--|----|----|-----|
| **Definition** | Machines that think | Machines that learn from data | Machines that learn using neural networks |
| **Subset of** | — | AI | ML & AI |
| **Data needed** | Low | Medium | Very High |
| **Computing power** | Low | Medium | Very High |
| **Examples** | Siri, Chess AI | Spam filter, Price prediction | ChatGPT, Image recognition |
""")

st.markdown("<br>", unsafe_allow_html=True)

# Tools
st.header("Key Tools & Platforms")
col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div style='background:linear-gradient(135deg,rgba(6,182,212,0.15),rgba(0,13,26,0.9));border:1px solid rgba(6,182,212,0.6);border-radius:12px;padding:20px;'>
    <p style='color:#06b6d4;font-weight:bold;font-size:1.1rem;margin-bottom:10px;'>Frameworks</p>
    <p style='color:#cccccc;margin:0;'>
        • <a href='https://tensorflow.org' target='_blank' style='color:#06b6d4;'>TensorFlow</a> → Google<br>
        • <a href='https://pytorch.org' target='_blank' style='color:#a855f7;'>PyTorch</a> → Meta<br>
        • <a href='https://keras.io' target='_blank' style='color:#ec4899;'>Keras</a> → High-level DL API<br>
        • <a href='https://scikit-learn.org' target='_blank' style='color:#34d399;'>Scikit-learn</a> → Classical ML
    </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div style='background:linear-gradient(135deg,rgba(168,85,247,0.15),rgba(13,0,40,0.9));border:1px solid rgba(168,85,247,0.6);border-radius:12px;padding:20px;'>
    <p style='color:#a855f7;font-weight:bold;font-size:1.1rem;margin-bottom:10px;'>Platforms</p>
    <p style='color:#cccccc;margin:0;'>
        • <a href='https://colab.research.google.com' target='_blank' style='color:#fbbf24;'>Google Colab</a> → Free cloud coding<br>
        • <a href='https://huggingface.co' target='_blank' style='color:#06b6d4;'>Hugging Face</a> → Pre-trained models<br>
        • <a href='https://kaggle.com' target='_blank' style='color:#34d399;'>Kaggle</a> → Datasets & competitions<br>
        • <a href='https://jupyter.org' target='_blank' style='color:#ec4899;'>Jupyter Notebook</a> → Local coding
    </p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)
st.markdown("---")
st.success("You now have everything you need to start your AI/ML/DL journey!")


st.markdown("---")
st.markdown("""
<div style='text-align:center; padding: 20px 0;'>
    <p style='color:#4b5563;font-family:Rajdhani,sans-serif;font-size:0.85rem;letter-spacing:2px;'>
        BUILT WITH PYTHON & STREAMLIT &nbsp;|&nbsp; AI/ML/DL LEARNING MODULE &nbsp;|&nbsp; 2026
    </p>
</div>
""", unsafe_allow_html=True)