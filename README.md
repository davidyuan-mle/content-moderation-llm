# Content Moderation LLM

A production-style content moderation service using OpenAI GPT-4o.

## Features

- LLM-based text moderation
- FastAPI service
- Structured JSON output
- Evaluation framework
- Dockerized deployment

## Run Locally

uvicorn app.main:app --reload

## API

POST /moderate
{
  "text": "some user content"
}

## Evaluation

python scripts/evaluate.py
