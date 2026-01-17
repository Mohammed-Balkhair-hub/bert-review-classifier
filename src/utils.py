import json
import re
import nltk
import pandas as pd
from nltk.corpus import stopwords

try:
    stopwords.words('english')
except LookupError:
    nltk.download('stopwords', quiet=True)



def preprocess_text(text, remove_stopwords=True):
    text = text.lower()
    text = re.sub(r'[^\w\s]', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    
    if remove_stopwords:
        stop_words = set(stopwords.words('english'))
        words = text.split()
        text = ' '.join([word for word in words if word not in stop_words])
    
    return text


def preprocess_dataframe(df, text_column='review_text'):
    df = df.copy()
    df['preprocessed_text'] = df[text_column].apply(preprocess_text)
    return df
