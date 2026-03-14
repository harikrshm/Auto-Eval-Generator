# Auto-Evaluation Generator - Task Tracker

## Project Overview

**Purpose**: Auto-generate evaluation rubrics for voice AI agents by analyzing system prompts, tool definitions, and conversation transcripts.

**Architecture**:
- Frontend: Next.js on Vercel
- Backend: FastAPI on Railway
- LLM: Groq (Qwen model)

**Input Schema**:
```json
{
  "system_prompt": "string",
  "tools": [...],  // OpenAI JSON Schema format
  "transcript": {
    "conversation_id": "string",
    "messages": [
      {
        "role": "user|assistant|tool",
        "content": "string",
        "tool_calls": [{"tool_name": "string", "arguments": {}}],
        "tool_name": "string",
        "output": {}
      }
    ],
    "metadata": {}
  }
}
```

**Output Schema**:
```json
{
  "rubrics": [
    {
      "name": "string",
      "description": "string",
      "evaluation_criteria": "string",
      "examples_of_failure": ["string"],
      "examples_of_success": ["string"]
    }
  ],
  "metadata": {
    "agent_type": "string",
    "detected_behaviors": ["string"]
  }
}
```

**Key Requirements**:
- Domain-specific, behavioral rubrics (not generic like "task completion")
- No scoring criteria
- 5 rubrics per evaluation
- Production-quality focus

---

## Phase 1: Backend (FastAPI) - Railway Deployment

### Task 1.1: Project Setup
- [ ] 1.1.1 Initialize FastAPI project structure in `/backend` folder
- [ ] 1.1.2 Create `requirements.txt` with dependencies:
  - fastapi
  - uvicorn
  - groq
  - pydantic
  - python-dotenv
  - httpx
- [ ] 1.1.3 Create `backend/app/config.py` for Groq configuration
  - Add model selection (default: Qwen from Groq)
  - Add GROQ_API_KEY environment variable handling
- [ ] 1.1.4 Create `.env.example` with `GROQ_API_KEY` placeholder
- [ ] 1.1.5 Create `.gitignore` for Python/env files

### Task 1.2: Data Models
- [ ] 1.2.1 Create `backend/app/models/__init__.py`
- [ ] 1.2.2 Create `backend/app/models/request.py` with:
  - `ToolCall` - tool name and arguments
  - `TranscriptMessage` - role, content, optional tool_calls, tool_name, output
  - `TranscriptMetadata` - optional metadata
  - `Transcript` - conversation_id, messages list, metadata
  - `ToolDefinition` - OpenAI format (type, function with name, description, parameters)
  - `GenerateEvalsRequest` - system_prompt, tools list, transcript
- [ ] 1.2.3 Create `backend/app/models/response.py` with:
  - `Rubric` - name, description, evaluation_criteria, examples_of_failure (list), examples_of_success (list)
  - `Metadata` - agent_type, detected_behaviors (list)
  - `GenerateEvalsResponse` - rubrics list, metadata

### Task 1.3: Context Parser Module
- [ ] 1.3.1 Create `backend/app/prompts/context_parser_prompt.txt`
  - System prompt to extract: agent objectives, capabilities, required behaviors, tool mapping
  - Instructions to output JSON format
- [ ] 1.3.2 Create `backend/app/services/__init__.py`
- [ ] 1.3.3 Create `backend/app/services/context_parser.py`
  - Function: `parse_context(system_prompt: str, tools: List[dict]) -> dict`
  - Call Groq LLM to extract structured context
  - Return: objectives, capabilities, required_behaviors, tool_mapping
- [ ] 1.3.4 Add error handling for LLM calls (timeout, invalid response)

### Task 1.4: Behaviour Analyser Module
- [ ] 1.4.1 Create `backend/app/prompts/behaviour_analyser_prompt.txt`
  - System prompt to analyze: conversation flow, tool usage patterns, errors encountered, success indicators, behavioral gaps
  - Instructions to output JSON format
- [ ] 1.4.2 Create `backend/app/services/behaviour_analyser.py`
  - Function: `analyze_behaviour(transcript: dict) -> dict`
  - Call Groq LLM to analyze conversation
  - Return: conversation_flow, tool_usage_patterns, errors_encountered, success_indicators, behavioral_gaps
- [ ] 1.4.3 Add error handling for LLM calls

### Task 1.5: Rubric Generator Module
- [ ] 1.5.1 Create `backend/app/prompts/rubric_generator_prompt.txt`
  - System prompt to generate 5 domain-specific behavioral rubrics
  - Must be task-aligned, not generic (e.g., "Pricing Tool Usage" not "Task Completion")
  - Each rubric: name, description, evaluation_criteria, examples_of_failure, examples_of_success
  - Instructions to output JSON array of 5 rubrics
- [ ] 1.5.2 Create `backend/app/services/rubric_generator.py`
  - Function: `generate_rubrics(context: dict, behaviour: dict) -> List[Rubric]`
  - Call Groq LLM to generate rubrics
  - Parse and validate LLM JSON response
- [ ] 1.5.3 Add validation to ensure exactly 5 rubrics are generated with all required fields

### Task 1.6: API Routes
- [ ] 1.6.1 Create `backend/app/routes/__init__.py`
- [ ] 1.6.2 Create `backend/app/routes/eval_routes.py`
  - Implement `POST /generate-evals` endpoint
  - Validate incoming request using Pydantic models
  - Call context_parser.parse_context()
  - Call behaviour_analyser.analyze_behaviour()
  - Call rubric_generator.generate_rubrics()
  - Return formatted response
- [ ] 1.6.3 Add error handling:
  - 400 for invalid request
  - 500 for internal errors
  - 503 for LLM service unavailable

### Task 1.7: Main App Configuration
- [ ] 1.7.1 Create `backend/app/__init__.py`
- [ ] 1.7.2 Create `backend/app/main.py`
  - Initialize FastAPI app
  - Include eval routes
  - Add CORS middleware (allow Vercel frontend domain)
  - Add health check endpoint `GET /health`
- [ ] 1.7.3 Create `backend/requirements.txt` with all dependencies

### Task 1.8: Local Testing
- [ ] 1.8.1 Test backend locally with `uvicorn app.main:app --reload`
- [ ] 1.8.2 Create sample test data:
  - Sample system prompt (e.g., sales agent)
  - Sample tool definitions (pricing_api, schedule_demo)
  - Sample transcript with tool calls
- [ ] 1.8.3 Test POST /generate-evals endpoint
- [ ] 1.8.4 Verify output format matches spec (5 rubrics, all fields present)

### Task 1.9: Railway Deployment
- [ ] 1.9.1 Create `backend/railway.json` with configuration:
  - build command: pip install -r requirements.txt
  - start command: uvicorn app.main:app --host 0.0.0.0 --port $PORT
- [ ] 1.9.2 Deploy to Railway
- [ ] 1.9.3 Set GROQ_API_KEY in Railway dashboard environment variables
- [ ] 1.9.4 Test production endpoint on Railway
- [ ] 1.9.5 Get Railway URL for frontend configuration

---

## Phase 2: Frontend (Next.js) - Vercel Deployment

### Task 2.1: Project Setup
- [ ] 2.1.1 Initialize Next.js project in `/frontend` folder with TypeScript
- [ ] 2.1.2 Install dependencies:
  - axios (API calls)
  - react-json-view (JSON editing/display)
  - lucide-react (icons)
- [ ] 2.1.3 Create `.env.local` with `NEXT_PUBLIC_BACKEND_URL` (Railway URL)
- [ ] 2.1.4 Configure Tailwind CSS (optional, for styling)

### Task 2.2: Types
- [ ] 2.2.1 Create `frontend/app/types/index.ts`
  - Define TypeScript interfaces matching backend request/response schemas

### Task 2.3: Components - Input Form
- [ ] 2.3.1 Create `frontend/app/components/InputForm.tsx`
  - System prompt textarea (required)
  - Tools JSON editor - textarea with JSON validation (required)
  - Transcript JSON editor - textarea with JSON validation (required)
  - Submit button with loading state
  - "Clear" button to reset form
- [ ] 2.3.2 Add input validation:
  - All fields required
  - Tools must be valid JSON array
  - Transcript must be valid JSON object
- [ ] 2.3.3 Add sample data buttons for quick testing

### Task 2.4: Components - Rubric Display
- [ ] 2.4.1 Create `frontend/app/components/RubricCard.tsx`
  - Display single rubric with:
    - Name (bold heading)
    - Description
    - Evaluation criteria
    - Examples of failure (styled as error/warning)
    - Examples of success (styled as success/green)
- [ ] 2.4.2 Create `frontend/app/components/RubricDisplay.tsx`
  - Grid or list of RubricCards
  - Empty state when no rubrics available
- [ ] 2.4.3 Add "Copy JSON" button to copy entire rubrics output to clipboard
- [ ] 2.4.4 Add "Download JSON" button to download as file

### Task 2.5: API Integration
- [ ] 2.5.1 Create `frontend/app/lib/api.ts`
  - Function: `generateEvals(data: GenerateEvalsRequest): Promise<GenerateEvalsResponse>`
  - Configure axios instance with backend URL from env
  - Add timeout (30 seconds)
  - Add error handling with user-friendly messages

### Task 2.6: Main Page
- [ ] 2.6.1 Create `frontend/app/page.tsx`
  - Page title: "Auto-Evaluation Generator"
  - Combine InputForm and RubricDisplay components
  - Manage state: isLoading, error, rubrics, metadata
  - Handle form submission and display results
- [ ] 2.6.2 Create `frontend/app/layout.tsx`
  - Add metadata (title, description)
  - Configure fonts (Inter default)

### Task 2.7: UI Polish
- [ ] 2.7.1 Add loading spinner during API call
- [ ] 2.7.2 Add error message display with retry option
- [ ] 2.7.3 Make UI responsive (mobile-friendly)
- [ ] 2.7.4 Add header with project name
- [ ] 2.7.5 Add footer with version info

### Task 2.8: Vercel Deployment
- [ ] 2.8.1 Create `frontend/vercel.json` configuration
- [ ] 2.8.2 Deploy to Vercel
- [ ] 2.8.3 Set NEXT_PUBLIC_BACKEND_URL in Vercel dashboard
- [ ] 2.8.4 Verify frontend can call Railway backend
- [ ] 2.8.5 Test full end-to-end flow (UI -> API -> Rubrics)

---

## Phase 3: Documentation & Handover

### Task 3.1: Documentation
- [ ] 3.1.1 Update root README.md with:
  - Project description
  - Architecture diagram (text-based)
  - Tech stack (Next.js, FastAPI, Groq, Vercel, Railway)
  - Setup instructions for frontend and backend
  - Environment variables list
  - API endpoint documentation
- [ ] 3.1.2 Document all environment variables:
  - Backend: GROQ_API_KEY
  - Frontend: NEXT_PUBLIC_BACKEND_URL

### Task 3.2: Final Verification
- [ ] 3.2.1 Test full end-to-end flow with real data
- [ ] 3.2.2 Verify JSON input/output formats match specs
- [ ] 3.2.3 Check error handling in both frontend and backend
- [ ] 3.2.4 Verify rubrics are domain-specific (not generic)
- [ ] 3.2.5 Verify 5 rubrics generated with all required fields

---

## Quick Start Commands

```bash
# Backend (Local Development)
cd backend
pip install -r requirements.txt
cp .env.example .env  # Add GROQ_API_KEY
uvicorn app.main:app --reload

# Frontend (Local Development)
cd frontend
npm install
npm run dev
```

---

## Environment Variables

| Variable | Location | Description |
|----------|----------|-------------|
| GROQ_API_KEY | Railway | Groq API key for LLM calls |
| NEXT_PUBLIC_BACKEND_URL | Vercel | Railway backend URL (e.g., https://your-app.railway.app) |

---

## API Reference

### POST /generate-evals

**Request Body**:
```json
{
  "system_prompt": "You are a sales agent for Acme Corp...",
  "tools": [
    {
      "type": "function",
      "function": {
        "name": "pricing_api",
        "description": "Fetch the latest price of a product",
        "parameters": {
          "type": "object",
          "properties": {
            "product_id": {"type": "string", "description": "Unique product identifier"}
          },
          "required": ["product_id"]
        }
      }
    }
  ],
  "transcript": {
    "conversation_id": "123",
    "messages": [
      {"role": "user", "content": "What is the price of A1?"},
      {"role": "assistant", "content": "Let me check that for you.", "tool_calls": [{"tool_name": "pricing_api", "arguments": {"product_id": "A1"}}]},
      {"role": "tool", "tool_name": "pricing_api", "output": {"price": "$200"}},
      {"role": "assistant", "content": "The product costs $200."}
    ],
    "metadata": {}
  }
}
```

**Response**:
```json
{
  "rubrics": [
    {
      "name": "Pricing Tool Usage",
      "description": "Agent must call pricing_api when user asks about prices",
      "evaluation_criteria": "When user asks pricing question, agent should invoke pricing_api tool before responding",
      "examples_of_failure": ["Agent guesses price without calling API", "Agent says 'I don't know' without checking tool"],
      "examples_of_success": ["Agent calls pricing_api with correct product_id and uses result in response"]
    }
  ],
  "metadata": {
    "agent_type": "sales",
    "detected_behaviors": ["tool_usage", "price_queries"]
  }
}
```

---

Last Updated: 2026-03-13
