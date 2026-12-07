# Repository Instructions

## Project overview

This is a small Python FastAPI learning project on Windows/Python 3.14. It is not a package with a manifest or test suite. Treat this repository as a set of intentionally simple API examples rather than a production application.

- `main.py` contains the SQLite-backed product API.
- `main_Swagger_UI.py` contains FastAPI/Pydantic and HTTP method examples, including query parameters, path parameters, nested models, forms, and CRUD demonstrations.
- `database.py` configures the shared SQLAlchemy SQLite engine and session factory.
- `product/models.py` contains SQLAlchemy ORM models.
- `product/schemas.py` contains Pydantic request/response models.
- `products.db` is the local SQLite database. Avoid destructive database changes unless explicitly requested.

## Development environment

- Use the repository virtual environment at `.venv\Scripts\python.exe`.
- Do not edit or install dependencies into `.venv\Lib\site-packages`.
- No dependency manifest is currently present. If dependencies must be added persistently, update or create an appropriate Python dependency file instead of relying only on an installed package.
- The project currently uses FastAPI, Pydantic, Uvicorn/FastAPI CLI, and SQLAlchemy.
- Start the main app with `fastapi dev main.py` from the repository root, or run `.venv\Scripts\python.exe -m uvicorn main:app --reload`.
- Open `/docs` for Swagger UI and `/redoc` for ReDoc.

## Code conventions

- Keep the code small and beginner-friendly; preserve the existing educational style unless the task explicitly calls for refactoring.
- Use FastAPI route decorators and Pydantic `BaseModel` classes for request and response schemas.
- Use `Session = Depends(get_db)` for database access and yield a database session in `get_db()`.
- Keep SQLAlchemy models in `product/models.py`, Pydantic schemas in `product/schemas.py`, and database setup in `database.py`.
- Keep database table creation tied to model metadata and the configured engine.
- Add SQLAlchemy changes with `db.add()`, flush/commit explicitly, and refresh an object when the returned representation depends on generated values.
- Return appropriate HTTP errors using `HTTPException` and meaningful status codes for missing or invalid resources.
- Preserve import paths such as `product.models`, `product.schemas`, and `database`; do not introduce package-relative imports that break direct `uvicorn main:app`/`fastapi dev main.py` execution.
- Use 4-space indentation and snake_case names for Python variables and functions.
- Match existing Pydantic validation patterns: put constraints in `Field(...)` and keep IDs and query/path parameters type-annotated.

## Change boundaries

- Do not remove or rewrite the examples in `main_Swagger_UI.py` while changing `main.py`; they are separate demonstrations.
- Do not overwrite `products.db` or add generated database artifacts from routine edits.
- Do not change the SQLite URL in `database.py` unless the task specifically requires database configuration.
- Do not add authentication, migrations, repository layers, or major architecture changes without a request for them.
- Do not add dependencies just to implement functionality available in FastAPI, Pydantic, or SQLAlchemy.
- Keep documentation text and comments accurate when behavior changes.

## Validation

- Before considering a change complete, compile the modified Python files with the virtual environment:
  `.venv\Scripts\python.exe -m compileall main.py database.py product main_Swagger_UI.py`
- If an app entry point changed, start it with FastAPI/Uvicorn and verify the root and relevant endpoint through `/docs` or an HTTP client.
- For database changes, verify the configured SQLite database is usable and test commit/refresh behavior through the API.
- Use `TestClient` with focused tests if tests are introduced; add dependencies such as pytest/httpx only after updating the dependency manifest.
- If no automated test exists, report the manual or compile validation performed rather than claiming tests passed.
