# Todo App – Full Stack (React + Django REST + PostgreSQL)

This project is a simple **Todo application** with:

* **Frontend**: React (Vite)
* **Backend**: Django REST Framework + PostgreSQL
* Works in **Local Mode** (frontend uses browser storage) or **API Mode** (frontend connects to Django backend).

---

## 📦 Repositories

* **Frontend (React + Vite)**: [GitHub Repo](https://github.com/Shantanujain18/todoapp_frontend)
* **Backend (Django + DRF)**: [GitHub Repo](https://github.com/Shantanujain18/todoapp_backend)

---

## 🛠️ Requirements

* Node.js ≥ 18
* npm ≥ 9
* Python ≥ 3.11
* PostgreSQL ≥ 14
* Git

---

## ⚙️ Setup Instructions

### 1. Clone both repositories

```bash
# Frontend
git clone https://github.com/Shantanujain18/todoapp_frontend.git
cd todo-frontend
npm install
cd ..

# Backend
git clone https://github.com/Shantanujain18/todoapp_backend.git
cd todo-backend
python -m venv .venv
source .venv/bin/activate    # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cd ..
```

---

### 2. PostgreSQL Setup

#### Install PostgreSQL (macOS example)

```bash
brew install postgresql@15
brew services start postgresql@15
```

Verify:

```bash
psql --version
pg_isready
```

#### Create Database and User

```bash
psql -U postgres -d postgres
```

Inside `psql`:

```sql
CREATE DATABASE todo_db;
CREATE USER todo_user WITH PASSWORD 'strongpassword';
GRANT ALL PRIVILEGES ON DATABASE todo_db TO todo_user;
\q
```

---

### 3. Backend Configuration

Create a `.env` file inside `todo-backend/`:

```
DEBUG=True
SECRET_KEY=change-me
DATABASE_URL=postgres://todo_user:strongpassword@127.0.0.1:5432/todo_db
ALLOWED_HOSTS=127.0.0.1,localhost
CORS_ALLOWED_ORIGINS=http://127.0.0.1:5173,http://localhost:5173
TIME_ZONE=Asia/Kolkata
```

Run migrations:

```bash
cd todo-backend
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
```

Run server:

```bash
python manage.py runserver
```

Backend will be live at **[http://127.0.0.1:8000](http://127.0.0.1:8000)**

---

### 4. Frontend Configuration

Create `.env` inside `todo-frontend/`:

```
VITE_API_BASE_URL=http://127.0.0.1:8000/api
```

Run dev server:

```bash
cd todo-frontend
npm run dev
```

Frontend will be live at **[http://127.0.0.1:5173](http://127.0.0.1:5173)**

---

## ▶️ Project Execution Flow

1. Start **PostgreSQL** service
2. Run **backend (Django)**:

   ```bash
   cd todo-backend
   source .venv/bin/activate
   python manage.py runserver
   ```
3. Run **frontend (React)**:

   ```bash
   cd todo-frontend
   npm run dev
   ```
4. Open browser at **[http://localhost:5173](http://localhost:5173)** → The React app loads

   * If `VITE_API_BASE_URL` is set → API Mode (tasks saved in Postgres)
   * If not set → Local Mode (tasks saved in browser storage)

---

## 📊 Features

* Add, edit, toggle, and delete todos
* Clear completed todos
* Filters (All / Active / Completed)
* Progress tracking
* Reporting endpoint (`/api/todos/report/`) in backend
* External API suggestion (`/api/todos/suggest/`)

---

## 🚀 Deployment

* **Frontend**: Deploy `dist/` to Vercel, Netlify, or any static host
* **Backend**: Deploy to Render / Railway / Fly.io with PostgreSQL
* Set env variables (`DATABASE_URL`, `VITE_API_BASE_URL`, `ALLOWED_HOSTS`, `CORS_ALLOWED_ORIGINS`) in deployment platform

---

## 📂 Folder Structure

```
todo-frontend/
  src/
    api/
    components/
    App.jsx
    main.jsx
    index.css

todo-backend/
  config/
  todoapp/      # Django app (models, views, serializers)
  manage.py
```
## 🚀 Local Mode Deployed at

Local Mode is Live at **[https://shantanutodoapp.netlify.app/](https://shantanutodoapp.netlify.app/)**
