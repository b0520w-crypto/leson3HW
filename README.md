# AI Chat – Python & FastAPI

## Project Description

A simple AI chat application using FastAPI and the OpenAI API.
Each chat request is independent, without conversation history.

## Technologies

- Python 3.13
- UV
- FastAPI
- Uvicorn
- Pydantic
- OpenAI API
- HTML, CSS and JavaScript
- Python-dotenv
- Truststore

## Installation

Install the project dependencies:

```bash
uv sync
```

## Environment Variables

Create a `.env` file based on `.env.example` and add your OpenAI API key:

```env
OPENAI_API_KEY=your_api_key_here
```

## Running the Server

```bash
uv run uvicorn main:app --reload --port 8080
```

## API Endpoints

### GET /models

Returns the available models:

- gpt-5.4
- gpt-5.4-mini

### POST /chat

Receives a model name and a message and returns the AI response.

Example request:

```json
{
    "model": "gpt-5.4-mini",
    "message": "What is Python?"
}
```

Each request is processed without previous conversation history.

## Application URLs

- Chat interface: http://127.0.0.1:8080/
- Swagger documentation: http://127.0.0.1:8080/docs

## Security

The API key is stored in a local `.env` file and is excluded from Git.