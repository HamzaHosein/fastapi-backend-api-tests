# 🧪 Backend API Test Suite (FastAPI)

This repository contains a comprehensive automated QA test suite for a RESTful backend API built with **FastAPI**.  
The project focuses on **API correctness, security, data integrity, and edge-case handling**, following real-world QA testing practices.

This suite was designed as a **portfolio project** to demonstrate backend testing skills for **QA / SDET / Backend QA roles**.

---

## 🔍 What This Project Tests

The test suite validates the full API contract, including:

- API health & smoke testing
- User creation & authentication
- Authorization enforcement
- Task CRUD operations
- Ownership & data isolation
- Database persistence
- Input validation & edge cases

All tests are written using **pytest** and **FastAPI’s TestClient**.

---

## 🧱 Tech Stack

- Python
- FastAPI
- pytest
- SQLite
- JWT Authentication

---

## 📁 Test Structure

```
- documentation/
  - test_plan.md
  - sample_test_cases.md
  - sample_bug_reports.md

- tests/
  - health/
    - test_health_status.py

  - users/
    - test_user_creation_201.py
    - test_user_creation_duplicate_email_409.py

  - auth/
    - test_login_success_and_failures.py
    - test_auth_enforcement.py

  - tasks_create/
    - test_create_task_201.py
    - test_create_task_persists_to_db.py
    - test_create_task_preserves_title_whitespace.py
    - test_create_task_allows_long_title.py
    - test_create_tasks_no_id_collisions.py
    - test_create_tasks_allow_duplicate_titles.py

  - tasks_list/
    - test_list_tasks_empty.py
    - test_list_tasks_returns_only_users_tasks.py

  - tasks_update/
    - test_update_task_updates_completed_in_db.py
    - test_update_task_404_when_not_found.py
    - test_update_task_enforces_ownership.py

  - tasks_delete/
    - test_delete_task_204_and_removes_from_db.py
    - test_delete_task_404_when_already_deleted.py
    - test_delete_task_enforces_ownership.py

  - validation/
    - test_user_and_task_validation_errors.py

  - smoke/
    - test_smoke.py

  - conftest.py

- app/
  - main.py
  - database.py
  - models.py
  - schemas.py
  - auth.py
  - routes/
    - users.py
    - tasks.py

- README.md
- requirements.txt
- .gitignore


```



---

## 🔍 What This Project Tests

The test suite validates the full API contract, including:

- API health & smoke testing
- User creation & authentication
- Authorization enforcement
- Task CRUD operations
- Ownership & data isolation
- Database persistence
- Input validation & edge cases

All tests are written using **pytest** and **FastAPI’s TestClient**.

---

## ✅ Test Coverage Highlights

### 🩺 Health & Smoke
- Confirms API availability (`GET /health`)
- Fast failure detection if service is down

### 👤 User Management
- Valid user creation (`201 Created`)
- Duplicate email detection (`409 Conflict`)
- Email/password validation (`422 Unprocessable Entity`)

### 🔐 Authentication & Authorization
- Token generation for valid credentials
- Rejection of invalid or missing tokens
- Authorization enforcement on all protected endpoints

### 📝 Task Management
- Create, list, update, and delete tasks
- Ownership enforcement (user A cannot access user B’s data)
- Data isolation between users
- Database persistence verification
- Proper handling of non-existent resources (`404 Not Found`)

### ⚠️ Validation & Edge Cases
- Empty or invalid fields
- Long titles
- Duplicate task titles
- Rapid task creation (ID collision prevention)

---

## ▶️ How to Run Tests

Run the following commands in order from the project root.

```bash
# 1. Clone the repository
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name

# 2. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate    # macOS / Linux
venv\Scripts\activate       # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run tests
pytest

# 5. Generate HTML test report
pytest --html=report.html