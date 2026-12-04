# Engineering Labs 🛠️

A hands-on engineering repository documenting my journey through Python development, backend engineering, distributed systems, CI/CD, and software reliability.

The objective is to learn engineering concepts through practical implementations, experiments, automated tests, and debugging rather than passive tutorials.

**Repository:** [github.com/AnshSharma16/engineering-labs](https://github.com/AnshSharma16/engineering-labs)

---

## Repository Overview

| Area | Current Work | Technologies |
|---|---|---|
| Python Fundamentals | Calculator implementation and unit tests | Python, Pytest |
| CI/CD | Automated Python CI pipeline | GitHub Actions |
| Distributed Systems | Redis fundamentals and caching | Redis, Python, redis-py |
| Backend Integration | Redis with FastAPI | FastAPI, AsyncIO |
| Code Quality | Linting, formatting and dependency auditing | Ruff, pip-audit |

---

## 1. Python CI/CD Lab

**Objective:** Build an automated Continuous Integration workflow for a Python project.

### Implementation

- Created a calculator module supporting addition and division.
- Added validation for division by zero.
- Wrote automated tests using pytest.
- Configured GitHub Actions to run tests automatically on pushes and pull requests targeting `main`.

### GitHub Actions Workflow

Workflow file: `.github/workflows/python-ci.yml`

The workflow includes:

- Python version matrix: 3.11, 3.12 and 3.13.
- Dependency installation and pip caching.
- Ruff linting.
- Ruff formatting checks.
- Pytest execution with JUnit XML reporting.
- Dependency vulnerability auditing using `pip-audit`.
- Test report upload as a GitHub Actions artifact with seven-day retention.

### Run Locally

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1

python -m pip install -r requirements.txt

python -m ruff check .
python -m ruff format --check .
python -m pytest tests -v
python -m pip_audit
```

---

## 2. Redis — Distributed Systems Lab

**Location:** `labs/distributed-systems/redis/`

**Learning environment:**
- Redis Server 7.0.15
- Python
- redis-py 6.4.0
- Ubuntu 24.04 WSL2
- FastAPI

### Topics Covered

| Topic | Status |
|---|---|
| Redis installation and CLI | Completed |
| SET, GET, DEL and EXISTS | Completed |
| Strings and hashes | Completed |
| TTL and expiration | Completed |
| Python integration | Completed |
| Async Redis operations | Completed |
| JSON serialization | Completed |
| Cache-aside pattern | Completed |
| Cache invalidation | Completed |
| Connection pooling | Code written; execution verification pending |

### Practical Implementations

- Redis string operations and key expiration.
- Asynchronous Redis client integration using `redis.asyncio`.
- JSON serialization and deserialization.
- Cache-aside implementation with simulated database access.
- Cache invalidation after data updates.
- Redis connection management and connection-pool configuration.
- FastAPI application lifespan integration.
- Dependency injection for Redis clients.
- Redis failure handling with database fallback.

### FastAPI Integration

The Redis lab includes a small FastAPI application demonstrating:

- Application startup and shutdown management.
- Redis connection initialization.
- Dependency injection.
- User retrieval through a cache-aside service.
- Redis health checking.
- Fallback behavior when Redis is unavailable.

The demonstration uses an in-memory simulated database rather than a real PostgreSQL connection.

### Testing

Pytest-based asynchronous tests are included for:

- Cache miss followed by cache hit.
- Missing user handling.
- Redis connection failure and database fallback.

Live Redis tests require a running Redis server.

Detailed documentation and implementation:

[Open Redis Lab](labs/distributed-systems/redis/README.md)

---

## Repository Structure

```text
engineering-labs/
│
├── .github/
│   └── workflows/
│       └── python-ci.yml
│
├── labs/
│   └── distributed-systems/
│       └── redis/
│           ├── README.md
│           ├── requirements.txt
│           ├── pytest.ini
│           ├── src/
│           │   ├── basic_operations.py
│           │   ├── cache_aside.py
│           │   ├── cache_invalidation.py
│           │   ├── json_cache.py
│           │   ├── pooling_demo.py
│           │   ├── redis_manager.py
│           │   └── app/
│           │       ├── api/
│           │       ├── core/
│           │       └── services/
│           │
│           └── tests/
│               └── test_user_service.py
│
├── tests/
│   └── test_calculator.py
│
├── calculator.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Engineering Practices

The repository emphasizes:

- Writing small, understandable Python modules.
- Separating application logic into reusable components.
- Writing automated tests for implemented behavior.
- Using Git and GitHub for version control.
- Automating quality checks with GitHub Actions.
- Understanding dependency management and security auditing.
- Learning failure handling and application reliability.
- Documenting concepts, experiments and implementation decisions.

---

## Upcoming Learning Tracks

These are planned areas, not claims of completed implementations.

- Background processing and task queues.
- Redis-based caching and rate limiting.
- PostgreSQL performance and database optimization.
- Cloud fundamentals and infrastructure automation.
- Observability using OpenTelemetry, Prometheus and Grafana.
- Application security and vulnerability scanning.
- AI application development and RAG.
- Data engineering with PySpark and Airflow.

---

## Objective

Build practical engineering skills by implementing, testing, debugging and documenting software systems.

This repository is a continuous learning project. Each completed lab represents hands-on exposure to a concept, not an automatic claim of production-level expertise.

**Learn by building. Validate through testing. Improve through iteration.**# Engineering Labs 🛠️

A hands-on engineering repository documenting my journey through Python development, backend engineering, distributed systems, CI/CD, and software reliability.

The objective is to learn engineering concepts through practical implementations, experiments, automated tests, and debugging rather than passive tutorials.

**Repository:** [github.com/AnshSharma16/engineering-labs](https://github.com/AnshSharma16/engineering-labs)

---

## Repository Overview

| Area | Current Work | Technologies |
|---|---|---|
| Python Fundamentals | Calculator implementation and unit tests | Python, Pytest |
| CI/CD | Automated Python CI pipeline | GitHub Actions |
| Distributed Systems | Redis fundamentals and caching | Redis, Python, redis-py |
| Backend Integration | Redis with FastAPI | FastAPI, AsyncIO |
| Code Quality | Linting, formatting and dependency auditing | Ruff, pip-audit |

---

## 1. Python CI/CD Lab

**Objective:** Build an automated Continuous Integration workflow for a Python project.

### Implementation

- Created a calculator module supporting addition and division.
- Added validation for division by zero.
- Wrote automated tests using pytest.
- Configured GitHub Actions to run tests automatically on pushes and pull requests targeting `main`.

### GitHub Actions Workflow

Workflow file: `.github/workflows/python-ci.yml`

The workflow includes:

- Python version matrix: 3.11, 3.12 and 3.13.
- Dependency installation and pip caching.
- Ruff linting.
- Ruff formatting checks.
- Pytest execution with JUnit XML reporting.
- Dependency vulnerability auditing using `pip-audit`.
- Test report upload as a GitHub Actions artifact with seven-day retention.

### Run Locally

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1

python -m pip install -r requirements.txt

python -m ruff check .
python -m ruff format --check .
python -m pytest tests -v
python -m pip_audit
```

---

## 2. Redis — Distributed Systems Lab

**Location:** `labs/distributed-systems/redis/`

**Learning environment:**
- Redis Server 7.0.15
- Python
- redis-py 6.4.0
- Ubuntu 24.04 WSL2
- FastAPI

### Topics Covered

| Topic | Status |
|---|---|
| Redis installation and CLI | Completed |
| SET, GET, DEL and EXISTS | Completed |
| Strings and hashes | Completed |
| TTL and expiration | Completed |
| Python integration | Completed |
| Async Redis operations | Completed |
| JSON serialization | Completed |
| Cache-aside pattern | Completed |
| Cache invalidation | Completed |
| Connection pooling | Code written; execution verification pending |

### Practical Implementations

- Redis string operations and key expiration.
- Asynchronous Redis client integration using `redis.asyncio`.
- JSON serialization and deserialization.
- Cache-aside implementation with simulated database access.
- Cache invalidation after data updates.
- Redis connection management and connection-pool configuration.
- FastAPI application lifespan integration.
- Dependency injection for Redis clients.
- Redis failure handling with database fallback.

### FastAPI Integration

The Redis lab includes a small FastAPI application demonstrating:

- Application startup and shutdown management.
- Redis connection initialization.
- Dependency injection.
- User retrieval through a cache-aside service.
- Redis health checking.
- Fallback behavior when Redis is unavailable.

The demonstration uses an in-memory simulated database rather than a real PostgreSQL connection.

### Testing

Pytest-based asynchronous tests are included for:

- Cache miss followed by cache hit.
- Missing user handling.
- Redis connection failure and database fallback.

Live Redis tests require a running Redis server.

Detailed documentation and implementation:

[Open Redis Lab](labs/distributed-systems/redis/README.md)

---

## Repository Structure

```text
engineering-labs/
│
├── .github/
│   └── workflows/
│       └── python-ci.yml
│
├── labs/
│   └── distributed-systems/
│       └── redis/
│           ├── README.md
│           ├── requirements.txt
│           ├── pytest.ini
│           ├── src/
│           │   ├── basic_operations.py
│           │   ├── cache_aside.py
│           │   ├── cache_invalidation.py
│           │   ├── json_cache.py
│           │   ├── pooling_demo.py
│           │   ├── redis_manager.py
│           │   └── app/
│           │       ├── api/
│           │       ├── core/
│           │       └── services/
│           │
│           └── tests/
│               └── test_user_service.py
│
├── tests/
│   └── test_calculator.py
│
├── calculator.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Engineering Practices

The repository emphasizes:

- Writing small, understandable Python modules.
- Separating application logic into reusable components.
- Writing automated tests for implemented behavior.
- Using Git and GitHub for version control.
- Automating quality checks with GitHub Actions.
- Understanding dependency management and security auditing.
- Learning failure handling and application reliability.
- Documenting concepts, experiments and implementation decisions.

---

## Upcoming Learning Tracks

These are planned areas, not claims of completed implementations.

- Background processing and task queues.
- Redis-based caching and rate limiting.
- PostgreSQL performance and database optimization.
- Cloud fundamentals and infrastructure automation.
- Observability using OpenTelemetry, Prometheus and Grafana.
- Application security and vulnerability scanning.
- AI application development and RAG.
- Data engineering with PySpark and Airflow.

---

## Objective

Build practical engineering skills by implementing, testing, debugging and documenting software systems.

This repository is a continuous learning project. Each completed lab represents hands-on exposure to a concept, not an automatic claim of production-level expertise.

**Learn by building. Validate through testing. Improve through iteration.**