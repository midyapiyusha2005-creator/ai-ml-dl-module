import streamlit as st

st.set_page_config(page_title="Glossary", page_icon="📖", layout="wide")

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
    background: linear-gradient(90deg, #f87171, #fbbf24, #a855f7, #f87171) !important;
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
    border-color: rgba(248,113,113,0.2) !important;
}

div[data-testid="stTextInput"] input {
    background: rgba(168,85,247,0.1) !important;
    border: 1px solid rgba(168,85,247,0.4) !important;
    border-radius: 8px !important;
    color: #ffffff !important;
    font-family: 'Rajdhani', sans-serif !important;
    font-size: 1rem !important;
    padding: 10px !important;
}

div[data-testid="stAlert"] {
    border-radius: 12px !important;
    border: none !important;
    padding: 20px !important;
}
</style>
""", unsafe_allow_html=True)

st.title("Glossary of Terms")
st.markdown("---")
st.markdown("<p style='color:#9ca3af;font-size:1.1rem;'>A quick reference guide to all key AI/ML/DL terms used in this module.</p>", unsafe_allow_html=True)

search = st.text_input("Search a term...", placeholder="Type a word e.g. Neural Network")

glossary = {
    "Artificial Intelligence (AI)": "The science of building machines that can think, learn, and make decisions like humans.",
    "Machine Learning (ML)": "A subset of AI that enables computers to learn from data without being explicitly programmed.",
    "Deep Learning (DL)": "A subset of ML that uses multi-layered neural networks to learn from massive amounts of data.",
    "Neural Network": "A computational system inspired by the human brain, made up of layers of connected nodes that process information.",
    "Algorithm": "A step-by-step set of mathematical instructions used by AI to solve problems or make predictions.",
    "Training Data": "The dataset used to teach a machine learning model to recognize patterns and make predictions.",
    "Testing Data": "A separate dataset used to evaluate how well a trained model performs on new unseen data.",
    "Overfitting": "When a model learns training data too well including noise, causing poor performance on new data.",
    "Underfitting": "When a model is too simple to capture patterns in data, performing poorly on both training and new data.",
    "Supervised Learning": "A type of ML where the model is trained on labeled data with known correct outputs.",
    "Unsupervised Learning": "A type of ML where the model finds hidden patterns in data without any labels or guidance.",
    "Reinforcement Learning": "A type of ML where an agent learns by trial and error, receiving rewards or penalties for its actions.",
    "CNN (Convolutional Neural Network)": "A deep learning architecture designed for processing grid-like data such as images and videos.",
    "RNN (Recurrent Neural Network)": "A neural network designed for sequential data like text and speech, with memory of previous inputs.",
    "LSTM (Long Short-Term Memory)": "An advanced RNN variant that can remember long-term dependencies in sequential data.",
    "GAN (Generative Adversarial Network)": "A deep learning model with two competing networks — a Generator and Discriminator — used to create realistic fake data.",
    "Transfer Learning": "Reusing a model trained on one task as the starting point for a different but related task.",
    "Backpropagation": "The algorithm used to train neural networks by calculating and propagating errors backward to adjust weights.",
    "Activation Function": "A mathematical function applied to a neuron's output to introduce non-linearity into the network.",
    "ReLU": "Rectified Linear Unit — the most popular activation function that outputs the input if positive, otherwise zero.",
    "Sigmoid": "An activation function that outputs values between 0 and 1, used for binary classification.",
    "Softmax": "An activation function that converts outputs into probabilities summing to 1, used for multi-class classification.",
    "Loss Function": "A measure of how far the model's predictions are from the actual correct answers.",
    "Gradient Descent": "An optimization algorithm that updates model weights in the direction that minimizes the loss function.",
    "Learning Rate": "A hyperparameter that controls how big each weight update step is during training.",
    "Epoch": "One complete pass through the entire training dataset during model training.",
    "Batch Size": "The number of training samples processed together in one forward and backward pass.",
    "Hyperparameter": "Settings configured before training that control the learning process, like learning rate and batch size.",
    "NLP (Natural Language Processing)": "A branch of AI that enables machines to understand, interpret, and generate human language.",
    "Computer Vision": "A field of AI that enables machines to interpret and understand visual information from images and videos.",
    "Feature": "An individual measurable property or characteristic of the data used as input to a model.",
    "Label": "The correct output or answer associated with a training data sample in supervised learning.",
    "Model": "The trained output of a machine learning algorithm that can make predictions on new data.",
    "Bias (in AI Ethics)": "Unfair outcomes produced by AI systems due to prejudiced or unrepresentative training data.",
    "TensorFlow": "An open-source deep learning framework developed by Google for building and training AI models.",
    "PyTorch": "An open-source deep learning framework developed by Meta, popular in research for its flexibility.",
}

st.markdown("---")

if search:
    filtered = {k: v for k, v in glossary.items() if search.lower() in k.lower()}
    if filtered:
        for term, definition in filtered.items():
            st.markdown(f"""
            <div style='background:linear-gradient(135deg,rgba(168,85,247,0.1),rgba(13,0,40,0.9));border:1px solid rgba(168,85,247,0.4);border-radius:10px;padding:16px;margin-bottom:12px;'>
            <p style='color:#a855f7;font-weight:bold;font-size:1.1rem;margin:0 0 6px;'>{term}</p>
            <p style='color:#cccccc;margin:0;'>{definition}</p>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.warning("No terms found. Try a different search word!")
else:
    for term, definition in glossary.items():
        st.markdown(f"""
        <div style='background:linear-gradient(135deg,rgba(168,85,247,0.1),rgba(13,0,40,0.9));border:1px solid rgba(168,85,247,0.4);border-radius:10px;padding:16px;margin-bottom:12px;'>
        <p style='color:#a855f7;font-weight:bold;font-size:1.1rem;margin:0 0 6px;'>{term}</p>
        <p style='color:#cccccc;margin:0;'>{definition}</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("---")
st.markdown("""
<div style='text-align:center; padding: 20px 0;'>
    <p style='color:#4b5563;font-family:Rajdhani,sans-serif;font-size:0.85rem;letter-spacing:2px;'>
        BUILT WITH PYTHON & STREAMLIT &nbsp;|&nbsp; AI/ML/DL LEARNING MODULE &nbsp;|&nbsp; 2026
    </p>
</div>
""", unsafe_allow_html=True)