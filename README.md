# Task Management API

## Features
- User Authentication (JWT)
- Create, Read, Update, Delete Tasks
- User-specific task access

## Tech Stack
- FastAPI
- SQLAlchemy
- SQLite

## How to Run
uvicorn main:app --reload

## Endpoints
- POST /register
- POST /login
- GET /tasks
- POST /tasks
- PUT /tasks/{id}
- DELETE /tasks/{id}