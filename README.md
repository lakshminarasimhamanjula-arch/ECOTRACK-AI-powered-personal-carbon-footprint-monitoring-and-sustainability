# EcoTrack — Personal Carbon Footprint Monitoring & Sustainability Recommendation System

EcoTrack is a full-stack, AI-powered web application that helps individuals measure, visualize, and reduce their daily carbon footprint across **Transportation**, **Food Consumption**, and **Household Energy Usage**.

---

## Project Architecture

```text
ECOTRACK/
├── backend/
│   ├── app.py                        # Flask application factory & API registration
│   ├── config.py                     # Environment-driven configuration
│   ├── requirements.txt              # Python dependencies
│   ├── .env.example                  # Backend environment variable template
│   ├── Dockerfile                    # Cloud Run container definition
│   ├── app.yaml                      # Google App Engine configuration
│   ├── routes/
│   │   ├── auth_routes.py            # Registration, login, profile & Firebase sync
│   │   ├── activity_routes.py        # Activity CRUD, live estimator & factor docs
│   │   ├── dashboard_routes.py       # Aggregated dashboard summary endpoint
│   │   ├── budget_routes.py          # Carbon budget configuration & progress
│   │   ├── recommendation_routes.py  # Groq AI recommendation endpoints
│   │   └── achievement_routes.py     # Streaks & sustainability badges
│   ├── services/
│   │   ├── emission_factors.py       # Documented DEFRA/EPA/IEA/dietary factors
│   │   ├── carbon_interface_service.py # Carbon Interface API + automatic fallback
│   │   ├── groq_service.py           # Groq LLM coaching + rule-based fallback
│   │   ├── firebase_service.py       # Firebase Admin (Firestore/Auth) + local JSON fallback
│   │   ├── analytics_service.py      # Daily/weekly/monthly totals & trend series
│   │   └── achievement_service.py    # Consecutive streak & 9 badge evaluators
│   ├── utils/
│   │   ├── auth_middleware.py        # Bearer token verification decorator
│   │   └── validators.py             # Strict input validation for all payloads
│   └── tests/
│       └── test_ecotrack.py          # Pytest unit & API integration tests
├── frontend/
│   ├── index.html
│   ├── package.json
│   ├── vite.config.js                # Dev proxy to Flask (:5000)
│   ├── tailwind.config.js
│   ├── .env.example                  # Frontend environment variable template
│   ├── Dockerfile & nginx.conf       # Production container build
│   └── src/
│       ├── App.jsx
│       ├── context/AuthContext.jsx   # Unified Firebase Auth & Local Demo Auth
│       ├── services/
│       │   ├── api.js                # Typed REST client
│       │   └── firebase.js           # Firebase Web SDK setup
│       ├── components/Layout.jsx     # Responsive sidebar & mobile navigation
│       └── pages/
│           ├── AuthPage.jsx          # Login, Register & One-Click Demo login
│           ├── DashboardPage.jsx     # KPIs, charts, alerts, AI tips & badges
│           ├── TrackerPage.jsx       # Transport, Food & Energy loggers + estimator
│           ├── AnalyticsPage.jsx     # 7/30/90d charts & CSV export
│           ├── CoachPage.jsx         # Groq AI hotspot analysis & action cards
│           ├── BudgetPage.jsx        # Daily/weekly/monthly carbon budgets
│           ├── AchievementsPage.jsx  # Streaks & badge progress
│           └── MethodologyPage.jsx   # Documented conversion factors table
├── firebase/
│   ├── firestore.rules               # User-scoped Firestore security rules
│   └── firestore.indexes.json        # Composite Firestore query indexes
└── deploy/
    └── cloudbuild.yaml               # Google Cloud Build -> Cloud Run pipeline
```

---

## Core Features Implemented

1. **Transportation Tracking**: Supports Car (petrol, diesel, hybrid, electric), Motorcycle, Bus, Train, and Bicycle with distance in `km` and DEFRA 2024 emission factors.
2. **Food Consumption Tracking**: Supports Vegan, Vegetarian (standard / dairy-rich), and Non-Vegetarian (standard / poultry / fish / red meat) meal tracking based on Scarborough et al. (2023) & Poore & Nemecek (2018).
3. **Household Energy Tracking**: Logs electricity consumption in `kWh` across selectable regional grids (`GLOBAL`, `IN`, `US`, `GB`, `EU`). Integrates with the **Carbon Interface API** and automatically falls back to documented grid factors if the API key is absent or unreachable.
4. **AI Sustainability Coach**: Integrates **Groq LLM API** (`llama-3.3-70b-versatile`) to inspect recent footprint trends, detect high-emission hotspots, recommend practical reductions with estimated `kg CO2e` savings, and provide a daily sustainability tip (with deterministic rule-based fallback if offline).
5. **Interactive Dashboard & Historical Analytics**: Built with React, Tailwind CSS, and Recharts (area trend vs daily budget line, category donut chart, 7/30/90-day stacked bar charts, and CSV export).
6. **Personal Carbon Budget**: Daily, weekly, and monthly limits with remaining allowance calculation and warning (`>= 80%`) / exceeded (`> 100%`) alerts.
7. **Achievement System**: Tracks current and longest daily logging streaks, 7-day habit calendar, and 9 unlockable badges with live progress bars.

---

## Local Setup & Running Instructions

### Prerequisites
- **Python 3.10+** (`python --version`)
- **Node.js 18+** & **npm** (`node --version`, `npm --version`)

### 1. Start the Flask Backend

```bash
cd backend
python -m venv venv

# Windows PowerShell:
.\venv\Scripts\Activate.ps1
# macOS / Linux:
# source venv/bin/activate

pip install -r requirements.txt
copy .env.example .env   # Windows (or: cp .env.example .env)
python app.py
```

The backend runs on **`http://localhost:5000`**.
> **Instant Evaluation Mode:** Without external API keys or Firebase credentials, the backend automatically starts in **Local JSON Mode** (`backend/data/local_store.json`) with a pre-seeded demo account (`demo@ecotrack.app` / `EcoTrack2026!`) containing 14 days of realistic activities, plus full fallback calculations for Carbon Interface and Groq AI.

### 2. Start the React Frontend

Open a second terminal:

```bash
cd frontend
npm install
copy .env.example .env   # Windows (or: cp .env.example .env)
npm run dev
```

Open **`http://localhost:5173`** in your browser.
Click **"One-Click Demo Account (14-Day Sample Data)"** or register a brand-new account.

---

## Connecting Real External Services (Optional / Production)

### A. Groq LLM API
1. Create an API key at [console.groq.com](https://console.groq.com/keys).
2. Add `GROQ_API_KEY=gsk_...` to `backend/.env` and restart Flask.

### B. Carbon Interface API
1. Obtain a key at [carboninterface.com](https://www.carboninterface.com/).
2. Add `CARBON_INTERFACE_API_KEY=...` to `backend/.env` and restart Flask.

### C. Firebase Authentication & Firestore
1. Create a Firebase project in the [Firebase Console](https://console.firebase.google.com/).
2. Enable **Authentication** (Email/Password and Google provider) and create a **Firestore Database**.
3. Download a Service Account JSON key (`Project Settings -> Service Accounts -> Generate new private key`), save it securely outside git (e.g., `backend/firebase-service-account.json`), and set in `backend/.env`:
   ```env
   FIREBASE_PROJECT_ID=your-project-id
   FIREBASE_CREDENTIALS_PATH=firebase-service-account.json
   ```
4. Copy your Firebase Web App config values into `frontend/.env` (`VITE_FIREBASE_API_KEY`, etc.).
5. Deploy security rules & indexes from `firebase/`:
   ```bash
   firebase deploy --only firestore:rules,firestore:indexes
   ```

---

## Running Backend Tests

```bash
cd backend
pytest -v
```

`backend/tests/test_ecotrack.py` verifies emission factor math, Carbon Interface API fallback handling, strict input validation, budget alerts, achievement unlocking, AI recommendation fallback, and full API CRUD flows.

---

## Deploying to Google Cloud Platform (Cloud Run)

1. Ensure the [Google Cloud CLI](https://cloud.google.com/sdk) is authenticated (`gcloud auth login` and `gcloud config set project YOUR_PROJECT_ID`).
2. Submit the Cloud Build pipeline:
   ```bash
   gcloud builds submit --config deploy/cloudbuild.yaml .
   ```
3. Set `GROQ_API_KEY`, `CARBON_INTERFACE_API_KEY`, `SECRET_KEY`, and `CORS_ORIGINS` as Cloud Run environment variables / Secret Manager secrets on the `ecotrack-api` service.
