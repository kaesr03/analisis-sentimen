import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from textblob import TextBlob
from googletrans import Translator
import streamlit as st

# Judul App
st.title("Analisis Sentimen Netizen Twitter terhadap Pemecatan Shin Tae-Yong")

# Upload file
uploaded_file = st.file_uploader("Upload CSV file anda", type=["csv"])
if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    # Menampilkan dataset info
    st.subheader("Informasi Dataset")
    st.write(df.info())
    st.write("5 Row pertama dari dataset")
    st.write(df.head())

    # Basic statistics
    st.subheader("Statistik Dasar")
    st.write(df.describe(include='all'))

    # Translate tweet ke English
    translator = Translator()
    def translate_text(text):
        try:
            return translator.translate(text).text
        except Exception as e:
            return text  # kemblai ke original teks jika gagal

    st.text("Translating tweets to English...")
    df['translated_text'] = df['full_text'].apply(translate_text)

    # Menganalisis Sentimen dengan ambang batas yang disesuaikan pada teks terjemahan.
    def analyze_sentiment(text):
        analysis = TextBlob(text)
        polarity = analysis.sentiment.polarity
        if polarity > 0.1:  # Ambang batas yang disesuaikan untuk Positif.
            return 'Positive'
        elif polarity < -0.1:  # Ambang batas yang disesuaikan untuk negatif.
            return 'Negative'
        else:  # Antara -0.1 and 0.1 adalah Netral
            return 'Neutral'

    df['sentiment'] = df['translated_text'].apply(analyze_sentiment)

    # Distribusi sentimen
    st.subheader("Distribusi sentimen")
    sentiment_counts = df['sentiment'].value_counts()
    st.bar_chart(sentiment_counts)

    # Distribusi sentimen dalam Pie Chart
    st.subheader("Distribusi sentimen (Pie Chart)")
    fig1, ax1 = plt.subplots()
    sentiment_counts.plot(
        kind='pie', 
        autopct='%1.1f%%', 
        colors=['#66b3ff', '#99ff99', '#ff9999'], 
        labels=sentiment_counts.index, 
        startangle=140,
        ax=ax1
    )
    ax1.set_ylabel('')
    st.pyplot(fig1)

    # Memfilter tweet dengan jumlah retweet yang tinggi.
    st.subheader("Tweet dengan jumlah retweet yang tinggi (> 10)")
    high_retweet_tweets = df[df['retweet_count'] >= 10]
    st.write(high_retweet_tweets[['username', 'full_text', 'retweet_count']])

    # Scatter plot: favorite count vs retweet count
    st.subheader("Favorite Count vs Retweet Count by Sentiment")
    fig2, ax2 = plt.subplots(figsize=(8, 6))
    sns.scatterplot(
        data=df, 
        x='favorite_count', 
        y='retweet_count', 
        hue='sentiment', 
        palette="tab10", 
        ax=ax2
    )
    ax2.set_title('Favorite Count vs Retweet Count by Sentiment')
    ax2.set_xlabel('Favorite Count')
    ax2.set_ylabel('Retweet Count')
    st.pyplot(fig2)

else:
    st.warning("Please upload a CSV file to proceed.")
