# MaverickAI

Enterprise-grade onboarding and training management platform powered by autonomous multi-agent AI.

## Architecture

- **Backend**: FastAPI, SQLAlchemy, LangChain
- **Frontend**: Next.js 14, Tailwind CSS, Shadcn UI
- **Database**: PostgreSQL 15
- **Orchestration**: n8n, Docker Compose

## Quick Start

1.  **Prerequisites**: Docker & Docker Compose.
2.  **Environment**:
    ```bash
    cp .env.example .env
    # Add OPENAI_API_KEY
    ```
3.  **Run**:
    ```bash
    docker-compose up -d --build
    ```
4.  **Access**:
    -   Frontend: http://localhost:3000
    -   Backend API: http://localhost:8000/docs
    -   n8n: http://localhost:5678

## Data Seeding

To populate the database with synthetic data:
```bash
python scripts/seed_data.py
```

## Workflows

Import the workflows from `n8n/workflows/` into your n8n instance to enable automation.
