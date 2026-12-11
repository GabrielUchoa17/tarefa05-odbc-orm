"""Demonstração do problema N+1: conta quantos SELECTs o ORM envia ao banco.

- Lazy loading (padrão): 1 SELECT de livros + 1 SELECT por autor distinto acessado.
- Eager loading (joinedload): 1 único SELECT com JOIN.
"""
from sqlalchemy import event, select
from sqlalchemy.orm import Session, joinedload

from models import Livro, criar_engine

engine = criar_engine(echo=False)
consultas: list[str] = []


@event.listens_for(engine, "before_cursor_execute")
def registrar(conn, cursor, statement, parameters, context, executemany):
    if statement.lstrip().upper().startswith("SELECT"):
        consultas.append(" ".join(statement.split()))


def percorrer(stmt, rotulo):
    consultas.clear()
    with Session(engine) as session:  # sessão nova: identity map vazio
        livros = session.scalars(stmt).all()
        for livro in livros:
            _ = livro.autor.nome  # acesso que dispara (ou não) consultas extras
    print(f"{rotulo}: {len(livros)} livros -> {len(consultas)} SELECT(s)")
    for i, sql in enumerate(consultas, 1):
        print(f"   {i}. {sql[:110]}{'...' if len(sql) > 110 else ''}")


if __name__ == "__main__":
    percorrer(select(Livro).order_by(Livro.id), "Lazy loading (N+1)")
    print()
    percorrer(
        select(Livro).options(joinedload(Livro.autor, innerjoin=True)).order_by(Livro.id),
        "Eager loading (joinedload)",
    )
