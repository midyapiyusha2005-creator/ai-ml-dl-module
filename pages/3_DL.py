import streamlit as st

st.set_page_config(page_title="Deep Learning", page_icon="🧠", layout="wide")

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
    background: linear-gradient(90deg, #ec4899, #a855f7, #06b6d4, #ec4899) !important;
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
    border-left: 4px solid #ec4899;
    padding-left: 16px;
    margin-left: 8px;
}

h3 {
    color: #ec4899 !important;
    font-family: 'Rajdhani', sans-serif !important;
    font-weight: 600 !important;
}

p, li {
    color: #cccccc !important;
    font-size: 1rem !important;
    line-height: 1.8 !important;
}

hr {
    border-color: rgba(236,72,153,0.2) !important;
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
    box-shadow: 0 8px 30px rgba(236,72,153,0.25);
    cursor: pointer;
}

.stProgress > div > div {
    background: linear-gradient(90deg, #ec4899, #a855f7) !important;
}
</style>
""", unsafe_allow_html=True)

st.title("Deep Learning (DL)")
st.markdown("---")

st.progress(60)
st.caption("Module Progress: 60%")

st.header("1. What is Deep Learning?")
st.markdown("""
Deep Learning is a **subset of Machine Learning** that uses artificial neural networks with many layers to learn from massive amounts of data.

The word "deep" refers to the **many layers** in the neural network — each layer learns increasingly complex features from the data. For example, in image recognition, the first layer detects edges, the next detects shapes, and deeper layers detect faces or objects.

Deep Learning has revolutionized AI by achieving human-level or superhuman performance in tasks like image recognition, speech recognition, and language understanding — things that were impossible with traditional ML just a decade ago.
""")

st.header("2. What is a Neural Network?")
st.markdown("""
A Neural Network is a computational system **inspired by the human brain**. Just like the brain has billions of neurons connected by synapses, a neural network has nodes connected by weighted links.

Each node receives inputs, applies a mathematical function, and passes the result to the next layer. Through training, the network adjusts the weights of these connections to minimize errors and improve accuracy.

Neural networks are the core building block of all Deep Learning models — from simple image classifiers to complex language models like ChatGPT.
""")

st.header("3. Layers of a Neural Network")
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div style='background:linear-gradient(135deg,rgba(168,85,247,0.15),rgba(13,0,40,0.9));border:1px solid rgba(168,85,247,0.6);border-radius:12px;padding:20px;'>
    <h3 style='color:#a855f7;'>Input Layer</h3>
    <p style='color:#cccccc;'>The first layer that receives raw data as input. Each node in this layer represents one feature of the data.</p>
    <p style='color:#a855f7;font-weight:bold;'>Example: For a 28x28 pixel image, the input layer would have 784 nodes — one for each pixel value.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div style='background:linear-gradient(135deg,rgba(6,182,212,0.15),rgba(0,13,26,0.9));border:1px solid rgba(6,182,212,0.6);border-radius:12px;padding:20px;'>
    <h3 style='color:#06b6d4;'>Hidden Layers</h3>
    <p style='color:#cccccc;'>The middle layers where actual learning happens. Each hidden layer extracts increasingly abstract features from the data.</p>
    <p style='color:#06b6d4;font-weight:bold;'>More hidden layers = deeper network = ability to learn more complex patterns.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div style='background:linear-gradient(135deg,rgba(236,72,153,0.15),rgba(13,0,40,0.9));border:1px solid rgba(236,72,153,0.6);border-radius:12px;padding:20px;'>
    <h3 style='color:#ec4899;'>Output Layer</h3>
    <p style='color:#cccccc;'>The final layer that produces the result. The number of nodes depends on the task.</p>
    <p style='color:#ec4899;font-weight:bold;'>Example: For classifying 10 digits (0-9), the output layer has 10 nodes.</p>
    </div>
    """, unsafe_allow_html=True)

st.header("4. Activation Functions")
st.markdown("""
Activation functions decide **whether a neuron should be activated or not** — they introduce non-linearity into the network, allowing it to learn complex patterns.

- **ReLU (Rectified Linear Unit)** → The most commonly used activation function. Outputs the input directly if positive, otherwise outputs zero. Simple, fast, and very effective for hidden layers.

- **Sigmoid** → Converts any input into a value between 0 and 1. Useful for binary classification problems where you need a probability output.

- **Softmax** → Converts outputs into probabilities that sum to 1. Used in the output layer for multi-class classification problems like digit recognition.

- **Tanh** → Outputs values between -1 and 1. Similar to sigmoid but centered at zero, making it better for hidden layers in some cases.

Without activation functions, no matter how many layers a network has, it would behave like a simple linear model and fail to learn complex patterns.
""")

st.header("5. CNN - Convolutional Neural Networks")
st.markdown("""
CNNs are a specialized type of neural network designed specifically for processing **grid-like data such as images and videos**.

- **Convolutional Layer** → Applies filters to the input image to detect features like edges, textures, and patterns. Each filter slides across the image and produces a feature map.
- **Pooling Layer** → Reduces the size of feature maps by taking the maximum or average value in a region. This makes the network faster and less sensitive to small shifts in the image.
- **Fully Connected Layer** → At the end of the network, flattens the feature maps and makes the final classification decision.

CNNs power some of the most impressive AI applications today — from medical image diagnosis and self-driving car vision systems to facial recognition and photo filters on Instagram.
""")

st.header("6. RNN - Recurrent Neural Networks")
st.markdown("""
RNNs are designed to work with **sequential data** — data where order matters, like text, speech, and time series.

Unlike regular neural networks, RNNs have a **memory** — they pass information from one step to the next, allowing them to understand context across a sequence.

- **Text Generation** → RNNs can generate the next word in a sentence based on previous words.
- **Speech Recognition** → They process audio frames sequentially to transcribe speech to text.
- **Time Series Prediction** → Used to forecast stock prices, weather, and sensor readings.

A key variant called **LSTM (Long Short-Term Memory)** solves the problem of RNNs forgetting long-term context, making them much more powerful for complex sequences.
""")

st.header("7. How Models Learn - Backpropagation")
st.markdown("""
Backpropagation is the algorithm that **trains neural networks** by adjusting weights to minimize prediction errors.

The process works in phases:
1. **Forward Pass** → Input data flows through the network layer by layer and produces a prediction.
2. **Loss Calculation** → The error between the predicted output and the actual correct output is calculated using a loss function.
3. **Backward Pass** → The error is propagated back through the network and each weight is adjusted proportionally to its contribution to the error.
4. **Gradient Descent** → The optimization algorithm that updates weights in the direction that reduces the loss. The learning rate controls how big each update step is.

This cycle repeats thousands or millions of times until the model's predictions become accurate enough.
""")

st.header("8. GANs - Generative Adversarial Networks")
st.markdown("""
GANs are one of the most fascinating deep learning architectures — they consist of **two neural networks competing against each other**:

- **Generator** → Creates fake data (images, text, audio) that looks as realistic as possible. It starts with random noise and learns to produce convincing outputs.
- **Discriminator** → Tries to distinguish between real data and the fake data produced by the Generator.

These two networks train together — the Generator keeps improving to fool the Discriminator, and the Discriminator keeps improving to detect fakes. Over time, the Generator becomes so good that its outputs are indistinguishable from real data.

GANs are behind many impressive AI capabilities — AI-generated faces, deepfake videos, AI art generation tools like DALL·E and Midjourney, and even drug discovery in medicine.
""")

st.header("9. Transfer Learning")
st.markdown("""
Transfer Learning is a technique where a model **trained on one large task is reused as the starting point** for a different but related task.

Instead of training a model from scratch (which requires massive data and computing power), you take a pre-trained model and fine-tune it on your specific smaller dataset.

- **Example:** A model pre-trained on millions of general images can be fine-tuned to detect specific diseases in medical X-rays with just a few thousand medical images.
- **Why it works:** The pre-trained model has already learned general features like edges, shapes, and textures. You only need to teach it the task-specific patterns.

Transfer Learning has made deep learning accessible to smaller teams and organizations that do not have the resources to train massive models from scratch.
""")

st.header("10. Real Deep Learning Project Example")
st.markdown("""
**Project: Image Classification using a Neural Network**

Here is how a real DL project works step by step:

1. **Collect Data** → Gather thousands of labeled images. Example: 10,000 photos of cats and dogs.
2. **Preprocess Data** → Resize all images to the same size, normalize pixel values, and split into train/test sets.
3. **Build the Model** → Design a CNN architecture with convolutional, pooling, and fully connected layers.
4. **Train the Model** → Feed training images through the network, calculate loss, and use backpropagation to update weights. Repeat for many epochs.
5. **Evaluate the Model** → Test on unseen images and measure accuracy, precision, and recall.
6. **Deploy the Model** → Integrate the trained model into an app or API so users can upload images and get predictions.

This exact workflow is used in real-world applications like Google Photos identifying people, doctors detecting tumors in scans, and apps translating text from photos.
""")

st.success("You have completed the Deep Learning section! Head to Real World Applications to see AI/ML/DL in action.")


st.markdown("---")
st.markdown("""
<div style='text-align:center; padding: 20px 0;'>
    <p style='color:#4b5563;font-family:Rajdhani,sans-serif;font-size:0.85rem;letter-spacing:2px;'>
        BUILT WITH PYTHON & STREAMLIT &nbsp;|&nbsp; AI/ML/DL LEARNING MODULE &nbsp;|&nbsp; 2026
    </p>
</div>
""", unsafe_allow_html=True)