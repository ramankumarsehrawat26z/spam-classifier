import pandas as pd
import streamlit as st
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# Page layout setup
st.set_page_config(page_title="SMS Spam Classifier", page_icon="📩", layout="centered")

st.title("📩 SMS Spam Classifier")
st.write("Enter an SMS or email message below to check whether it's **Spam** or **Legit (Ham)**.")

# Load dataset directly from public GitHub URL to prevent file missing errors
@st.cache_resource
def load_and_train():
    url = "https://raw.githubusercontent.com/justmarkham/DAT8/master/data/sms.tsv"
    df = pd.read_csv(url, sep='\t', header=None, names=['label', 'message'])
    df['label_num'] = df['label'].map({'ham': 0, 'spam': 1})
    
    vectorizer = CountVectorizer(stop_words='english')
    X = vectorizer.fit_transform(df['message'])
    y = df['label_num']
    
    model = MultinomialNB()
    model.fit(X, y)
    
    return vectorizer, model

# Train model (runs once and caches)
with st.spinner("Loading dataset and training model..."):
    vectorizer, model = load_and_train()

# User interface
user_message = st.text_area("Message content:", height=150, placeholder="e.g. CONGRATS! You won a $1000 cash prize! Call now to claim.")

if st.button("Analyze Message", type="primary"):
    if user_message.strip() != "":
        vec_input = vectorizer.transform([user_message])
        prediction = model.predict(vec_input)[0]
        
        if prediction == 1:
            st.error("🚨 **Result:** This message is predicted as **SPAM**!")
        else:
            st.success("✅ **Result:** This message looks **LEGIT (Ham)**!")
    else:
        st.warning("Please type or paste a message first.")