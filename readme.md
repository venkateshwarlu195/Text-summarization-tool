# 📄 Text Summarization Tool

## Overview

The **Text Summarization Tool** is a Python-based application that automatically generates a concise summary from a long piece of text. It uses **Natural Language Processing (NLP)** techniques to analyze the importance of words and sentences in the input text and produce a shorter version while retaining the main ideas.

This project demonstrates how NLP can be used to process large articles and extract meaningful summaries efficiently.

---

## Features

* Accepts long text or article as input
* Processes text using NLP techniques
* Removes stopwords and unnecessary words
* Scores sentences based on word frequency
* Generates a concise summary of the most important sentences

---

## Technologies Used

* Python
* Natural Language Processing (NLP)
* NLTK (Natural Language Toolkit)
* NumPy

---

## Project Structure

```bash
text-summarization-tool
│
├── summarizer.py
├── sample_article.txt
├── requirements.txt
└── README.md
```

### File Description

**summarizer.py**
Main Python script that processes the text and generates the summary.

**sample_article.txt**
Example input text file containing the article to be summarized.

**requirements.txt**
Contains all required Python libraries for running the project.

**README.md**
Project documentation.

---

## Installation

Clone the repository:

```bash
git clone https://github.com/venkateshwarlu195/text-summarization-tool.git
```

Navigate to the project directory:

```bash
cd text-summarization-tool
```

Install required dependencies:

```bash
pip install -r requirements.txt
```

Download required NLP datasets:

```bash
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords')"
```

---

## Running the Project

Run the summarization script:

```bash
python summarizer.py
```

The program will read the article text and generate a summarized version.

---

## Example

### Input Text

```
Artificial Intelligence is rapidly transforming industries across the world.
It helps machines learn from data and perform tasks that usually require
human intelligence. AI applications include healthcare, finance,
transportation, and education.
```

### Output Summary

```
Artificial Intelligence is transforming industries by enabling machines
to learn from data and perform intelligent tasks.
```

---

## How It Works

1. Load the input article.
2. Tokenize the text into sentences and words.
3. Remove stopwords and unnecessary words.
4. Calculate word frequency scores.
5. Rank sentences based on their importance.
6. Select top-ranked sentences as the summary.

---

## Future Improvements

* Add support for summarizing multiple documents
* Build a web interface using Streamlit
* Add PDF and web article summarization
* Implement advanced transformer-based summarization models

---

## Author

Developed as part of a **Natural Language Processing (NLP) project** to demonstrate automatic text summarization using Python.
