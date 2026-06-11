# Career Based Device Advisor AI

A Streamlit frontend and FastAPI backend for recommending laptops based on career role, budget, usage duration, and tasks.

## Setup

```bash
pip install -r requirements.txt
```

Optional Gemini support uses `GEMINI_API_KEY` in a local `.env` file.

## Run Frontend

```bash
streamlit run app.py
```

## Run Backend

```bash
uvicorn backend.main:app --reload
```

After starting the API, open:

- API docs: `http://127.0.0.1:8000/docs`
- Health check: `http://127.0.0.1:8000/health`

## Backend Endpoints

- `GET /health` - confirms the API is running
- `GET /devices` - returns all laptops with future-proof scores
- `POST /recommendations` - returns ranked laptop recommendations
- `POST /profile` - converts career profile inputs into specs plus recommendations
- `POST /compare` - compares two devices by name
- `POST /future-proof-score` - returns one device's future-proof score

Example recommendation request:

```json
{
  "budget": 150000,
  "min_ram": 16,
  "preferred_cpu": "i7",
  "gpu_required": true
}
```

## Tests

```bash
python -m pytest
```
