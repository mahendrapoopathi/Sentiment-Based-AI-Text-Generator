# Sentiment-Based AI Text Generator

## Project Description
This project is a **Sentiment-Based AI Text Generator** that classifies user-input text into sentiments (POSITIVE or NEGATIVE) and generates a coherent paragraph matching the detected sentiment. It uses **pre-trained Hugging Face models** and provides an interactive frontend using **Streamlit**.

## Features
- Automatic sentiment detection (POSITIVE or NEGATIVE)
- Optional manual sentiment override
- Adjustable word length for generated text
- Interactive web interface using Streamlit
- Ready for deployment or local use

---

## Installation & Setup

1. **Clone or download the repository**
```bash
git clone <your-github-repo-link>
cd sentiment_text_gen



Technical Approach

Sentiment Analysis

Uses pipeline("sentiment-analysis") with distilbert-base-uncased-finetuned-sst-2-english.

Detects whether input text is POSITIVE or NEGATIVE.

Text Generation

Uses pipeline("text-generation") with GPT-2.

Generates a paragraph matching the sentiment with prompts like:

"Write a happy paragraph:"

"Write a sad paragraph:"

Frontend

Built with Streamlit.

Users can input text, override sentiment manually, and set word length.


Deployment

Can be deployed on Streamlit Cloud for online access.

GitHub repository link for project source code: <your-github-repo-link>



Author Information

Name: MAHENDRA POOPATHI S
Email: mahendrapoopathi.s.2023.csbs@ritchennai.edu.in

Joining Availability: Immediate