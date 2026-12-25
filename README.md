# AI Maintenance Assistant

A small assistant for industrial maintenance. It covers two tasks from the assessment:

- **Task 1, triage:** classifies a complaint (Electrical, Mechanical, Sensor, Unknown), sets a priority (Low, Medium, High), returns JSON and stores it in SQLite.
- **Task 4, RAG:** answers maintenance questions from a small set of documents and returns the chunks it used.

**Stack:** FastAPI, LangChain, Groq, Chroma, `all-MiniLM-L6-v2` embeddings, SQLite, React, Tailwind CSS.

## Project structure

```
backend/
  app/
    main.py        API routes and CORS
    config.py      settings from .env
    database.py    SQLite: create, save, read
    triage/        Task 1: schemas and LLM classification
    rag/           Task 4: ingestion, schemas, answering
  data/            sample maintenance documents (.txt)
frontend/          React UI for triage and saved complaints
```

## Setup

Commands are for Windows PowerShell.

### Backend

```powershell
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Create `backend/.env`:

```
GROQ_API_KEY=your_key
GROQ_MODEL=a_groq_model_that_supports_tool_calling
FRONTEND_URL=http://localhost:5173
```

Build the vector database, then start the server. Run both from `backend/`:

```powershell
python -m app.rag.ingest
uvicorn app.main:app --reload
```

The first run downloads the embedding model. API docs: `http://127.0.0.1:8000/docs`

### Frontend

In a second terminal:

```powershell
cd frontend
npm install
```

Create `frontend/.env`:

```
VITE_API_URL=http://127.0.0.1:8000
```

```powershell
npm run dev
```

Open `http://localhost:5173`.

## API

| Method | Route | Purpose |
|---|---|---|
| GET | `/health` | Health check |
| POST | `/triage` | Classify and save a complaint |
| GET | `/complaints` | List saved complaints |
| POST | `/question` | Answer a question from the documents |

## How it works

**Triage:** the request is validated, then the LLM receives the category and priority rules with the complaint. Its reply must match a Pydantic schema, so only the allowed values are accepted. The result is saved with a parameterized query.

**RAG:** `ingest.py` splits each document into chunks (500 characters, 50 overlap), adds the document title to each chunk, embeds them and stores them in Chroma. For a question, the 3 closest chunks are retrieved and sent to the LLM with instructions to answer only from them.

## Sample inputs and outputs

LLM wording can differ between runs.

### `POST /triage`

| Complaint | Category | Priority |
|---|---|---|
| Motor is making a grinding noise and has stopped | Mechanical | High |
| Temperature reading jumps randomly | Sensor | Medium |
| There is smoke coming from the control panel | Electrical | High |
| Something is wrong with the machine | Unknown | Low |

Example response:

```json
{
  "id": 1,
  "category": "Electrical",
  "priority": "High",
  "reason": "Smoke from the control panel indicates a serious electrical fault and fire risk, requiring immediate attention."
}
```

The `id` depends on how many complaints are already saved.

### `POST /question`

Question outside the documents:

```json
{ "question": "What is the price of a new motor?" }
```

```json
{
  "answer": "Not found in documents.",
}
```

Question covered by the documents:

```json
{ "question": "Why is my motor so hot?" }
```

```json
{
    "answer":"""
        Your motor is hot likely because one (or more) of the common causes of motor overheating is present. According to the document, the typical reasons are:

         **Blocked cooling vents** – restricting airflow makes the motor body retain heat.  
         **Overload** – the motor is being asked to deliver more power than its name‑plate rating.  
         **Faulty bearings** – worn or damaged bearings generate friction and heat.  
         **Low voltage** – insufficient supply voltage causes the motor to draw excess current, heating it up.

         Check the motor by first switching it off and isolating power, then clean any blocked vents, verify the cooling fan turns freely, and measure the current to see if it exceeds the name‑plate rating. If the bearing housing is also hot, the bearing condition may be contributing to the temperature.

         Sources: motor_overheating.txt, bearing_noise.txt, electrical_safety.txt
            """
}
```

The documents in `backend/data/` are sample content written for this demo, not real maintenance manuals.