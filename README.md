# RiskGuard AI

AI-powered transaction risk detection for the Razorpay AI Buildathon. It combines an Isolation Forest anomaly model with transparent business rules, stores decisions, and presents a live fintech monitoring dashboard.

## Run locally (Windows PowerShell)

```powershell
# from the RiskGuard AI project root
npm install

# frontend only: http://localhost:5173
npm run dev

# backend only: http://127.0.0.1:8000
npm run backend

# both services, with FRONTEND and BACKEND labels
npm run start:all
```

Open `http://localhost:5173`. The API is proxied through `/api` to the FastAPI backend, whose documentation is at `http://127.0.0.1:8000/docs`. Register an account or use `demo@riskguard.ai` / `Demo@123`.

`Terminate batch job (Y/N)?` means the terminal process was interrupted—usually after pressing `Ctrl + C`. It is not a FastAPI application error.

The API seeds 1,000 realistic transactions on first start. It runs without MongoDB using memory storage; set `MONGODB_URL` to persist data in MongoDB. Analyze transactions manually from the Analyze Transaction screen, then review the explainable risk decision and choose an action.

## API

`POST /auth/register`, `POST /auth/login`, `POST /transactions/analyze`, `GET /transactions`, `GET /transactions/{id}`, `PUT /transactions/{id}/action`, `GET /analytics/dashboard`, `GET /alerts`, `PUT /alerts/{id}/review`, `GET /model/metrics`
