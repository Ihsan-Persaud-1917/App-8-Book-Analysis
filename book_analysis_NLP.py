import re
import nltk
from nltk.corpus import stopwords
from nltk.sentiment import SentimentIntensityAnalyzer

with open('miracle-in-the-andes.txt', encoding='utf-8') as file:
    book = file.read()
    
# The most used words (non-articles)
pattern = re.compile('[a-zA-Z]+')
findings = re.findall(pattern, book.lower())

d = {}
for word in findings:
    if word in d.keys():
        d[word] = d[word] + 1
    else:
        d[word] = 1
        
d_list = []
for (key, value) in d.items():
    d_list.append((value, key))

d_list = sorted(d_list, reverse=True)
print(d_list[0:5])

english_stopwords = stopwords.words('english')
print(english_stopwords[0:5])

filtered_words = []
for count, word in d_list:
    if word not in english_stopwords:
        filtered_words.append((word, count))
        
print(filtered_words[0:5])

# Sentiment Analysis: What is the most postive and the most negative chapter?

# An example
analyzer = SentimentIntensityAnalyzer()
print(analyzer)
scores = analyzer.polarity_scores('Hey, look how beautiful the trees are. I love them. I really love them.')
print(scores)
scores_2 = analyzer.polarity_scores('Hey, look how bad the trees are. I hate them. I really hate them.')
print(scores)
def rate(scores):
    if scores['pos'] > scores['neg']:
        print('It is positive text')
    else:
        print('It is negative text')

scores_book = analyzer.polarity_scores(book)
print(scores_book)

print('')

# Chapter sentiment analysis
pattern =  re.compile('Chapter [0-9]+')
chapters = re.split(pattern, book)
chapters = chapters[1:] # removes a weird empty entry that exists on the 0th index

for nr, chapter in enumerate(chapters):
    scores = analyzer.polarity_scores(chapter)
    print(f"Chapter {nr + 1}: {scores}")
    rate(scores)
    print('')