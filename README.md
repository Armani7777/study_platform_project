# Study Platform — University Management System

Portfolio project: academic process management (not e-learning).

**Stack:** Django 4.2 · Django REST Framework · PostgreSQL · Vue 3 · TypeScript · Vite · Pinia · Tailwind · PrimeVue

---

## Repository layout

```
study_platform_pet_project/
├── apps/                 # Django domain apps
├── common/               # Shared base model / utilities
├── config/               # Django settings & URLs
├── manage.py
├── requirements/
├── .env.example          # Backend env template (copy → .env)
└── frontend/             # Vue 3 SPA
    ├── .env.development
    ├── package.json
    └── src/
```

---

## What you need on another laptop

| Tool | Version (recommended) | Purpose |
|------|----------------------|---------|
| **Git** | any recent | clone repo |
| **Python** | 3.11–3.13 | Django backend |
| **PostgreSQL** | 14+ | database |
| **Node.js** | 20 LTS+ | Vue frontend |
| **npm** | comes with Node | install frontend deps |

Optional:

- **DBeaver** / **pgAdmin** — inspect tables
- IDE — Cursor / VS Code / PyCharm

You do **not** need the SBS project or `app_db_dev`. This project uses its **own** database (`study_platform_dev` by default).

---

## 1. Clone

```bash
git clone https://github.com/Armani7777/study_platform_project.git
cd study_platform_project
```

---

## 2. Backend (Django)

### 2.1 Virtualenv & dependencies

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate

pip install -r requirements/dev.txt
```

### 2.2 Environment file

```bash
# Windows
copy .env.example .env

# macOS / Linux
cp .env.example .env
```

Edit `.env` and set **your** PostgreSQL password:

```env
SECRET_KEY=change-me-in-production
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost

DB_NAME=study_platform_dev
DB_USER=postgres
DB_PASSWORD=YOUR_POSTGRES_PASSWORD
DB_HOST=127.0.0.1
DB_PORT=5432
```

### 2.3 Create database

In `psql`, pgAdmin, or DBeaver:

```sql
CREATE DATABASE study_platform_dev;
```

PostgreSQL must be running on the laptop.

### 2.4 Migrate & (optional) admin user

```bash
python manage.py migrate
python manage.py createsuperuser
```

### 2.5 Run API / Admin

```bash
python manage.py runserver
```

- Admin: http://127.0.0.1:8000/admin/
- API base (when endpoints are added): http://127.0.0.1:8000/api/

---

## 3. Frontend (Vue)

Open a **second** terminal:

```bash
cd frontend
npm install
npm run dev
```

Open: http://127.0.0.1:5173/

### Login (mock mode)

Frontend starts with `VITE_USE_MOCK=true` (see `frontend/.env.development`).

Use any email + any password, for example:

- Email: `admin@university.edu`
- Password: `admin123`

When Django REST APIs are ready, set `VITE_USE_MOCK=false` and keep Vite proxy / `VITE_API_BASE_URL` pointed at the backend.

---

## Typical local workflow

| Process | Command | URL |
|---------|---------|-----|
| PostgreSQL | OS service / Docker | `127.0.0.1:5432` |
| Backend | `python manage.py runserver` | http://127.0.0.1:8000 |
| Frontend | `cd frontend && npm run dev` | http://127.0.0.1:5173 |

Both backend and frontend should run at the same time for a full UI (today UI can run alone on mock data).

---

## Current status

**Done**

- Domain models + PostgreSQL migrations
- Multi-university academic schema (users, curriculum, groups, subjects, schedule, grades)
- Vue app: layout, dashboard, feature list pages, reusable UI, mock API layer, auth guards

**Not done yet (next milestones)**

- Full Django REST API endpoints wired to pages
- Real JWT auth end-to-end
- Create/edit forms connected to backend

---

## Troubleshooting

| Problem | Fix |
|---------|-----|
| `password authentication failed` | Wrong `DB_PASSWORD` in `.env` |
| `database does not exist` | `CREATE DATABASE study_platform_dev;` |
| Frontend login loops | Clear site data / localStorage, or open `/login` |
| Port 5173 or 8000 busy | Change port: `npm run dev -- --port 5174` or `runserver 8001` |
| `ModuleNotFoundError` | Activate `venv` and `pip install -r requirements/dev.txt` |

---

## License / purpose

Portfolio / learning project for backend architecture and a modern admin UI. Not a Platonus/Moodle clone.
