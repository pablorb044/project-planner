
from collections.abc import Generator

from sqlalchemy import URL, create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.config import settings


# Obtener las credenciales de PostgreSQL.
database_url = URL.create(
    drivername="postgresql+psycopg",
    username=settings.postgres_user,
    password=settings.postgres_password,
    host="localhost",
    port=5433,
    database=settings.postgres_db,
)


# Crear la clase base de los modelos.
class Base(DeclarativeBase):
    pass


# Crear el motor de conexión.
engine = create_engine(
    database_url,
    pool_pre_ping=True,
)


# Crear la fábrica de sesiones.
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    expire_on_commit=False,
)


# Proporcionar una sesión por petición.
def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()
