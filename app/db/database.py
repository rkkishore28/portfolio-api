import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError(
        "DATABASE_URL is not set — make sure your .env file exists "
        "in the project root and contains DATABASE_URL=..."
    )


def _get_connect_args(url: str) -> dict:
    if url.startswith("mysql+pymysql"):
        return {"ssl": {"fake_flag_to_enable_tls": True}}
    elif url.startswith("mysql+mysqldb") or url.startswith("mysql://"):
        return {"ssl": {"ssl_mode": "REQUIRED"}}
    return {}


def _ensure_database_exists(url: str) -> None:
    """Connect at server level (no DB) and CREATE DATABASE IF NOT EXISTS."""
    base_url, db_name = url.rsplit("/", 1)
    connect_args = _get_connect_args(url)

    temp_engine = create_engine(base_url, connect_args=connect_args)
    try:
        with temp_engine.connect() as conn:
            conn.execute(text(f"CREATE DATABASE IF NOT EXISTS `{db_name}`"))
        print(f"✅ Database `{db_name}` is ready.")
    finally:
        temp_engine.dispose()


# Auto-create the database if it doesn't exist (MySQL only)
if DATABASE_URL.startswith("mysql"):
    _ensure_database_exists(DATABASE_URL)

connect_args = _get_connect_args(DATABASE_URL)
if DATABASE_URL.startswith("sqlite"):
    connect_args["check_same_thread"] = False
engine = create_engine(DATABASE_URL, connect_args=connect_args)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    """Create all tables and seed initial data if empty."""
    from app.models import portfolio_models  # noqa: F401 – registers models
    Base.metadata.create_all(bind=engine)

    from app.db.seed import seed_data
    seed_data()