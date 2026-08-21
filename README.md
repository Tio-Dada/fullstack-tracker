# Full-Stack Application & Task Tracker (REST API + SQLite)

A full-stack CRUD application built with a Python Flask REST API backend, SQLite relational database with parameterized queries, and an asynchronous vanilla JavaScript (ES6+) frontend.

## Architecture
- **Backend:** Flask REST API exposing endpoints (`GET`, `POST`, `PATCH`, `DELETE`).
- **Database:** Persistent SQLite database with parameterized SQL queries to prevent SQL injection vulnerabilities.
- **Frontend:** Single-page interface (HTML5, CSS3 Variables/Flexbox) consuming the API via the JavaScript Fetch API (`async`/`await`).

## API Endpoints
| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/api/tasks` | Fetch all tasks ordered by creation timestamp |
| `POST` | `/api/tasks` | Create a new task (`title`, `category`) |
| `PATCH` | `/api/tasks/<id>` | Toggle completion status (`Pending` / `Completed`) |
| `DELETE` | `/api/tasks/<id>` | Remove a task by ID |

## Setup & Run
1. Clone the repository:
   ```bash
   git clone [https://github.com/](https://github.com/)<YOUR_USERNAME>/fullstack-tracker.git
   cd fullstack-tracker