# 🚀 Project Management API

A RESTful Project Management API built with **FastAPI**, **SQLAlchemy**, **SQLite**, and **JWT Authentication**. The application implements **Role-Based Access Control (RBAC)**, allowing secure project, task, and member management.

---

## 📌 Features

### 🔐 Authentication
- User Registration (Sign Up)
- User Login
- JWT Token Authentication
- Password Hashing using Passlib (bcrypt)

### 👥 User Management
- Create User Account
- Secure Login
- User-specific Authorization

### 📁 Project Management
- Create Project
- View Projects
- Update Project
- Delete Project

### 👨‍👩‍👧 Member Management
- Add Members to Projects
- View Project Members
- Role-based Member Access

### ✅ Task Management
- Create Tasks
- Assign Tasks
- Update Task Status
- Delete Tasks
- View Tasks by Project

### 🔒 Role-Based Access Control (RBAC)
Different user roles have different permissions.

Example roles:
- Admin
- Manager
- Member

---

# 🛠️ Tech Stack

- **Backend:** FastAPI
- **Language:** Python 3
- **Database:** SQLite
- **ORM:** SQLAlchemy
- **Authentication:** JWT
- **Password Hashing:** Passlib + bcrypt
- **Validation:** Pydantic
- **API Testing:** Swagger UI / Postman
- **Server:** Uvicorn

---

# 📂 Project Structure

```
Project_management_api/
│
├── app/
│   ├── routers/
│   │   ├── auth.py
│   │   ├── projects.py
│   │   ├── members.py
│   │   ├── tasks.py
│   │
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── crud.py
│   ├── oauth2.py
│   ├── permissions.py
│   ├── security.py
│   └── main.py
│
├── requirements.txt
└── README.md
```

---

# ⚙️ Installation

## 1. Clone Repository

```bash
git clone https://github.com/yourusername/project-management-api.git
```

```bash
cd project-management-api
```

---

## 2. Create Virtual Environment

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Linux/Mac

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

If you don't have a requirements file:

```bash
pip install fastapi
pip install uvicorn
pip install sqlalchemy
pip install pydantic
pip install python-jose
pip install passlib[bcrypt]
pip install python-multipart
```

---

## 4. Run the Application

```bash
uvicorn app.main:app --reload
```

Server starts at

```
http://127.0.0.1:8000
```

---

# 📖 API Documentation

Swagger UI

```
http://127.0.0.1:8000/docs
```

ReDoc

```
http://127.0.0.1:8000/redoc
```

---

# 🔑 Authentication Flow

1. Register a new user.
2. Login with email and password.
3. Receive a JWT access token.
4. Click **Authorize** in Swagger UI.
5. Enter:

```
Bearer <your_access_token>
```

6. Access protected endpoints.

---

# 📌 API Endpoints

## Authentication

| Method | Endpoint | Description |
|----------|-------------|----------------|
| POST | `/auth/signup` | Register User |
| POST | `/auth/login` | Login |

---

## Projects

| Method | Endpoint |
|----------|------------|
| POST | `/projects/` |
| GET | `/projects/` |
| GET | `/projects/{id}` |
| PUT | `/projects/{id}` |
| DELETE | `/projects/{id}` |

---

## Members

| Method | Endpoint |
|----------|------------|
| POST | `/members/` |
| GET | `/members/` |
| DELETE | `/members/{id}` |

---

## Tasks

| Method | Endpoint |
|----------|------------|
| POST | `/tasks/` |
| GET | `/tasks/` |
| GET | `/tasks/{id}` |
| PUT | `/tasks/{id}` |
| DELETE | `/tasks/{id}` |

---

# 🗄️ Database

The application uses **SQLite**.

Database file:

```
project.db
```

Tables include:

- Users
- Projects
- Members
- Tasks

---

# 🔐 Security

- Password Hashing
- JWT Authentication
- Protected Routes
- Role-Based Access Control
- Request Validation

---

# 🧪 Testing

The API can be tested using:

- Swagger UI
- Postman
- Thunder Client

---

# 📸 Screenshots

Add screenshots of:

- Swagger UI
- User Registration
- Login
- Project Creation
- Task Creation
- Database Tables

Example:

```
screenshots/
    swagger.png
    login.png
    projects.png
    tasks.png
```

---

# 🚀 Future Improvements

- Email Verification
- Password Reset
- Refresh Tokens
- File Upload
- Notifications
- Pagination
- Search & Filtering
- Docker Support
- PostgreSQL/MySQL Support
- CI/CD Pipeline

---

# 👨‍💻 Author

**Tamilselvi**

Project: **Project Management API with Authentication & RBAC**

---

# 📄 License

This project is developed for learning and educational purposes.