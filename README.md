# FastAPI + HTMX + Tailwind + Postgres Template

This is a project template for building web applications using FastAPI (Backend), HTMX (Frontend interactions), Tailwind CSS (Styling), and PostgreSQL (Database). It includes a basic user authentication system (Register, Login, Logout) and a protected dashboard page.

## Prerequisites

- Python 3.12+
- `uv` (Python package manager)
- PostgreSQL database

## Creating a Local Database (PostgreSQL 17)

If you have PostgreSQL 17 installed locally, you can create a new database for this project using the command line:

1.  **Open your terminal.**
2.  **Log in to the default `postgres` user:**
    ```bash
    psql postgres
    ```
    *Or if you need to specify a user:* `psql -U postgres`
3.  **Create the database:**
    ```sql
    CREATE DATABASE app_db;
    ```
4.  **Create a dedicated user (optional but recommended):**
    ```sql
    CREATE USER app_user WITH ENCRYPTED PASSWORD 'secure_password';
    GRANT ALL PRIVILEGES ON DATABASE app_db TO app_user;
    \c app_db
    GRANT ALL ON SCHEMA public TO app_user;
    ```
5.  **Exit psql:**
    ```sql
    \q
    ```

Update your `.env` file with these credentials:
```bash
DATABASE_URL=postgresql://app_user:secure_password@localhost:5432/app_db
```

## Setup

1.  **Clone the repository** (if applicable) or navigate to the project directory.

2.  **Install dependencies**:
    ```bash
    uv sync
    ```

3.  **Environment Variables**:
    Create a `.env` file in the root directory and add your PostgreSQL connection string:
    ```bash
    DATABASE_URL=postgresql://user:password@localhost:5432/dbname
    ```
    Replace `user`, `password`, `localhost`, `5432`, and `dbname` with your actual PostgreSQL credentials.

4.  **Database Migrations**:
    Initialize the database tables using Alembic:
    ```bash
    uv run alembic upgrade head
    ```
    *Note: The application also attempts to create tables on startup if they don't exist, but using Alembic is recommended for production.*

5.  **Run the Application**:
    Start the development server:
    ```bash
    uv run uvicorn app.main:app --reload
    ```

6.  **Access the App**:
    Open your browser and navigate to `http://localhost:8000`. You will be redirected to the login page.

## Features

-   **FastAPI**: High-performance backend framework.
-   **SQLModel**: Modern ORM for interacting with the database.
-   **Alembic**: Database migration tool.
-   **Jinja2**: Server-side templating.
-   **HTMX**: For dynamic interactions without writing custom JavaScript.
-   **Tailwind CSS**: Utility-first CSS framework (via CDN).
-   **Authentication**: Secure password hashing with Bcrypt and session management via cookies.
-   **Protected Routes**: Example dashboard accessible only to logged-in users.

## Project Structure

-   `app/main.py`: Application entry point.
-   `app/database.py`: Database connection and session management.
-   `app/models.py`: SQLModel database models.
-   `app/routers/`: API route handlers (Auth, Dashboard).
-   `app/templates/`: Jinja2 HTML templates.
-   `alembic/`: Database migration scripts.
-   `pyproject.toml`: Project dependencies managed by `uv`.
