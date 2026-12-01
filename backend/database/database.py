import os

from dotenv import load_dotenv
from sqlalchemy import BigInteger, Identity, create_engine
from sqlalchemy.engine import URL
from sqlalchemy.ext.compiler import compiles
from sqlalchemy.orm import DeclarativeBase, sessionmaker

@compiles(BigInteger, "sqlite")
def compile_bigint_sqlite(type_, compiler, **kw):
    return "INTEGER"

@compiles(Identity, "sqlite")
def compile_identity_sqlite(element, compiler, **kw):
    return ""

load_dotenv()

raw_url = os.environ.get("DATABASE_URL")
if raw_url and raw_url.strip():
    if raw_url.startswith("sqlite"):
        engine = create_engine(
            raw_url,
            connect_args={"check_same_thread": False},
            echo=os.environ.get("SQL_ECHO") == "1",
        )
    else:
        engine = create_engine(
            raw_url,
            pool_pre_ping=True,
            pool_recycle=1800,
            echo=os.environ.get("SQL_ECHO") == "1",
            connect_args={
                "application_name": "salesgenie-api",
                "options": "-c timezone=UTC",
            },
        )
else:
    DB_USER     = os.environ.get("POSTGRES_USER", "salesgenie")
    DB_PASSWORD = os.environ.get("POSTGRES_PASSWORD", "salesgenie_dev")
    DB_NAME     = os.environ.get("POSTGRES_DB", "salesgenie")
    DB_HOST     = os.environ.get("POSTGRES_HOST", "localhost") 
    DB_PORT     = int(os.environ.get("DB_PORT", "5432"))         

    try:
        DATABASE_URL = URL.create(
            drivername="postgresql+psycopg",
            username=DB_USER,
            password=DB_PASSWORD,
            host=DB_HOST,
            port=DB_PORT,
            database=DB_NAME,
        )
        engine = create_engine(
            DATABASE_URL,
            pool_pre_ping=True,
            pool_recycle=1800,
            echo=os.environ.get("SQL_ECHO") == "1",
            connect_args={
                "application_name": "salesgenie-api",
                "options": "-c timezone=UTC",
            },
        )
    except Exception:
        DATABASE_URL = "sqlite:///./salesgenie.db"
        engine = create_engine(
            DATABASE_URL,
            connect_args={"check_same_thread": False},
            echo=os.environ.get("SQL_ECHO") == "1",
        )

SessionLocal = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)


class Base(DeclarativeBase):
    pass


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()