# TMS Flask API

A RESTful Task Management System API built using **Flask**.

## Features

- User registration and login
- Create, read, update, and delete tasks
- Organize tasks into categories
- JWT authentication for secure access

## Technologies Used

- Python 3.x
- Flask
- SQLite
- Flask-JWT-Extended
- SQLAlchemy ORM

## Installation

1. Clone the repository:
Go into the project folder:
>cd tms-flask-api
Create Virtual Envoriment
>python -m venv venv
Activate Virtual Envoriment
# Windows
>venv\Scripts\activate
# Linux/Mac
>source venv/bin/activate
Install Dependies
>pip install -r requirements.txt
Run python
>python run.py

2. API Endpoints
POST /auth/register → Register a new user
POST /auth/login → Login and get JWT token
GET /tasks → List all tasks
POST /tasks → Create a new task
PUT /tasks/<id> → Update a task
DELETE /tasks/<id> → Delete a task


```bash
git clone git@github.com:BushraBashir901/tms-flask-api.git
