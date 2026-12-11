"""Parte B — Inserção e consulta com o ORM SQLAlchemy (log de SQL ligado).

1. Insere 1 autor e 1 livro como objetos vinculados (sem escrever SQL nem tratar ids).
2. Consulta livros + autor com Eager Loading (joinedload) -> 1 única consulta.
3. Consulta autores + livros (coleção 1:N) com selectinload -> 2 consultas fixas.
"""
from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload, selectinload

from models import Autor, Livro, criar_engine


def separador(titulo):
    print(f"\n{'=' * 20} {titulo} {'=' * 20}", flush=True)


def inserir_objetos_vinculados(session):
    autor = Autor(nome="Luís da Câmara Cascudo", nacionalidade="Brasileira")
    # Vincula pelo objeto: o ORM descobre a ordem dos INSERTs e preenche autor_id.
    autor.livros.append(Livro(titulo="Dicionário do Folclore Brasileiro", ano=1954))
    session.add(autor)
    session.flush()  # envia os INSERTs e recupera os ids gerados
    return autor


def listar_livros_com_autor(session):
    # joinedload: traz o autor no mesmo SELECT (INNER JOIN, pois autor_id é NOT NULL).
    stmt = (
        select(Livro)
        .options(joinedload(Livro.autor, innerjoin=True))
        .order_by(Livro.id)
    )
    return session.scalars(stmt).all()


def listar_autores_com_livros(session):
    # selectinload: 1 SELECT para autores + 1 SELECT ... WHERE autor_id IN (...)
    stmt = select(Autor).options(selectinload(Autor.livros)).order_by(Autor.id)
    return session.scalars(stmt).all()


def main():
    engine = criar_engine(echo=True)

    separador("INSERÇÃO (Unit of Work)")
    with Session(engine) as session, session.begin():
        autor = inserir_objetos_vinculados(session)
        livro = autor.livros[0]
        print(f"Inserido: autor id={autor.id}, livro id={livro.id}", flush=True)
    # session.begin() faz COMMIT ao sair do bloco (ou ROLLBACK em caso de erro)

    separador("CONSULTA 1: livros + autor (joinedload)")
    with Session(engine) as session:
        livros = listar_livros_com_autor(session)
        print(f"\n{'ID':>3} | {'Título':<34} | {'Ano':>4} | Autor")
        print("-" * 70)
        for l in livros:  # livro.autor já está carregado: nenhuma consulta extra
            print(f"{l.id:>3} | {l.titulo:<34} | {l.ano:>4} | {l.autor.nome}")

    separador("CONSULTA 2: autores + livros (selectinload)")
    with Session(engine) as session:
        autores = listar_autores_com_livros(session)
        print()
        for a in autores:
            titulos = ", ".join(l.titulo for l in a.livros) or "-"
            print(f"{a.nome} ({len(a.livros)}): {titulos}")


if __name__ == "__main__":
    main()
