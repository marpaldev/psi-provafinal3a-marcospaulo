from typing import List

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base


class Usuario(Base):
    __tablename__ = "usuarios"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    nome: Mapped[str] = mapped_column(String(80))
    email: Mapped[str] = mapped_column(String(120), unique=True)
    senha_hash: Mapped[str] = mapped_column(String(255))

    # TODO R2: declare aqui a coleção de livros do usuário com relationship.
    livros: Mapped[list["Livro"]] = relationship(back_populates="usuario")

class Livro(Base):
    __tablename__ = "livros"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    titulo: Mapped[str] = mapped_column(String(120))
    autor: Mapped[str] = mapped_column(String(120))
    usuario_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id"))

    # TODO R2: declare aqui o usuário dono do livro com relationship.
    usuario: Mapped["Usuario"] = relationship(back_populates="livros")