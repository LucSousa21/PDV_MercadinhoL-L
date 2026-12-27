from sqlalchemy import (
    Boolean,
    Column,
    Integer,
    Numeric,
    String
)
from sqlalchemy.orm import relationship
from src.model.base import Base

class Produto(Base):
    __tablename__ = "produtos"

    id = Column(Integer, primary_key=True)
    nome = Column(String(100), nullable=False)
    cd_barras = Column(String(20), unique=True, nullable=False)
    preco = Column(Numeric(10, 2), nullable=False)
    estoque = Column(Integer, nullable=False, default=0)
    ativo = Column(Boolean, nullable=False, default=True)

    itens_venda = relationship("ItemVenda", back_populates="produto")
    """ movimentacoes = relationship(
        "MovimentacaoEstoque",
        back_populates="produto"
    ) """