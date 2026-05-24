import streamlit as st

st.set_page_config(page_title="Machine Learning", page_icon="📊", layout="wide")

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
    background: linear-gradient(90deg, #06b6d4, #a855f7, #34d399, #06b6d4) !important;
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

.stProgress > div > div {
    background: linear-gradient(90deg, #06b6d4, #a855f7) !important;
}
</style>
""", unsafe_allow_html=True)

st.title("Machine Learning (ML)")
st.markdown("---")

st.progress(40)
st.caption("Module Progress: 40%")

st.header("1. What is Machine Learning?")
st.markdown("""
Machine Learning is a **subset of AI** that gives computers the ability to learn from data and improve their performance over time — without being explicitly programmed for every task.

Instead of writing rules manually, in ML you feed data to an algorithm and it **finds the patterns and rules by itself**. The more data it sees, the better it gets at making predictions or decisions.

Think of it this way — instead of telling a computer "if the email has the word lottery, mark it spam", you show it thousands of spam and non-spam emails and it figures out the rules on its own.
""")

st.header("2. Types of Machine Learning")
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div style='background:linear-gradient(135deg,rgba(6,182,212,0.15),rgba(0,13,26,0.9));border:1px solid rgba(6,182,212,0.6);border-radius:12px;padding:20px;'>
    <h3 style='color:#06b6d4;'>Supervised Learning</h3>
    <p style='color:#cccccc;'>The algorithm is trained on labeled data — meaning every input has a correct output already provided. The model learns to map inputs to outputs.</p>
    <p style='color:#06b6d4;font-weight:bold;'>Examples: Spam detection, house price prediction, image classification</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div style='background:linear-gradient(135deg,rgba(168,85,247,0.15),rgba(13,0,40,0.9));border:1px solid rgba(168,85,247,0.6);border-radius:12px;padding:20px;'>
    <h3 style='color:#a855f7;'>Unsupervised Learning</h3>
    <p style='color:#cccccc;'>The algorithm is given data without labels and must find hidden patterns or groupings on its own without any guidance.</p>
    <p style='color:#a855f7;font-weight:bold;'>Examples: Customer segmentation, anomaly detection, topic modeling</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div style='background:linear-gradient(135deg,rgba(52,211,153,0.15),rgba(0,13,26,0.9));border:1px solid rgba(52,211,153,0.6);border-radius:12px;padding:20px;'>
    <h3 style='color:#34d399;'>Reinforcement Learning</h3>
    <p style='color:#cccccc;'>The algorithm learns by trial and error — it takes actions in an environment and receives rewards or penalties based on results.</p>
    <p style='color:#34d399;font-weight:bold;'>Examples: Game playing AI, robotics, self-driving cars</p>
    </div>
    """, unsafe_allow_html=True)

st.header("3. Key ML Algorithms")
st.markdown("""
- **Linear Regression** → Predicts a continuous value based on input features. Example: Predicting house prices based on size and location. It draws a straight line that best fits the data points.

- **Logistic Regression** → Used for classification problems where the output is a category. Example: Predicting whether an email is spam or not spam based on its content.

- **Decision Trees** → Makes decisions by splitting data into branches based on feature values. Easy to understand and visualize. Example: Diagnosing a disease based on symptoms.

- **Random Forest** → Combines hundreds of Decision Trees and takes a majority vote for the final prediction. Much more accurate and reliable than a single tree.

- **Support Vector Machine (SVM)** → Finds the best boundary line that separates different classes of data. Very effective for high-dimensional data like text classification.

- **K-Nearest Neighbors (KNN)** → Classifies a data point based on the majority class of its K closest neighbors in the dataset. Simple but effective for small datasets.

- **K-Means Clustering** → Groups data into K clusters based on similarity. Used in customer segmentation and image compression.
""")

st.header("4. Training & Testing")
st.markdown("""
Before deploying an ML model, it must be properly trained and tested:

- **Training Data** → The portion of data used to teach the model. The model learns patterns from this data. Typically 70-80% of total data.
- **Testing Data** → The portion kept separate and used to evaluate how well the model performs on new unseen data. Typically 20-30% of total data.
- **Validation Data** → Sometimes a third split is used during training to fine-tune the model and prevent overfitting.

The goal is for the model to perform well not just on training data but on completely new data it has never seen before — this is called **generalization**.
""")

st.header("5. Overfitting & Underfitting")
col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div style='background:linear-gradient(135deg,rgba(248,113,113,0.15),rgba(13,0,40,0.9));border:1px solid rgba(248,113,113,0.6);border-radius:12px;padding:20px;'>
    <h3 style='color:#f87171;'>Overfitting</h3>
    <p style='color:#cccccc;'>The model learns the training data too well — including the noise and random fluctuations. It performs excellently on training data but poorly on new data.</p>
    <p style='color:#cccccc;'><b>Analogy:</b> A student who memorizes answers without understanding the concept — fails on new questions.</p>
    <p style='color:#f87171;font-weight:bold;'>Fix: Use more data, simplify the model, or use regularization techniques.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div style='background:linear-gradient(135deg,rgba(251,191,36,0.15),rgba(13,0,40,0.9));border:1px solid rgba(251,191,36,0.6);border-radius:12px;padding:20px;'>
    <h3 style='color:#fbbf24;'>Underfitting</h3>
    <p style='color:#cccccc;'>The model is too simple to capture the underlying patterns in the data. It performs poorly on both training data and new data.</p>
    <p style='color:#cccccc;'><b>Analogy:</b> A student who barely studied and cannot answer even basic questions.</p>
    <p style='color:#fbbf24;font-weight:bold;'>Fix: Use a more complex model, add more features, or train for longer.</p>
    </div>
    """, unsafe_allow_html=True)

st.header("6. How to Get Started in ML")
st.markdown("""
Here is a clear roadmap to start your Machine Learning journey:

1. **Learn Python** → Python is the primary language for ML. Focus on basics, lists, functions, and libraries.
2. **Learn Mathematics** → Linear algebra, probability, and statistics form the foundation of ML algorithms.
3. **Learn NumPy & Pandas** → Essential Python libraries for handling and manipulating data.
4. **Learn Scikit-learn** → The best beginner-friendly ML library with ready-to-use algorithms.
5. **Work on Projects** → Apply what you learn by building real projects like price predictors or spam classifiers.
6. **Learn from Datasets** → Practice on real datasets from platforms like Kaggle and UCI ML Repository.
7. **Progress to Deep Learning** → Once comfortable with ML, move on to neural networks and deep learning.
""")

st.success("You have completed the Machine Learning section! Head to the Deep Learning section to continue.")



st.markdown("---")
st.markdown("""
<div style='text-align:center; padding: 20px 0;'>
    <p style='color:#4b5563;font-family:Rajdhani,sans-serif;font-size:0.85rem;letter-spacing:2px;'>
        BUILT WITH PYTHON & STREAMLIT &nbsp;|&nbsp; AI/ML/DL LEARNING MODULE &nbsp;|&nbsp; 2026
    </p>
</div>
""", unsafe_allow_html=True)