import os
from dataclasses import dataclass


@dataclass
class Settings:
    database_url: str = os.getenv("DATABASE_URL", "postgresql+psycopg2://postgres:anviam@localhost:5432/mycart")
    jwt_secret_key: str = os.getenv("JWT_SECRET_KEY", "narscbjim@$@&^@&%^&RFghgjvbdsha")
    jwt_refresh_secret_key: str = os.getenv("JWT_REFRESH_SECRET_KEY", "13ugfdfgh@#$%^@&jkl45678902")
    access_token_exp_minutes: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30"))
    refresh_token_exp_minutes: int = int(os.getenv("REFRESH_TOKEN_EXPIRE_MINUTES", str(60 * 24 * 7)))
    algorithm: str = os.getenv("JWT_ALGORITHM", "HS256")
    password_reset_url: str = os.getenv("PASSWORD_RESET_URL", "https://example.com/password-reset/confirm")
    create_tables: int = int(os.getenv("CREATE_TABLES", "0"))
    smtp_host: str | None = os.getenv("SMTP_HOST")
    smtp_port: int = int(os.getenv("SMTP_PORT", "587"))
    smtp_user: str | None = os.getenv("SMTP_USER")
    smtp_pass: str | None = os.getenv("SMTP_PASS")
    smtp_from: str | None = os.getenv("SMTP_FROM")


settings = Settings()