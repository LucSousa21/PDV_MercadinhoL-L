from sqlalchemy import select

from src.database.criar_banco import SessionLocal
from src.model.PordutoModel import Produto


def consultar_estoque_baixo():
    """
    Retorna produtos ativos com estoque menor ou igual a 5.
    """

    with SessionLocal() as session:

        stmt = (
            select(Produto)
            .where(
                Produto.ativo.is_(True),
                Produto.estoque <= 5,
            )
            .order_by(Produto.estoque.asc())
        )

        produtos = session.scalars(stmt).all()

        return produtos

def impressao_reposicao_estoque():

    largura = 32  # Papel térmico de 58 mm

    with SessionLocal() as session:

        stmt = (
            select(Produto)
            .where(
                Produto.ativo.is_(True),
                Produto.estoque <= 15
            )
            .order_by(Produto.estoque.asc())
        )

        produtos = session.scalars(stmt).all()

    linhas = []

    linhas.append("MERCADINHO L&L".center(largura))
    linhas.append("=" * largura)
    linhas.append("LISTA DE REPOSICAO".center(largura))
    linhas.append("=" * largura)

    if not produtos:
        linhas.append("Nenhum produto para reposicao.")
        return "\n".join(linhas)

    for produto in produtos:

        linhas.append(produto.nome[:largura])

        linhas.append(f"Estoque atual: {produto.estoque}")

        linhas.append("-" * largura)

    linhas.append(f"Total de produtos: {len(produtos)}")
    linhas.append("=" * largura)

    return "\n".join(linhas)