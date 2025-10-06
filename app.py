import streamlit as st
from transformers import pipeline

# -----------------------------
# Initialize models
# -----------------------------
@st.cache(allow_output_mutation=True)
def load_models():
    sentiment_model = pipeline("sentiment-analysis")
    text_generator = pipeline("text-generation", model="gpt2")
    return sentiment_model, text_generator

sentiment_analyzer, generator = load_models()

# -----------------------------
# Streamlit UI
# -----------------------------
st.title("Sentiment-Based Text Generator")
st.write("Enter text to analyze sentiment and generate matching text.")

user_input = st.text_area("Enter your text here:")

manual_sentiment = st.selectbox(
    "Manual sentiment (optional, select 'Auto' for automatic detection):",
    ["Auto", "POSITIVE", "NEGATIVE"]
)

word_length = st.slider("Select generated text length:", 20, 200, 50)

if st.button("Generate"):
    if user_input.strip() == "":
        st.warning("Please enter some text!")
    else:
        # Step 1: Detect sentiment if Auto
        if manual_sentiment == "Auto":
            result = sentiment_analyzer(user_input)[0]
            detected_sentiment = result['label']
        else:
            detected_sentiment = manual_sentiment

        st.write("Detected Sentiment:", detected_sentiment)

        # Step 2: Prepare prompt based on sentiment
        if detected_sentiment == "POSITIVE":
            prompt = "Write a happy and positive paragraph: " + user_input
        elif detected_sentiment == "NEGATIVE":
            prompt = "Write a sad or negative paragraph: " + user_input
        else:
            prompt = user_input

        # Step 3: Generate text
        generated_text = generator(prompt, max_length=word_length, num_return_sequences=1)[0]['generated_text']

        st.write("Generated Text:")
        st.success(generated_text)
