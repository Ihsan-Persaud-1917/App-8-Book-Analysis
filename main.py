import glob
import streamlit as st
from pathlib import Path
from datetime import datetime as dt
import plotly.express as px
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer

nltk.data.path.append(str(Path(__file__).parent / 'nltk_data'))
Diary = sorted(glob.glob('diary/*.txt'))

analyzer = SentimentIntensityAnalyzer()

x_data = []
y_pos_data = []
y_neg_data = []

for filepath in Diary:
    with open(filepath, encoding='utf8') as file:
        diary_entry = file.read()
        
        score = analyzer.polarity_scores(diary_entry)
        
        name = Path(filepath).stem
        date = dt.strptime(name, '%Y-%m-%d')

        x_data.append(date)
        y_pos_data.append(score['pos'])
        y_neg_data.append(score['neg'])   

st.header('Positive Diary Entry Ratings')
pos_figure = px.line(x=x_data,
                     y=y_pos_data,
                     labels={
                         'x': 'Entries',
                         'y': 'Positivity Score'
                     })
st.plotly_chart(pos_figure)


st.header('Negative Diary Entry Ratings')
neg_figure = px.line(x=x_data,
                     y=y_neg_data,
                     labels={
                         'x': 'Entries',
                         'y': 'Negativity Score'
                     })
st.plotly_chart(neg_figure)
