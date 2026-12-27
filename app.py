import streamlit as st
import pickle
import string
from nltk.corpus import stopwords
import nltk
from nltk.stem import PorterStemmer


nltk.download('punkt_tab')
ps=PorterStemmer()
import os

nltk.data.path.insert(
    0,
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "nltk_data")
)

def transform_text(text):
    text=text.lower()
    text=nltk.word_tokenize(text)

    y=[]
    for i in text:
        if i.isalnum():   # alnum= alphanumeric
            y.append(i)

    text = y[:]
    y.clear()
    for i in text:
        if i not in stopwords.words("english") and i not in string.punctuation:
            y.append(i)

    text = y[:]
    y.clear()
    for i in text:
        y.append(ps.stem(i))
    return " ".join(y)

with open("vectorizer.pkl", "rb") as file:
    tfidf = pickle.load(file)

with open("model.pkl", "rb") as file:
    model = pickle.load(file)
st.title("Email/Sms Spam Classifier")

input_sms=st.text_input("Enter the message")

if st.button("Predict"):

    # 1.Preprocess
    transform_sms=transform_text(input_sms)
    # 2.Vectorizer
    vector_input=tfidf.transform([transform_sms])
    # 3.Predict
    result=model.predict(vector_input)
    # 4.Display
    if result==1:
        st.header("Spam")
    else:
        st.header("Not Spam")