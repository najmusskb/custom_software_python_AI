# SakibPos (Django + Vue.js)

Starter full-stack project structure with **Django (REST Framework)** backend and **Vue 3 (Vite)** frontend.

## Project Structure

```text
SakibPos/
├── backend/                 # Django + Django REST Framework
│   ├── apps/
│   │   └── api/             # Main API app (/api/health/)
│   ├── config/              # Django project settings & root URLs
│   ├── .env.example
│   ├── manage.py
│   └── requirements.txt
└── frontend/                # Vue 3 + Vite + Pinia + Vue Router
    ├── public/
    ├── src/
    │   ├── assets/
    │   ├── components/
    │   ├── router/
    │   ├── services/
    │   ├── stores/
    │   ├── views/
    │   ├── App.vue
    │   ├── main.js
    │   └── style.css
    ├── .env.example
    ├── index.html
    ├── package.json
    └── vite.config.js
```

## Setup & Run

### 1. Backend (Django)
```bash
cd backend
python -m venv venv
# Windows PowerShell:
.\venv\Scripts\Activate.ps1
# Install dependencies:
pip install -r requirements.txt
copy .env.example .env
python manage.py migrate
python manage.py runserver
```
Backend runs at `http://127.0.0.1:8000`.

### 2. Frontend (Vue.js)
```bash
cd frontend
npm install
copy .env.example .env
npm run dev
```
Frontend runs at `http://localhost:5173` (with `/api` proxied to `http://127.0.0.1:8000`).
