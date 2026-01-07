import streamlit as st
import pickle

# Page config
st.set_page_config(
    page_title="AI-Based Legal Section Classification",
    page_icon="⚖️",
    layout="centered"
)

# Load model (cached for performance)
@st.cache_resource
def load_model():
    with open("ipc_section_model.pkl", "rb") as f:
        return pickle.load(f)

model = load_model()

# App UI
st.title("⚖️ AI-Based Legal Section Classification")
st.write(
    "This application predicts the applicable **IPC section** "
    "based on a given legal case description using NLP and Machine Learning."
)

st.markdown("---")

# Input
case_text = st.text_area(
    "Enter the legal case description:",
    height=200,
    placeholder="Example: A person intentionally caused the death of another using a weapon..."
)

# Predict
if st.button("Predict IPC Section"):
    if len(case_text.strip()) < 30:
        st.warning("Please enter a more detailed case description (at least 30 characters).")
    else:
        prediction = model.predict([case_text])[0]
        st.success(f"Predicted IPC Section: **{prediction}**")

st.markdown("---")


