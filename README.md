# 📩 SMS & Email Spam Classifier

A machine learning web application that predicts whether an incoming message is **Spam** or **Legit (Ham)** in real time. 

Built with **Python**, **Scikit-Learn**, and **Streamlit**, and deployed on **Streamlit Cloud**.

---

## 🚀 Live Demo

👉 **[Try the Live Web App Here](https://spam-classifier123.streamlit.app/)**

---

## 📸 Overview & Features

- **Real-Time Classification:** Input any message or email text to instantly check for spam indicators.
- **Natural Language Processing (NLP):** Uses `CountVectorizer` for text tokenization and stop-word filtering.
- **Machine Learning Model:** Powered by a `MultinomialNB` (Naive Bayes) classifier tuned for text categorization.
- **Cached In-Memory Model:** Uses Streamlit's `@st.cache_resource` for fast performance without reloading data on every user interaction.

---

## 🛠️ Tech Stack

- **Language:** Python 3.11
- **Machine Learning & NLP:** Scikit-Learn, Pandas
- **Web Framework:** Streamlit
- **Deployment:** Streamlit Community Cloud
- **Version Control:** Git & GitHub

---

## 💻 Local Setup & Installation

To run this project locally on your machine:

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/YOUR_GITHUB_USERNAME/spam-classifier.git](https://github.com/ramankumarsehrawat26z/spam-classifier.git)
   cd spam-classifier