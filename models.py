"""Parte B — Mapeamento declarativo (SQLAlchemy 2.x) das entidades Autor e Livro.

Relacionamento 1:N:
    Autor.livros -> lista de Livro   (lado "um")
    Livro.autor  -> Autor            (lado "N", dono da chave estrangeira)
"""
from sqlalchemy import ForeignKey, String, URL, create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

import config


class Base(DeclarativeBase):
    pass


class Autor(Base):
    __tablename__ = "autores"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    nome: Mapped[str] = mapped_column(String(120))
    nacionalidade: Mapped[str | None] = mapped_column(String(80))

    livros: Mapped[list["Livro"]] = relationship(
        back_populates="autor",
        cascade="all, delete-orphan",
        passive_deletes=True,  # deixa o ON DELETE CASCADE para o banco
    )

    def __repr__(self) -> str:
        return f"Autor(id={self.id!r}, nome={self.nome!r})"


class Livro(Base):
    __tablename__ = "livros"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    titulo: Mapped[str] = mapped_column(String(180))
    ano: Mapped[int]
    autor_id: Mapped[int] = mapped_column(
        ForeignKey("autores.id", name="fk_livros_autores", ondelete="CASCADE")
    )

    autor: Mapped[Autor] = relationship(back_populates="livros")

    def __repr__(self) -> str:
        return f"Livro(id={self.id!r}, titulo={self.titulo!r}, ano={self.ano!r})"


def criar_engine(echo: bool = True):
    """Engine sobre o mesmo driver DB-API da Parte A (mysql-connector-python).

    echo=True liga o log de todo SQL que o ORM envia ao banco.
    """
    url = URL.create(
        "mysql+mysqlconnector",
        username=config.DB_USER,
        password=config.DB_PASSWORD,
        host=config.DB_HOST,
        port=config.DB_PORT,
        database=config.DB_NAME,
        query={"charset": "utf8mb4", "collation": "utf8mb4_unicode_ci"},
    )
    return create_engine(url, echo=echo)
