# AI Portfolio Chatbot — Backend

A streaming AI-powered portfolio chatbot built with **FastAPI** and **Groq LLM API**. It allows visitors to interact with an AI assistant representing me and learn about my education, technical skills, projects, experience, and achievements.

The backend processes conversation history, generates contextual responses using an LLM, and streams responses to the frontend in real time.

## Features

- **LLM-Powered Responses:** Generates contextual answers using Groq.
- **Real-Time Streaming:** Streams responses incrementally instead of waiting for the complete response.
- **Conversation Context:** Maintains conversation history through session-based requests.
- **Portfolio-Aware Assistant:** Uses portfolio information as its primary knowledge source.
- **REST API:** Exposes endpoints through FastAPI.
- **CORS Support:** Allows integration with the portfolio frontend.

## Tech Stack

- Python
- FastAPI
- Uvicorn
- Groq API
- Pydantic
- uv (Python package and environment manager)

## Architecture

```text
Frontend (React)
       |
       | POST /chat
       v
FastAPI Backend
       |
       v
Conversation Handler
       |
       v
Groq LLM API
       |
       v
Streaming Response
       |
       v
Frontend Chat Interface
```

## Project Structure

```text
backend/
│
├── app.py              # FastAPI application and API endpoints
├── main.py             # Chat logic and LLM integration
├── models.py           # Pydantic request models
├── info.py             # Portfolio information
│
├── pyproject.toml      # Project dependencies and configuration
├── uv.lock             # Locked dependency versions
├── .env                # Environment variables
└── .gitignore
```

*Adjust the structure above if your actual project uses different filenames.*

## Getting Started

### 1. Clone the repository

```bash
git clone <YOUR_REPOSITORY_URL>
cd <YOUR_REPOSITORY_NAME>
```

### 2. Install uv

If uv is not installed:

```bash
pip install uv
```

### 3. Install dependencies

```bash
uv sync
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Never commit your `.env` file or expose API keys publicly.

### 5. Run the development server

```bash
uv run uvicorn app:app --reload
```

The backend will be available at:

```text
http://localhost:8000
```

## API Documentation

FastAPI provides interactive API documentation.

| Endpoint | Method | Description |
|---|---|---|
| `/` | GET | Backend welcome message |
| `/health` | GET | Health check |
| `/chat` | POST | Generate streaming AI responses |

### Chat API

**Endpoint:** `POST /chat`

**Request Body:**

```json
{
  "messages": [
    {
      "role": "user",
      "content": "Tell me about your projects"
    }
  ],
  "session_id": "unique-session-id"
}
```

**Response:**

The API returns a `text/plain` streaming response containing the generated AI response incrementally.

### Example using JavaScript

```javascript
const response = await fetch("http://localhost:8000/chat", {
  method: "POST",
  headers: {
    "Content-Type": "application/json"
  },
  body: JSON.stringify({
    messages: [
      {
        role: "user",
        content: "Tell me about your projects"
      }
    ],
    session_id: "session-123"
  })
});

const reader = response.body.getReader();
const decoder = new TextDecoder();

while (true) {
  const { value, done } = await reader.read();

  if (done) break;

  const chunk = decoder.decode(value, { stream: true });
  console.log(chunk);
}
```

## Deployment

The FastAPI backend can be deployed independently using platforms such as Render or Railway.

### Production server command

```bash
uv run uvicorn app:app --host 0.0.0.0 --port $PORT
```

Configure the following environment variable in your hosting platform:

```env
GROQ_API_KEY=your_groq_api_key
```

Update CORS settings to allow requests from your deployed portfolio domain.

## Future Improvements

- Persistent conversation storage.
- Improved session management.
- Rate limiting and request validation.
- Better error handling and monitoring.

---

**Built by Anuj Patel**

