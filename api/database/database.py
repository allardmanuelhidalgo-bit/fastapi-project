from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String, DateTime
import os

# Construir URL con client_encoding en la URL
base_url = os.getenv(
    "DATABASEURL",
    "postgresql://postgres:Admin123@localhost:5432/conversiones"
)

# Agregar parámetro de encoding a la URL
if "?" in base_url:
    DATABASE_URL = base_url + "&client_encoding=latin1"
else:
    DATABASE_URL = base_url + "?client_encoding=latin1"

# Crear engine con configuración de encoding
engine = create_engine(
    DATABASE_URL, 
    echo=True,
    encoding='latin1'
)
metadata = MetaData()

ct = Table(
    "conversiones",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("temperatura_original", Integer),
    Column("resultado", Integer),
    Column("tipo", String),
    Column("created_at", DateTime),
)
