# Auto-Evaluation Generator

Generate domain-specific behavioral evaluation rubrics for voice AI agents.

## Project Overview

This project generates evaluation rubrics for voice AI agents by analyzing:
- **System Prompt** - What the agent is supposed to do
- **Tool Definitions** - What actions the agent can take
- **Conversation Transcripts** - What actually happened in conversations

The generator outputs 5 domain-specific, behavioral rubrics with examples of success and failure.

## Architecture

```
┌─────────────────────┐      ┌─────────────────────┐
│   Next.js UI        │      │   FastAPI Backend   │
│   (Vercel)          │ ──▶  │   (Railway)         │
│                     │      │                     │
│  - Input forms      │      │  - Context Parser  │
│  - JSON editors     │      │  - Behaviour       │
│  - Rubric display   │      │  - Rubric Generator│
└─────────────────────┘      └─────────────────────┘
                                  │
                                  ▼
                            Groq (Qwen)
```

## Tech Stack

| Layer | Technology |
|-------|------------|
| Frontend | Next.js 14 (React, TypeScript) |
| Backend | FastAPI (Python) |
| LLM | Groq (Qwen model) |
| Deployment | Vercel (UI) + Railway (API) |

## Project Structure

```
/backend
  /app
    /models/       - Pydantic schemas
    /services/     - Business logic (3 modules)
    /prompts/      - LLM prompts
    /routes/       - API endpoints
    main.py        - FastAPI app
    config.py      - Configuration
  requirements.txt
  railway.json

/frontend
  /app
    /components/   - UI components
    /lib/          - API client
    /types/        - TypeScript types
    page.tsx       - Main page
  package.json
  vercel.json
```

## Setup Instructions

### Prerequisites

- Node.js 18+ 
- Python 3.10+
- Groq API key

### Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy environment variables
cp .env.example .env
# Edit .env and add your GROQ_API_KEY

# Run locally
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

### Frontend Setup

```bash
cd frontend

# Install dependencies (run this when disk space is available)
npm install

# Copy environment variables
cp .env.local.example .env.local
# Edit .env.local and set NEXT_PUBLIC_BACKEND_URL

# Run locally
npm run dev
```

The UI will be available at `http://localhost:3000`

## Environment Variables

| Variable | Location | Description |
|----------|----------|-------------|
| `GROQ_API_KEY` | Backend (.env) | Groq API key for LLM calls |
| `GROQ_MODEL` | Backend (.env) | Model to use (default: qwen-2.5-32b-instruct) |
| `NEXT_PUBLIC_BACKEND_URL` | Frontend (.env.local) | Railway backend URL |

## API Usage

### POST /api/v1/generate-evals

**Request:**
```json
{
  "system_prompt": "You are a sales agent for Acme Corp...",
  "tools": [
    {
      "type": "function",
      "function": {
        "name": "pricing_api",
        "description": "Fetch the latest price",
        "parameters": {
          "type": "object",
          "properties": {
            "product_id": {"type": "string"}
          },
          "required": ["product_id"]
        }
      }
    }
  ],
  "transcript": {
    "conversation_id": "123",
    "messages": [
      {"role": "user", "content": "What's the price?"},
      {"role": "assistant", "content": "Let me check", "tool_calls": [{"tool_name": "pricing_api", "arguments": {"product_id": "A1"}}]},
      {"role": "tool", "tool_name": "pricing_api", "output": {"price": "$200"}},
      {"role": "assistant", "content": "It's $200."}
    ],
    "metadata": {}
  }
}
```

**Response:**
```json
{
  "rubrics": [
    {
      "name": "Pricing Tool Usage",
      "description": "Agent must call pricing_api for price queries",
      "evaluation_criteria": "When user asks about price, invoke pricing_api",
      "examples_of_failure": ["Guessing price without API call"],
      "examples_of_success": ["Calling pricing_api with correct product_id"]
    }
  ],
  "metadata": {
    "agent_type": "sales",
    "detected_behaviors": ["tool_usage"]
  }
}
```

## Deployment

### Railway (Backend)

1. Connect GitHub repository to Railway
2. Add `GROQ_API_KEY` in Railway dashboard
3. Deploy automatically on push

### Vercel (Frontend)

1. Connect GitHub repository to Vercel
2. Add `NEXT_PUBLIC_BACKEND_URL` in Vercel dashboard
3. Deploy automatically on push

## Sample Output

For a sales agent, the generator produces rubrics like:

| Rubric | What it Tests |
|--------|---------------|
| Pricing Tool Usage | Agent calls pricing_api for price questions |
| Demo Conversion | Agent offers demo when user shows interest |
| Competitor Avoidance | Agent avoids discussing competitors |
| Product Knowledge | Agent provides accurate product info |
| Qualification | Agent asks clarifying questions |

## License

MIT
