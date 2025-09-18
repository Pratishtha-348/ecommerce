# Copilot Instructions for MyCart

## Project Overview
This is a FastAPI-based authentication and user management service. It uses SQLAlchemy for ORM, PostgreSQL for persistence, and JWT for authentication. The main entry point is `app/main.py`.

## Architecture & Data Flow
- **FastAPI app** (`main.py`): Defines endpoints for login, user retrieval, password change, and logout.
- **Models** (`models.py`): Defines `User` and `TokenTable` SQLAlchemy models. Tokens are stored in the database for session management and revocation.
- **Schemas** (`schemas.py`): Pydantic models for request/response validation.
- **Database** (`database.py`): SQLAlchemy engine/session setup. Update `DATABASE_URL` for your environment.
- **Utils** (`utils.py`): Password hashing/verification and JWT token creation helpers.
- **Auth Bearer** (`auth_bearer.py`): Custom FastAPI dependency for JWT validation and extraction.

## Key Patterns & Conventions
- **JWT Authentication**: Access and refresh tokens are generated and stored in `TokenTable`. Use the `JWTBearer` dependency for protected routes.
- **Session Management**: Tokens are tracked in the database. Logout disables tokens by setting `status=False`.
- **Password Security**: Passwords are hashed with bcrypt via Passlib. Never store plain passwords.
- **Error Handling**: Uses FastAPI's `HTTPException` for error responses.
- **Database Access**: Always use SQLAlchemy sessions via `Depends(get_session)`.
- **Token Expiry**: Access tokens expire in 30 minutes, refresh tokens in 7 days.

## Developer Workflows
- **Run the app**:
  ```bash
  uvicorn app.main:app --reload
  ```
- **Database Setup**: Update `DATABASE_URL` in `database.py` to match your local PostgreSQL instance.
- **Dependencies**: Install with `pip install -r requirements.txt`.
- **Testing**: No explicit test files found; add tests in `app/tests/` using pytest and FastAPI's TestClient.
- **Debugging**: Use FastAPI's interactive docs at `/docs` when running locally.

## Integration Points
- **External DB**: PostgreSQL required. Connection string in `database.py`.
- **Password Hashing**: Passlib (bcrypt).
- **JWT**: python-jose and PyJWT used for token creation/validation.

## Project-Specific Notes
- **TokenTable** tracks both access and refresh tokens for each user. Tokens are invalidated on logout or after 1 day.
- **Custom JWTBearer**: Extends FastAPI's HTTPBearer for stricter token validation.
- **Sensitive Keys**: JWT secrets are hardcoded; rotate and secure in production.
- **Naming**: Some typos (e.g., `access_toke` instead of `access_token`) exist in models and should be preserved for compatibility unless refactoring.

## Example: Protecting an Endpoint
```python
@app.get('/getusers')
def getusers(dependencies=Depends(JWTBearer()), session: Session = Depends(get_session)):
    ...
```

## Key Files
- `app/main.py`: Endpoints and app logic
- `app/models.py`: SQLAlchemy models
- `app/schemas.py`: Pydantic schemas
- `app/database.py`: DB setup
- `app/utils.py`: Auth helpers
- `app/auth_bearer.py`: JWT dependency

---

If any section is unclear or missing, please provide feedback to improve these instructions.