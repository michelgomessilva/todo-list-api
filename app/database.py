"""Database connection, session factory and dependency."""

import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

load_dotenv()

# O engine e a conexao com o banco. Lemos a URL do .env para
# nao expor credenciais no codigo.
engine = create_engine(os.getenv("DATABASE_URL"))

# SessionLocal e a fabrica de sessoes — cada requisicao recebe
# a sua propria sessao que e fechada ao final.
SessionLocal = sessionmaker(bind=engine)


class Base(DeclarativeBase):
    """Base class for all SQLAlchemy ORM models."""


def get_db():
    """FastAPI dependency that provides a database session per request."""
    # O bloco try/finally garante que a sessao e sempre fechada,
    # mesmo que ocorra um erro durante o processamento da requisicao.
    db: Session = SessionLocal()
    try:
        yield db
    finally:
        db.close()
