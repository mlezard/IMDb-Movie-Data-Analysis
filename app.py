from openai import OpenAI

client = OpenAI()
response = client.responses.create(
    model='gpt-4.1-mini',
    input='Write a one-sentence bedtime story about a unicorn'
)

print(response.output_text)

import numpy as np
import streamlit as st
from sentence_transformers import SentenceTransformer

import pandas as pd
df = pd.read_csv('/workspaces/codespaces-blank/cleaned_imdb_data.csv')

dataset_text = df.to_csv(index=False)

prompt = f'''
You are a data analyst.

Summarise the dataset below and return three insights as bullet points.

Dataset:
{dataset_text}
'''

response = client.responses.create(
    model='gpt-4.1-mini',
    input=prompt
)

print(response.output_text)

documents = [
    "The dataset contains 5,283 titles including movies and TV shows.",

    "TV shows have a higher average IMDb score than movies.",

    "The average IMDb score across the dataset is 6.53.",

    "The dataset contains titles released between the 1950s and 2022.",

    "Movies are more common in the dataset than TV shows.",

    "The most common movie age certifications are PG, PG-13 and R.",

    "Most IMDb scores fall between 6 and 8, with relatively few titles receiving extremely low or extremely high ratings.",

    "Longer movies tend to receive slightly higher IMDb scores than shorter movies.",

    "Titles with more IMDb votes generally receive higher IMDb scores.",

    "Recent releases tend to have slightly lower IMDb scores than older titles."
]


model = SentenceTransformer('all-MiniLM-L6-v2')

doc_embeddings = model.encode(documents)

def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

st.title('IMDb Ratings chatbot')
user_question = st.text_input('Ask a question')

if user_question:
    question_embedding = model.encode([user_question])[0]

    scores = [
        cosine_similarity(question_embedding, doc_embedding)
        for doc_embedding in doc_embeddings
    ]

    best_index = np.argmax(scores)
    retrieved_document = documents[best_index]

    prompt = f'''
Use the following context to answer the question.

Context:
{retrieved_document}

Question:
{user_question}
'''

    response = client.chat.completions.create(
        model='gpt-4.1-mini',
        messages=[{'role': 'user', 'content': prompt}]
    )

    answer = response.choices[0].message.content

    st.markdown(f'**Question:** {user_question}')
    st.markdown(f'**Answer:** {answer}')