# FlashCode Backend

FlashCode Backend is a REST API for tracking coding problem practice — managing problems, learning notes, study plans, spaced revisions, flashcards, and session summaries. Built with **Python**, **FastAPI**, and **SQLAlchemy** using a layered architecture (API → Service → Repository → Database).

---

## Table of Contents

- [Technical Stack](#technical-stack)
- [Architecture](#architecture)
- [Getting Started](#getting-started)
- [Authentication](#authentication)
- [Domain Models](#domain-models)
- [External Interfaces](#external-interfaces)
- [API Reference](#api-reference)
  - [Health Check](#health-check)
  - [Authentication](#authentication-1)
  - [Problems](#problems)
  - [Learning](#learning)
  - [Plans](#plans)
  - [Revisions](#revisions)
  - [Flashcards](#flashcards)
  - [Dashboard](#dashboard)
  - [Search](#search)
  - [Upload](#upload)
  - [Session](#session)
- [Project Structure](#project-structure)

---

## Technical Stack

| Category | Technology |
|---|---|
| Language | Python 3 |
| Web Framework | [FastAPI](https://fastapi.tiangolo.com/) `0.138.1` |
| ASGI Server | [Uvicorn](https://www.uvicorn.org/) `0.49.0` |
| ORM | [SQLAlchemy](https://www.sqlalchemy.org/) `2.0.51` |
| Validation / Schemas | [Pydantic](https://docs.pydantic.dev/) `2.13.4` |
| Authentication | JWT via [python-jose](https://python-jose.readthedocs.io/) `3.5.0` |
| Password Hashing | [bcrypt](https://github.com/pyca/bcrypt/) `5.0.0` |
| Database | SQLite (file: `flashcode.db`) |
| File Uploads | [python-multipart](https://github.com/Kludex/python-multipart) `0.32.0` |
| CSV Processing | [pandas](https://pandas.pydata.org/) (used in upload service; not listed in `requirements.txt`) |
| Email Validation | [email-validator](https://github.com/JoshData/python-email-validator) `2.3.0` |
| Environment Config | [python-dotenv](https://github.com/theskumar/python-dotenv) `1.2.2` (available but not wired in code yet) |

---

## Architecture

The application follows a **layered architecture**:

```
Client
  ↓
API Layer        (app/api/v1/)       — HTTP routes, request/response binding
  ↓
Service Layer    (app/services/)     — Business logic, validation, orchestration
  ↓
Repository Layer (app/repository/)   — Database queries and persistence
  ↓
Database         (SQLite via SQLAlchemy)
```

- **Schemas** (`app/schemas/`) define Pydantic request/response models.
- **Models** (`app/models/`) define SQLAlchemy ORM entities.
- **Core** (`app/core/`) handles JWT creation/validation and auth dependencies.

Tables are auto-created on startup via `Base.metadata.create_all(bind=engine)` in `app/main.py`.

---

## Getting Started

### Prerequisites

- Python 3.10+ recommended
- pip

### Installation

```bash
# Clone the repository and enter the project directory
cd flashcode-backend

# Create and activate a virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate   # macOS/Linux
# venv\Scripts\activate    # Windows

# Install dependencies
pip install -r requirements.txt

# pandas is required for CSV upload but is not in requirements.txt
pip install pandas
```

### Run the Server

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

Interactive API docs:

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

---

## Authentication

Most endpoints require a **Bearer JWT token** obtained from `POST /auth/login`.

Include the token in requests:

```
Authorization: Bearer <access_token>
```

| Setting | Value |
|---|---|
| Algorithm | HS256 |
| Token expiry | 60 minutes |
| Secret key | Hardcoded in `app/core/security.py` (`change-this-secret-in-production`) |

> **Note:** Change `SECRET_KEY` before deploying to production. Consider moving it to an environment variable.

### Public Endpoints (no auth required)

- `GET /`
- `POST /auth/register`
- `POST /auth/login`
- `GET /problems`
- `GET /problems/{problem_id}`

All other endpoints require authentication.

---

## Domain Models

All ORM models live under `app/models/`. Models that extend `TimestampMixin` include `id`, `created_at`, and `updated_at`.

### `User` — `app/models/user.py`

| Column | Type | Notes |
|---|---|---|
| `id` | int (PK) | Auto-increment |
| `name` | string(100) | |
| `email` | string(255) | Unique, indexed |
| `password_hash` | string(255) | bcrypt hash |
| `avatar_url` | string(500) | Nullable |
| `role` | string(20) | Default: `"user"` |
| `created_at` | datetime | |
| `updated_at` | datetime | |

### `Problem` — `app/models/problem.py`

| Column | Type | Notes |
|---|---|---|
| `id` | int (PK) | |
| `title` | string(255) | |
| `url` | string(500) | Unique |
| `description` | text | |
| `difficulty` | string(20) | e.g. Easy, Medium, Hard |
| `platform` | string(50) | Default: `"LeetCode"` |

### `Learning` — `app/models/learning.py`

| Column | Type | Notes |
|---|---|---|
| `id` | int (PK) | |
| `user_id` | int (FK → users) | |
| `problem_id` | int (FK → problems) | |
| `learning_points` | JSON (list) | Key takeaways |
| `time_complexity` | string(50) | |
| `space_complexity` | string(50) | |
| `confidence` | int | Self-rated confidence |
| `time_taken_minutes` | int | |
| `revision_date` | date | Nullable |
| `revision_count` | int | Default: 0 |
| `active` | bool | Default: true |
| `created_at` | datetime | |
| `updated_at` | datetime | |

### `Plan` — `app/models/plan.py`

| Column | Type | Notes |
|---|---|---|
| `id` | int (PK) | |
| `user_id` | int (FK → users) | |
| `problem_id` | int (FK → problems) | |
| `task_date` | date | |
| `start_time` | time | |
| `end_time` | time | |
| `priority` | string(20) | Default: `"Medium"` |
| `status` | string(20) | Default: `"Pending"` |
| `completed` | bool | Default: false |
| `rescheduled_start_time` | time | Nullable |
| `rescheduled_end_time` | time | Nullable |
| `created_at` | datetime | |
| `updated_at` | datetime | |

### `Revision` — `app/models/revision.py`

| Column | Type | Notes |
|---|---|---|
| `id` | int (PK) | |
| `user_id` | int (FK → users) | |
| `learning_id` | int (FK → learning) | |
| `revision_no` | int | Default: 1 |
| `scheduled_date` | date | |
| `completed_date` | date | Nullable |
| `completed` | bool | Default: false |
| `created_at` | datetime | |
| `updated_at` | datetime | |

### `Flashcard` — `app/models/flashcard.py`

| Column | Type | Notes |
|---|---|---|
| `id` | int (PK) | |
| `user_id` | int (FK → users) | |
| `problem_id` | int (FK → problems) | |
| `question` | string(500) | |
| `answer` | text | |
| `category` | string(100) | Default: `"General"` |
| `mastered` | bool | Default: false |
| `created_at` | datetime | |
| `updated_at` | datetime | |

### Entity Relationships

```
User ──┬── Learning ── Revision
       ├── Plan ────── Problem
       └── Flashcard ─ Problem
```

---

## External Interfaces

### SQLite Database

- **Connection URL:** `sqlite:///./flashcode.db` (configured in `app/database/database.py`)
- **Session management:** `SessionLocal` sessionmaker with dependency injection via `get_db()` in `app/database/dependencies.py`
- **No external database server** — uses a local SQLite file created at startup

### Local File System

- **Upload directory:** `uploads/` (created automatically on CSV upload)
- **Endpoint:** `POST /upload/monthly-plan` saves uploaded CSV files to disk before processing

### No Third-Party API Integrations

The backend does not call external services (e.g. LeetCode API, cloud storage, or email providers). Problem data is stored locally and entered by users or imported via CSV.

---

## API Reference

Base URL: `http://127.0.0.1:8000`

Unless noted, authenticated endpoints require:

```
Authorization: Bearer <access_token>
```

---

### Health Check

#### `GET /`

**Auth:** None

**Response `200`:**

```json
{
  "message": "FlashCode Backend Running 🚀"
}
```

---

### Authentication

#### `POST /auth/register`

**Auth:** None

**Request Body:**

```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "password": "securepassword"
}
```

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | string | Yes | Display name |
| `email` | string (email) | Yes | Must be unique |
| `password` | string | Yes | Plain text (hashed before storage) |

**Response `200`:**

```json
{
  "message": "User registered successfully",
  "user_id": 1,
  "email": "john@example.com"
}
```

**Errors:**

| Status | Detail |
|---|---|
| 400 | `"Email already registered"` |

---

#### `POST /auth/login`

**Auth:** None

**Request Body:**

```json
{
  "email": "john@example.com",
  "password": "securepassword"
}
```

**Response `200`:**

```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "user": {
    "id": 1,
    "name": "John Doe",
    "email": "john@example.com"
  }
}
```

**Errors:**

| Status | Detail |
|---|---|
| 401 | `"Invalid email or password"` |

---

#### `GET /auth/me`

**Auth:** Required

**Response `200`:**

```json
{
  "id": 1,
  "name": "John Doe",
  "email": "john@example.com",
  "role": "user"
}
```

---

### Problems

#### `POST /problems`

**Auth:** Required

**Request Body:**

```json
{
  "title": "Two Sum",
  "url": "https://leetcode.com/problems/two-sum/",
  "description": "Find two numbers that add up to target.",
  "difficulty": "Easy",
  "platform": "LeetCode"
}
```

| Field | Type | Required | Default |
|---|---|---|---|
| `title` | string | Yes | — |
| `url` | string | Yes | Must be unique |
| `description` | string | Yes | — |
| `difficulty` | string | Yes | — |
| `platform` | string | No | `"LeetCode"` |

**Response `200`:** `ProblemResponse`

```json
{
  "id": 1,
  "title": "Two Sum",
  "url": "https://leetcode.com/problems/two-sum/",
  "description": "Find two numbers that add up to target.",
  "difficulty": "Easy",
  "platform": "LeetCode"
}
```

**Errors:**

| Status | Detail |
|---|---|
| 400 | `"Problem already exists."` |

---

#### `GET /problems`

**Auth:** None

**Response `200`:** `ProblemResponse[]`

---

#### `GET /problems/{problem_id}`

**Auth:** None

**Path Params:** `problem_id` (int)

**Response `200`:** `ProblemResponse`

**Errors:**

| Status | Detail |
|---|---|
| 404 | `"Problem not found."` |

---

#### `DELETE /problems/{problem_id}`

**Auth:** Required

**Path Params:** `problem_id` (int)

**Response `200`:**

```json
{
  "message": "Problem deleted successfully."
}
```

---

### Learning

#### `POST /learning`

**Auth:** Required

Creates a new learning record or updates an existing one for the same user + problem.

**Request Body:**

```json
{
  "problem_id": 1,
  "learning_points": ["Use hash map for O(n) lookup", "Handle edge cases"],
  "time_complexity": "O(n)",
  "space_complexity": "O(n)",
  "confidence": 7,
  "time_taken_minutes": 45,
  "revision_date": "2026-07-01"
}
```

| Field | Type | Required | Default |
|---|---|---|---|
| `problem_id` | int | Yes | — |
| `learning_points` | string[] | Yes | — |
| `time_complexity` | string | Yes | — |
| `space_complexity` | string | Yes | — |
| `confidence` | int | Yes | — |
| `time_taken_minutes` | int | Yes | — |
| `revision_date` | date (ISO) | No | `null` |

**Response `200`:** `LearningResponse`

```json
{
  "id": 1,
  "problem_id": 1,
  "learning_points": ["Use hash map for O(n) lookup"],
  "time_complexity": "O(n)",
  "space_complexity": "O(n)",
  "confidence": 7,
  "time_taken_minutes": 45,
  "revision_date": "2026-07-01",
  "revision_count": 0,
  "active": true
}
```

---

#### `GET /learning`

**Auth:** Required

**Response `200`:** Array of `LearningResponse` objects for the current user.

---

#### `GET /learning/{problem_id}`

**Auth:** Required

**Path Params:** `problem_id` (int)

**Response `200`:** `LearningResponse`

**Errors:**

| Status | Detail |
|---|---|
| 404 | `"Learning not found."` |

---

### Plans

#### `POST /plans`

**Auth:** Required

**Request Body:**

```json
{
  "problem_id": 1,
  "task_date": "2026-06-30",
  "start_time": "09:00:00",
  "end_time": "10:00:00",
  "priority": "Medium"
}
```

| Field | Type | Required | Default |
|---|---|---|---|
| `problem_id` | int | Yes | — |
| `task_date` | date (ISO) | Yes | — |
| `start_time` | time (ISO) | Yes | — |
| `end_time` | time (ISO) | Yes | — |
| `priority` | string | No | `"Medium"` |

**Response `200`:** `PlanResponse`

```json
{
  "id": 1,
  "problem_id": 1,
  "task_date": "2026-06-30",
  "start_time": "09:00:00",
  "end_time": "10:00:00",
  "priority": "Medium",
  "status": "Pending",
  "completed": false,
  "rescheduled_start_time": null,
  "rescheduled_end_time": null
}
```

---

#### `GET /plans`

**Auth:** Required

**Response `200`:** `PlanResponse[]` — all plans for the current user.

---

#### `GET /plans/today`

**Auth:** Required

**Response `200`:** `PlanResponse[]` — plans scheduled for today.

---

#### `GET /plans/{plan_id}`

**Auth:** Required

**Response `200`:** `PlanResponse`

**Errors:**

| Status | Detail |
|---|---|
| 404 | `"Plan not found."` |

---

#### `PUT /plans/{plan_id}`

**Auth:** Required

**Request Body** (all fields optional):

```json
{
  "task_date": "2026-07-01",
  "start_time": "10:00:00",
  "end_time": "11:00:00",
  "priority": "High",
  "status": "In Progress",
  "completed": true,
  "rescheduled_start_time": "14:00:00",
  "rescheduled_end_time": "15:00:00"
}
```

**Response `200`:** `PlanResponse`

---

#### `DELETE /plans/{plan_id}`

**Auth:** Required

**Response `200`:**

```json
{
  "message": "Plan deleted successfully."
}
```

---

### Revisions

#### `POST /revisions`

**Auth:** Required

**Request Body:**

```json
{
  "learning_id": 1,
  "scheduled_date": "2026-07-05"
}
```

**Response `200`:** `RevisionResponse`

```json
{
  "id": 1,
  "learning_id": 1,
  "revision_no": 1,
  "scheduled_date": "2026-07-05",
  "completed_date": null,
  "completed": false
}
```

---

#### `GET /revisions`

**Auth:** Required

**Response `200`:** `RevisionResponse[]`

---

#### `GET /revisions/today`

**Auth:** Required

**Response `200`:** `RevisionResponse[]` — revisions scheduled for today.

---

#### `GET /revisions/{revision_id}`

**Auth:** Required

**Response `200`:** `RevisionResponse`

---

#### `PUT /revisions/{revision_id}`

**Auth:** Required

**Request Body** (all fields optional):

```json
{
  "completed": true,
  "completed_date": "2026-07-05"
}
```

**Response `200`:** `RevisionResponse`

---

#### `DELETE /revisions/{revision_id}`

**Auth:** Required

**Response `200`:**

```json
{
  "message": "Revision deleted successfully."
}
```

---

### Flashcards

#### `POST /flashcards`

**Auth:** Required

**Request Body:**

```json
{
  "problem_id": 1,
  "question": "What is the time complexity of Two Sum with a hash map?",
  "answer": "O(n)",
  "category": "Complexity"
}
```

| Field | Type | Required | Default |
|---|---|---|---|
| `problem_id` | int | Yes | — |
| `question` | string | Yes | — |
| `answer` | string | Yes | — |
| `category` | string | No | `"General"` |

**Response `200`:** `FlashcardResponse`

```json
{
  "id": 1,
  "problem_id": 1,
  "question": "What is the time complexity of Two Sum with a hash map?",
  "answer": "O(n)",
  "category": "Complexity",
  "mastered": false
}
```

---

#### `GET /flashcards`

**Auth:** Required

**Response `200`:** `FlashcardResponse[]`

---

#### `GET /flashcards/{flashcard_id}`

**Auth:** Required

**Response `200`:** `FlashcardResponse`

---

#### `PUT /flashcards/{flashcard_id}`

**Auth:** Required

**Request Body** (all fields optional):

```json
{
  "question": "Updated question",
  "answer": "Updated answer",
  "category": "Pattern",
  "mastered": true
}
```

**Response `200`:** `FlashcardResponse`

---

#### `DELETE /flashcards/{flashcard_id}`

**Auth:** Required

**Response `200`:**

```json
{
  "message": "Flashcard deleted successfully."
}
```

---

### Dashboard

#### `GET /dashboard`

**Auth:** Required

Returns aggregated statistics for the authenticated user.

**Response `200`:**

```json
{
  "total_problems": 150,
  "total_learning": 42,
  "total_plans": 30,
  "total_revisions": 18,
  "total_flashcards": 95,
  "today_plans": 3,
  "today_completed": 1,
  "pending_revisions": 5,
  "average_confidence": 6.8
}
```

| Field | Description |
|---|---|
| `total_problems` | Global count of all problems in the system |
| `total_learning` | User's learning records |
| `total_plans` | User's study plans |
| `total_revisions` | User's revision entries |
| `total_flashcards` | User's flashcards |
| `today_plans` | Plans scheduled for today |
| `today_completed` | Today's plans marked completed |
| `pending_revisions` | Revisions not yet completed |
| `average_confidence` | Mean confidence score across user's learning records |

---

### Search

#### `GET /search?query=<search_term>`

**Auth:** Required

**Query Params:**

| Param | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | Search term |

Searches across:

- **Problems** — title (case-insensitive partial match)
- **Learning** — learning points containing the query
- **Flashcards** — question (case-insensitive partial match)

**Response `200`:**

```json
{
  "problems": [
    {
      "id": 1,
      "title": "Two Sum",
      "url": "https://leetcode.com/problems/two-sum/",
      "description": "...",
      "difficulty": "Easy",
      "platform": "LeetCode"
    }
  ],
  "learning": [
    {
      "id": 1,
      "problem_id": 1,
      "learning_points": ["..."],
      "time_complexity": "O(n)",
      "space_complexity": "O(n)",
      "confidence": 7,
      "time_taken_minutes": 45,
      "revision_date": null,
      "revision_count": 0,
      "active": true
    }
  ],
  "flashcards": [
    {
      "id": 1,
      "problem_id": 1,
      "question": "...",
      "answer": "...",
      "category": "General",
      "mastered": false
    }
  ]
}
```

---

### Upload

#### `POST /upload/monthly-plan`

**Auth:** Required

**Content-Type:** `multipart/form-data`

**Form Field:**

| Field | Type | Required |
|---|---|---|
| `file` | file (CSV) | Yes |

**Expected CSV Columns:**

| Column | Type | Description |
|---|---|---|
| `title` | string | Problem title |
| `url` | string | Problem URL (used as unique key) |
| `description` | string | Problem description |
| `difficulty` | string | Difficulty level |
| `platform` | string | e.g. LeetCode |
| `task_date` | date | Plan date |
| `start_time` | time | Plan start time |
| `end_time` | time | Plan end time |
| `priority` | string | Plan priority |

For each row, the service creates the problem if it does not exist (by URL), then creates a plan for the authenticated user.

**Response `200`:**

```json
{
  "message": "Upload successful",
  "total_rows": 30,
  "plans_created": 30
}
```

Uploaded files are saved to the `uploads/` directory.

---

### Session

#### `POST /session/save`

**Auth:** Required

Saves a complete practice session in a single request — creates/updates a problem, saves learning notes, creates flashcards, and optionally schedules a revision.

**Request Body:**

```json
{
  "title": "Two Sum",
  "url": "https://leetcode.com/problems/two-sum/",
  "description": "Find two numbers that add up to target.",
  "difficulty": "Easy",
  "platform": "LeetCode",
  "learning_points": ["Use hash map", "Check complement"],
  "time_complexity": "O(n)",
  "space_complexity": "O(n)",
  "confidence": 8,
  "time_taken_minutes": 30,
  "revision_date": "2026-07-03",
  "flashcards": [
    {
      "question": "Two Sum optimal approach?",
      "answer": "Hash map — O(n) time, O(n) space",
      "category": "Pattern"
    }
  ]
}
```

| Field | Type | Required | Default |
|---|---|---|---|
| `title` | string | Yes | — |
| `url` | string | Yes | — |
| `description` | string | Yes | — |
| `difficulty` | string | Yes | — |
| `platform` | string | No | `"LeetCode"` |
| `learning_points` | string[] | Yes | — |
| `time_complexity` | string | Yes | — |
| `space_complexity` | string | Yes | — |
| `confidence` | int | Yes | — |
| `time_taken_minutes` | int | Yes | — |
| `revision_date` | date (ISO) | No | `null` |
| `flashcards` | FlashcardItem[] | No | `[]` |

**FlashcardItem:**

| Field | Type | Default |
|---|---|---|
| `question` | string | — |
| `answer` | string | — |
| `category` | string | `"General"` |

**Response `200`:**

```json
{
  "message": "Session saved successfully.",
  "problem_id": 1
}
```

---

## Project Structure

```
flashcode-backend/
├── app/
│   ├── main.py                  # FastAPI app entry point, router registration
│   ├── api/v1/                  # HTTP route handlers
│   │   ├── auth.py
│   │   ├── problems.py
│   │   ├── learning.py
│   │   ├── plans.py
│   │   ├── revisions.py
│   │   ├── flashcards.py
│   │   ├── dashboard.py
│   │   ├── search.py
│   │   ├── upload.py
│   │   └── session.py
│   ├── core/                    # Auth & security utilities
│   │   ├── auth.py              # JWT dependency (get_current_user)
│   │   └── security.py          # Password hashing, token creation
│   ├── database/
│   │   ├── database.py          # SQLAlchemy engine, session, Base
│   │   └── dependencies.py      # get_db() dependency
│   ├── models/                  # SQLAlchemy ORM domain models
│   │   ├── base.py              # TimestampMixin
│   │   ├── user.py
│   │   ├── problem.py
│   │   ├── learning.py
│   │   ├── plan.py
│   │   ├── revision.py
│   │   └── flashcard.py
│   ├── schemas/                 # Pydantic request/response schemas
│   │   ├── auth.py
│   │   ├── problem.py
│   │   ├── learning.py
│   │   ├── plan.py
│   │   ├── revision.py
│   │   ├── flashcard.py
│   │   ├── dashboard.py
│   │   ├── search.py
│   │   ├── upload.py
│   │   └── session.py
│   ├── services/                # Business logic layer
│   │   ├── auth_service.py
│   │   ├── problem_service.py
│   │   ├── learning_service.py
│   │   ├── plan_service.py
│   │   ├── revision_service.py
│   │   ├── flashcard_service.py
│   │   ├── dashboard_service.py
│   │   ├── search_service.py
│   │   ├── upload_service.py
│   │   └── session_service.py
│   └── repository/              # Data access layer
│       ├── auth_repository.py
│       ├── problem_repository.py
│       ├── learning_repository.py
│       ├── plan_repository.py
│       ├── revision_repository.py
│       ├── flashcard_repository.py
│       ├── dashboard_repository.py
│       └── search_repository.py
├── requirements.txt
├── test.py                      # Local security utility script
├── flashcode.db                 # SQLite database (created at runtime)
└── uploads/                     # Uploaded CSV files (created at runtime)
```

---

## Error Handling

The API uses standard HTTP status codes:

| Status | Usage |
|---|---|
| 200 | Success |
| 400 | Bad request (duplicate email, duplicate problem URL) |
| 401 | Unauthorized (invalid/missing JWT, wrong credentials) |
| 404 | Resource not found |

Error responses follow FastAPI's default format:

```json
{
  "detail": "Error message here"
}
```

---

## Notes & Known Considerations

- **JWT secret** is hardcoded — must be externalized for production.
- **pandas** is used by the upload service but is missing from `requirements.txt`.
- **python-dotenv** is listed as a dependency but environment variables are not yet loaded in the codebase.
- **User-scoped data** (learning, plans, revisions, flashcards) is filtered by the authenticated user's ID. Problems are shared globally across all users.
- **Upsert behavior:** `POST /learning` and `POST /session/save` update an existing learning record if one already exists for the same user + problem combination.
