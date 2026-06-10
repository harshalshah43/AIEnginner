# this file needs to be called index.py

from fastapi import FastAPI  # type: ignore
# from fastapi.responses import PlainTextResponse  # type: ignore
from openai import OpenAI  # type: ignore
import random

app = FastAPI()

@app.get("/api")
def idea():
    topic = random.choice(['Potatoes','Life','Philosophy','Wisdom','Daily Chores'])
    client = OpenAI()
    message = f"""
    Generate a Poem on {topic}
    """
    messages = [{"role": "user", "content": message}]
    response = client.chat.completions.create(model="gpt-5-nano", messages=messages)
    reply = response.choices[0].message.content

    return {
        'reply':reply,
        'topic':topic
    }