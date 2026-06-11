# Career Based Device Advisor AI

[![Deploy on Railway](https://railway.app/button.svg)](https://railway.app/new/template)

A Streamlit frontend + FastAPI backend for recommending laptops based on career role, budget, usage duration, and tasks — powered by Google Gemini AI.

---

## 🚀 Railway Deployment

### Environment Variables Required

| Variable | Description |
|---|---|
| `GEMINI_API_KEY` | Your Google Gemini API key |
| `API_BASE_URL` | FastAPI internal URL (e.g. `http://localhost:8000`) |

### Live URL
> **Deployed at:** `https://<your-app>.up.railway.app`  *(replace after deploy)*

### Deploy Steps
1. Go to [railway.app](https://railway.app) → Login with GitLab
2. **New Project** → Deploy from GitLab repo → select `career-based-device-advisor-ai`
3. Add environment variables: `GEMINI_API_KEY`
4. Railway auto-detects `railway.toml` and deploys both services
5. Get your live URL from the Railway dashboard 🎉

---

## Local Setup

```bash
pip install -r requirements.txt
```

Create a `.env` file:
```
GEMINI_API_KEY=your_key_here
```

## Run Locally

**Frontend:**
```bash
streamlit run app.py
```

**Backend:**
```bash
uvicorn backend.main:app --reload
```

---

## Backend Endpoints

| Endpoint | Method | Description |
|---|---|---|
| `/health` | GET | Health check |
| `/devices` | GET | All laptops with future-proof scores |
| `/recommendations` | POST | Ranked laptop recommendations |
| `/profile` | POST | Career profile → specs + recommendations |
| `/compare` | POST | Compare two devices by name |
| `/future-proof-score` | POST | Single device future-proof score |

---

## Tests

```bash
python -m pytest
```
