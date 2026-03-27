# CRUD App — FastAPI

A simple CRUD REST API built with FastAPI following MVC architecture.

## Setup

1. Clone the repo
2. Create virtual environment
    python -m venv .venv
    .venv\Scripts\activate  # Windows
3. Install dependencies
    pip install -r requirements.txt
4. Run the server
    uvicorn main:app --reload

## Endpoints

| Method | URL | Description |
|--------|-----|-------------|
| POST   | /crud/ | Create item |
| GET    | /crud/ | Get all items |
| GET    | /crud/{id} | Get one item |
| PUT    | /crud/{id} | Update item |
| DELETE | /crud/{id} | Delete item |
```

---

## What your repo should look like before pushing
```
CRUD/
  main.py
  requirements.txt   ✅
  README.md          ✅
  .gitignore         ✅
  src/
    index.py
    model/
    controller/
    routes/
