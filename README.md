Name: Ogbanu Divine Chimuanya 
Level: 200
Matric no: 24/13891
Department: Computer science 

# Student Task Management System (STMS)

## Project Overview
The Student Task Management System (STMS) is a simple software application developed to help students manage their daily academic tasks efficiently. The system allows users to create, view, update, and delete tasks. It was developed as an academic project to demonstrate understanding of the Software Development Life Cycle (SDLC) and basic backend development using Python and Flask.

---

## Objectives
- To apply the concepts of the Software Development Life Cycle (SDLC)
- To design and implement a functional software system
- To demonstrate CRUD (Create, Read, Update, Delete) operations
- To practice version control using Git and GitHub

---

## Features
- Add a new task
- View all existing tasks
- Update task details and status
- Delete a task
- Simple and easy-to-use REST API

---

## Technologies Used
- **Programming Language:** Python
- **Framework:** Flask
- **Architecture:** RESTful API
- **Version Control:** Git & GitHub

---

## System Design
Each task in the system contains the following attributes:
- Task ID
- Title
- Description
- Status (Pending or Completed)

The system uses a TaskManager class to handle all task-related operations.

---

## How to Run the Project

### 1. Install Python
Ensure Python is installed on your system.

### 2. Install Dependencies
Run the following command:
```
pip install -r requirements.txt
```

### 3. Run the Application
```
python app.py
```

### 4. Test the Application
Use Postman or any API testing tool to test the endpoints.

---

## API Endpoints

| Method | Endpoint | Description |
|------|---------|-------------|
| POST | /tasks | Add a new task |
| GET | /tasks | Get all tasks |
| PUT | /tasks/<id> | Update a task |
| DELETE | /tasks/<id> | Delete a task |

---

## Software Development Life Cycle (SDLC)
This project follows the SDLC phases:
1. Requirement Analysis
2. System Design
3. Implementation
4. Testing
5. Deployment
6. Maintenance

---

## Future Improvements
- Database integration (MySQL or SQLite)
- User authentication and authorization
- Frontend interface
- Cloud deployment

---

## Author
Chimuanya Ogbanu

This project was developed for educational purposes.
