# Task Management API

A Flask REST API with JWT Authentication, Role-Based Access Control (RBAC), and MongoDB.

## Features

- User Registration
- User Login
- JWT Authentication
- Role-Based Access Control (User/Admin)
- Task CRUD Operations
- MongoDB Integration

## Tech Stack

- Python
- Flask
- MongoDB
- Flask-PyMongo
- Flask-Bcrypt
- PyJWT

## Installation

### Clone Repository

```bash
git clone <your-github-repo-url>
cd internship
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

Create a `.env` file:

```env
SECRET_KEY=your_secret_key
MONGO_URI=your_mongodb_connection_string
```

### Run Application

```bash
python backend/app.py
```

## API Endpoints

### Register User

```http
POST /api/v1/auth/register
```

Request:

```json
{
  "name": "Aditya",
  "email": "aditya@example.com",
  "password": "Password123"
}
```

### Login

```http
POST /api/v1/auth/login
```

Request:

```json
{
  "email": "aditya@example.com",
  "password": "Password123"
}
```

### Create Task

```http
POST /api/v1/tasks
```

### Get Tasks

```http
GET /api/v1/tasks
```

### Update Task

```http
PUT /api/v1/tasks/{task_id}
```

### Delete Task

```http
DELETE /api/v1/tasks/{task_id}
```

### Admin Tasks

```http
GET /api/v1/admin/tasks
```

## Authentication

Use JWT token in request headers:

```text
Authorization: Bearer <token>
```

## Role-Based Access

- User: Access own tasks
- Admin: Access all tasks