import nltk
from nltk.corpus import stopwords
from nltk.tokenize import sent_tokenize, word_tokenize
import heapq

nltk.download('punkt')
nltk.download('stopwords')

# Read input text
with open("sample_article.txt", "r") as file:
    text = file.read()

# Tokenize sentences
sentences = sent_tokenize(text)

# Remove stopwords
stop_words = set(stopwords.words("english"))

# Word frequency dictionary
word_frequencies = {}

for word in word_tokenize(text.lower()):
    if word not in stop_words and word.isalpha():
        word_frequencies[word] = word_frequencies.get(word, 0) + 1

# Normalize frequencies
max_freq = max(word_frequencies.values())

for word in word_frequencies:
    word_frequencies[word] = word_frequencies[word] / max_freq

# Score sentences
sentence_scores = {}

for sent in sentences:
    for word in word_tokenize(sent.lower()):
        if word in word_frequencies:
            if sent not in sentence_scores:
                sentence_scores[sent] = word_frequencies[word]
            else:
                sentence_scores[sent] += word_frequencies[word]

# Select top sentences
summary_sentences = heapq.nlargest(2, sentence_scores, key=sentence_scores.get)

summary = " ".join(summary_sentences)

print("\nOriginal Text:\n")
print(text)

print("\nSummary:\n")
print(summary)