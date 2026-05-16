from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String, DateTime, Numeric
from dotenv import load_dotenv
import os

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    db_user = os.getenv("DB_USER", "postgres")
    db_password = os.getenv("DB_PASSWORD")
    db_host = os.getenv("DB_HOST", "localhost")
    db_port = os.getenv("DB_PORT", "5432")
    db_name = os.getenv("DB_NAME", "conversiones")

    if not db_password:
        raise RuntimeError(
            "Database credentials are not configured. Set DATABASE_URL or DB_PASSWORD in your environment or .env file."
        )

    DATABASE_URL = f"postgresql+pg8000://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}"

engine = create_engine(
    DATABASE_URL,
    echo=True,
)

metadata = MetaData()

ct = Table(
    "conversiones",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("temperatura_original", Numeric(10, 2)),
    Column("resultado", Numeric(10, 2)),
    Column("tipo", String),
    Column("created_at", DateTime),
)