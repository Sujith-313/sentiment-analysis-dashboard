import streamlit as st
import pandas as pd
from textblob import TextBlob
from wordcloud import WordCloud

st.title("📊 Sentiment Analysis Dashboard")

uploaded_file = st.file_uploader("Upload CSV File", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.subheader("Dataset Preview")
    st.write(df.head())

    column = st.selectbox("Select review column", df.columns)

    def get_sentiment(text):
        score = TextBlob(str(text)).sentiment.polarity
        if score > 0:
            return "Positive"
        elif score < 0:
            return "Negative"
        else:
            return "Neutral"

    df['sentiment'] = df[column].apply(get_sentiment)

    st.subheader("Sentiment Distribution")
    st.bar_chart(df['sentiment'].value_counts())

    text = " ".join(df[column].astype(str))
    wc = WordCloud(width=800, height=400).generate(text)
    st.image(wc.to_array())