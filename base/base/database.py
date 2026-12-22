import os
from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker


class Base(DeclarativeBase):
    pass


CAMINHO_PADRAO = Path(__file__).with_name("estante.db")
URL_BANCO = os.environ.get("ESTANTE_DB", f"sqlite:///{CAMINHO_PADRAO.as_posix()}")
engine = create_engine(URL_BANCO)
Sessao = sessionmaker(bind=engine, expire_on_commit=False)
