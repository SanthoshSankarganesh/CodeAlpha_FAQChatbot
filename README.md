# 🤖 FAQ Chatbot Using NLP

An intelligent FAQ Chatbot developed as part of the **CodeAlpha Artificial Intelligence Internship**.

The chatbot uses Natural Language Processing (NLP) techniques to understand user questions and identify the most relevant answers from a predefined FAQ dataset.

It uses TF-IDF vectorization and cosine similarity to match user queries with stored questions and provides responses through an interactive Streamlit interface.

## 📌 Project Overview

The FAQ Chatbot is designed to automate responses to frequently asked questions.

Instead of requiring users to search through a list of questions manually, they can interact with the chatbot using natural language.

The system compares the user's input against a predefined FAQ dataset and returns the answer associated with the most similar question.

## ✨ Features

- Interactive chatbot interface.
- Natural Language Processing-based question matching.
- Text preprocessing through TF-IDF vectorization.
- Cosine similarity-based FAQ matching.
- Automatic selection of the closest matching question.
- Similarity score display.
- Predefined FAQ dataset stored in JSON format.
- Chat history maintained during the session.
- Unknown-question handling.
- Clear conversation functionality.
- Example questions displayed in the sidebar.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive chatbot interface |
| Scikit-learn | NLP and similarity calculations |
| TF-IDF | Text vectorization |
| Cosine Similarity | Question matching |
| JSON | FAQ dataset storage |

## 🧠 NLP Techniques Used

### 1. Text Preprocessing

The chatbot uses the following text-processing settings:

- Converts text to lowercase.
- Removes common English stop words.
- Generates unigram and bigram features.

### 2. TF-IDF Vectorization

TF-IDF stands for Term Frequency-Inverse Document Frequency.

It converts text questions into numerical vectors based on the importance of words within the FAQ dataset.

The application uses Scikit-learn's `TfidfVectorizer`.

### 3. Cosine Similarity

Cosine similarity measures the similarity between two text vectors.

The system compares the user's question vector with the stored FAQ question vectors.

The question with the highest similarity score is selected as the best match.

### 4. Response Generation

- If the highest similarity score meets the configured threshold, the corresponding FAQ answer is displayed.
- If the score is below the threshold, the chatbot returns a fallback message asking the user to rephrase the question.

## ⚙️ Working Principle

1. Load predefined questions and answers from `faqs.json`.
2. Extract all FAQ questions.
3. Apply TF-IDF vectorization to the questions.
4. Receive a question from the user.
5. Convert the user question into a TF-IDF vector.
6. Calculate cosine similarity against all FAQ vectors.
7. Identify the question with the highest similarity.
8. Check the similarity threshold.
9. Display the corresponding answer or a fallback response.

## 📂 Project Structure

```text
CodeAlpha_FAQChatbot/
│
├── app.py
├── faqs.json
├── requirements.txt
├── README.md
├── .gitignore
│
└── screenshots/
    ├── chatbot_interface.png
    └── chatbot_response.png
```

## 🚀 Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/CodeAlpha_FAQChatbot.git
```

### 2. Navigate to the project

```bash
cd CodeAlpha_FAQChatbot
```

### 3. Create a virtual environment

```bash
python3 -m venv .venv
```

### 4. Activate the environment

macOS / Linux:

```bash
source .venv/bin/activate
```

Windows:

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

The chatbot will open in your default browser.

## 🧪 Testing

The chatbot can be tested using questions such as:

| User Input | Expected Result |
|---|---|
| What is CodeAlpha? | Company information |
| How many tasks must I complete? | Internship task requirements |
| Where do I upload my code? | GitHub upload instructions |
| How do I submit my task? | Submission instructions |
| Will I receive a certificate? | Certificate information |
| What is the capital of France? | Fallback response |

## 📊 Limitations

- The chatbot uses a predefined FAQ dataset.
- It cannot generate completely new answers.
- Matching quality depends on the available questions and vocabulary.
- TF-IDF does not understand semantic meaning in the same way as modern language models.
- The chatbot currently supports English-language question matching.

## 🔮 Future Improvements

- Expand the FAQ dataset.
- Add multilingual question support.
- Integrate sentence embeddings for semantic search.
- Add a database for storing FAQs.
- Introduce administrator controls to update questions and answers.
- Integrate a large language model for more flexible responses.

## 👨‍💻 Internship Information

**Organization:** CodeAlpha  
**Domain:** Artificial Intelligence  
**Project:** FAQ Chatbot

Developed as part of the CodeAlpha Artificial Intelligence Internship Program.

## 📄 License

This project is developed for educational and internship purposes.
