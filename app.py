
import json
from pathlib import Path

import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

st.set_page_config(
    page_title="CodeAlpha FAQ Assistant",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 CodeAlpha FAQ Assistant")
st.caption("AI-powered FAQ chatbot using Natural Language Processing")

# Load FAQ dataset
faq_path = Path(__file__).with_name("faqs.json")

with faq_path.open(encoding="utf-8") as file:
    faqs = json.load(file)

questions = [faq["question"] for faq in faqs]

# NLP preprocessing and vectorization
vectorizer = TfidfVectorizer(
    lowercase=True,
    stop_words="english",
    ngram_range=(1, 2)
)

faq_matrix = vectorizer.fit_transform(questions)

# Initialize chat history
if "chat" not in st.session_state:
    st.session_state.chat = []

# Sidebar
with st.sidebar:
    st.header("About")
    st.write(
        "This chatbot uses TF-IDF vectorization "
        "and cosine similarity to identify the "
        "most relevant FAQ."
    )

    st.subheader("Example Questions")
    for question in questions:
        st.write("•", question)

    if st.button("Clear Conversation"):
        st.session_state.chat = []
        st.rerun()

# Display previous messages
for message in st.session_state.chat:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
user_question = st.chat_input("Ask me anything...")

if user_question:

    st.session_state.chat.append({
        "role": "user",
        "content": user_question
    })

    # Convert user question into TF-IDF vector
    query_vector = vectorizer.transform([user_question])

    # Calculate cosine similarity
    scores = cosine_similarity(
        query_vector, faq_matrix
    ).flatten()

    best_index = int(scores.argmax())
    best_score = float(scores[best_index])

    # Generate response
    if best_score < 0.12:
        answer = (
            "I couldn't find a relevant answer. "
            "Please try rephrasing your question."
        )
    else:
        matched_question = questions[best_index]
        answer = (
            faqs[best_index]["answer"]
            + f"\n\n**Matched FAQ:** {matched_question}"
            + f"\n\n**Similarity score:** {best_score:.2%}"
        )

    st.session_state.chat.append({
        "role": "assistant",
        "content": answer
    })

    st.rerun()
