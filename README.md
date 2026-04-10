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

## 📸 Screenshots

### Swagger UI
### Swagger UI
![FastAPI Swagger UI displaying the default API endpoints including POST /register for user registration, POST /login for authentication, GET /profile for user profile retrieval, GET /tasks to read tasks, POST /tasks to create new tasks, PUT /tasks/{task_id} to update existing tasks, and DELETE /tasks/{task_id} to remove tasks. Each endpoint is color-coded by HTTP method: green for POST, blue for GET, orange for PUT, and red for DELETE. The interface shows expandable sections for request and response schemas, providing a complete view of the API documentation with professional formatting against a dark background.](screenshots/swagger-ui.png)

### Register User
![Swagger UI registration form with email and password input fields for creating new user accounts](screenshots/register-user.png)

### Login (Token Generated)
![Swagger UI login response showing a Bearer token in JSON format following successful user authentication](screenshots/login-token.png)

### Authorization
![Swagger UI authorization dialog configured with OAuth2PasswordBearer, showing password flow authentication, token URL set to /login endpoint, and test email credentials ready for authorization to protected routes](screenshots/authorization.png)

### Create Task
![Swagger UI form for creating tasks with input fields for title, description, and user ID](screenshots/create-task.png)

### Get Tasks
Swagger UI displaying a JSON response with a list of tasks. The response shows a success message "Tasks fetched successfully" followed by a data array containing task objects. Each task object includes fields for title (Complete FastAPI project), description (Practice task for backend project), id (1), and user_id (1). The interface has a dark background with syntax-highlighted JSON in green and white text, typical of API documentation tools.
