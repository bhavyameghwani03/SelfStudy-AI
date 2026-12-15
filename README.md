<<<<<<< HEAD
# SelfStudy AI

A personal career-preparation workspace for AI/ML Engineer and Software Developer paths.

## Week 1 workflow

Open the local workspace with the owner token, edit your profile, and review synthetic evidence. Accepted items appear under their canonical skill with the source title, excerpt, category, and observation date. Rejected items leave the queue and remain recorded. A repeated fixture seed preserves previous decisions. Evidence acceptance records provenance and review status without assigning proficiency.

The React app sends requests to FastAPI through the Vite development proxy. SQLAlchemy stores profile, skill, and evidence records. Alembic creates the schema and the single owner profile. Both career paths are fixed for this slice and returned by the profile API.

## Run locally

Use Python 3.11+, Node.js 22+, and Docker Compose. You can also point the backend at an existing PostgreSQL database that you own. The PowerShell commands below run from the repository root.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt

$env:SELFSTUDY_DB_PASSWORD = python -c "import secrets; print(secrets.token_hex(24))"
$env:SELFSTUDY_OWNER_TOKEN = python -c "import secrets; print(secrets.token_urlsafe(32))"
$env:SELFSTUDY_DATABASE_URL = "postgresql+psycopg://selfstudy:$($env:SELFSTUDY_DB_PASSWORD)@127.0.0.1:5432/selfstudy"
docker compose up -d db
docker compose exec db pg_isready -U selfstudy -d selfstudy
.\.venv\Scripts\python.exe -m alembic upgrade head
.\.venv\Scripts\python.exe -m backend.fixtures
.\.venv\Scripts\python.exe -m uvicorn backend.main:create_app --factory --host 127.0.0.1
```

Wait for PostgreSQL to report that it is accepting connections before running the migration. Keep the database password in a local password manager and reuse it when restarting an existing Compose volume. Compose uses the password to initialize a fresh volume.

In another terminal:

```powershell
cd frontend
npm.cmd ci
npm.cmd run dev
```

Open the loopback address printed by Vite and enter the value of `SELFSTUDY_OWNER_TOKEN` from your backend environment. To retrieve it in the backend terminal, run `Get-Item Env:SELFSTUDY_OWNER_TOKEN` before starting Uvicorn. The browser holds the token in memory until the page is closed or reloaded. Bind both development servers to loopback. The local setup has no hosted sign-in or production TLS configuration.

For a local demo when PostgreSQL is unavailable, set `SELFSTUDY_DATABASE_URL` to `sqlite:///./tmp/selfstudy-demo.db` and create the `tmp` directory before running the migration and seed commands. Use synthetic data in that demo.

## Verify

```powershell
.\.venv\Scripts\python.exe -m pytest
cd frontend
npm.cmd run build
```

The API integration tests apply the real Alembic migration to a temporary SQLite database. They exercise owner authorization, profile edits and validation, both career paths, fixture reseeding, evidence provenance, and accepting or rejecting review candidates. PostgreSQL smoke testing is a separate check using the local run commands above.

See [the original PRD](requirement.md) and [development progress](PROGRESS.md).

## Import one GitHub repository

Set `SELFSTUDY_GITHUB_REPOSITORY` to the authorized `owner/repository` in the backend environment and restart FastAPI. Public repositories can use GitHub's unauthenticated read API. For a private repository, provision `SELFSTUDY_GITHUB_TOKEN` in the backend environment with access to that repository and read-only metadata permissions. The browser uses the existing owner token and never receives the GitHub token.

Open the workspace and select **Refresh repository**. It reads repository metadata and GitHub's language breakdown. The import currently maps Python, Java, JavaScript, TypeScript, and SQL to candidate evidence. Refreshing creates candidates for newly observed supported languages and retains the first observation and existing review decisions for previously imported languages.

The career gaps panel shows one curated starter requirement per career path. Accepting evidence can move a skill from **Evidence needed** to **Assessment needed**. The requirements are versioned learning targets with technical references. Full role research, proficiency scoring, and interactive GitHub OAuth are later work.
=======
# selfstudy.ai_test
>>>>>>> 60dde076e7e10b706804c744275a9758fa5acd7f
