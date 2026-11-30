
# Engineering Labs 🛠️

A hands-on engineering learning repository focused on developing practical skills required to build, test, deploy, secure, and operate modern software systems.

The goal is to understand real-world engineering practices through small, practical, independently testable labs rather than simply completing tutorials.

## 🎯 Learning Tracks

| Track | Technologies | Learning Focus |
|---|---|---|
| Backend Engineering | Python, FastAPI, PostgreSQL | APIs, testing, performance |
| CI/CD | GitHub Actions | Automated testing and delivery |
| Distributed Systems | Redis, AsyncIO, Queues | Caching, concurrency, retries |
| Cloud & Infrastructure | AWS, Terraform | Cloud deployment and infrastructure as code |
| Observability | OpenTelemetry, Prometheus, Grafana | Logs, metrics, distributed tracing |
| Security | Trivy, IAM | Vulnerability scanning and access control |
| AI Engineering | LLM APIs, Embeddings, RAG, pgvector | AI-powered applications |
| Data Engineering | PySpark, Airflow, Parquet | Data pipelines and orchestration |

## 📁 Repository Structure

```text
engineering-labs/
│
├── .github/
│   └── workflows/
│       └── python-ci.yml
│
├── tests/
│   └── test_calculator.py
│
├── labs/
│   ├── backend/
│   ├── ci-cd/
│   ├── distributed-systems/
│   ├── cloud-infrastructure/
│   ├── observability/
│   ├── security/
│   ├── ai-engineering/
│   └── data-engineering/
│
├── calculator.py
├── requirements.txt
└── README.md
```

Directories will be added as individual learning labs are started.

## 📚 Learning Methodology

Every lab should contain:

1. Conceptual explanation of the technology.
2. Hands-on implementation.
3. Practical exercises.
4. Automated tests wherever applicable.
5. Failure scenarios and debugging.
6. Documentation of technical decisions and observations.

## ⚙️ Engineering Principles

- Understand the problem before selecting a technology.
- Prefer implementation over passive learning.
- Write testable and maintainable code.
- Learn failure handling, reliability, and security.
- Use official documentation as the primary reference.
- Keep secrets and credentials out of source control.
- Document experiments and engineering decisions.
- Never claim proficiency without practical evidence.

## 📈 Learning Progress

### Started
- [ ] Python testing fundamentals
- [ ] GitHub Actions CI pipeline

### Planned
- [ ] Redis fundamentals and caching
- [ ] Background processing and queues
- [ ] API rate limiting
- [ ] AWS fundamentals
- [ ] Terraform
- [ ] OpenTelemetry
- [ ] Prometheus and Grafana
- [ ] Security scanning with Trivy
- [ ] LLM APIs and RAG
- [ ] PySpark and Airflow

## 🏁 Long-Term Objective

Develop practical engineering competence across:

- Python backend engineering
- Distributed systems
- Cloud infrastructure and DevOps
- CI/CD automation
- Observability and application security
- AI application engineering
- Data engineering

This repository represents an ongoing learning journey. Completed labs demonstrate practical exposure, not automatic production-level expertise.

# GitHub Actions and Python CI Lab

## Objective

Build a Python Continuous Integration pipeline using GitHub Actions.

## Project

A simple calculator supporting:
- Addition
- Division
- Division-by-zero validation

## Testing

Framework: pytest

Run locally:

```bash
python -m pip install -r requirements.txt
python -m pytest -v
```

## CI Pipeline

Workflow: `.github/workflows/python-ci.yml`

Triggers:
- Push to main
- Pull requests targeting main

Execution:
1. Checkout repository
2. Set up Python 3.12
3. Install dependencies
4. Execute pytest

Runner: GitHub-hosted Ubuntu

Permissions: contents: read

## Expected Behaviour

- All tests pass: CI succeeds.
- Any test fails: CI fails.
- Corrected tests: CI can pass again.

## Concepts Learned

- Continuous Integration
- GitHub Actions workflows
- YAML configuration
- Workflow triggers
- GitHub-hosted runners
- Jobs and steps
- Actions and shell commands
- Workflow permissions
- Automated Python testing
- CI failure investigation

- Enabled pip dependency caching in GitHub Actions.

- Added Python 3.11, 3.12 and 3.13 CI matrix testing.
