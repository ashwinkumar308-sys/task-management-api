Task Management API 🚀

A simple backend API built using FastAPI with JWT Authentication.

Features

- User Registration & Login
- JWT Authentication
- Create, Read, Update, Delete Tasks
- Protected Routes

Tech Stack

- FastAPI
- SQLAlchemy
- SQLite
- JWT Authentication

API Endpoints

Auth

- POST /register
- POST /login

Tasks

- GET /tasks
- POST /tasks
- PUT /tasks/{id}
- DELETE /tasks/{id}

How to Run

pip install -r requirements.txt
uvicorn main:app --reload

Open: http://127.0.0.1:8000/docs