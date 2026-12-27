from sqlalchemy import (Column, ForeignKey, Integer, Numeric)
from sqlalchemy.orm import relationship

from sqlalchemy.ext.associationproxy import association_proxy

from src.model.base import Base

class ItemVenda(Base):
    __tablename__ = "itens_venda"

    id = Column(Integer, primary_key=True)

    venda_id = Column(
        Integer,
        ForeignKey("vendas.id"),
        nullable=False,
    )

    produto_id = Column(
        Integer,
        ForeignKey("produtos.id"),
        nullable=False,
    )

    quantidade = Column(Integer, nullable=False)
    preco_unitario = Column(Numeric(10, 2), nullable=False)
    subtotal = Column(Numeric(10, 2), nullable=False)

    venda = relationship("Venda", back_populates="itens")
    produto = relationship("Produto", back_populates="itens_venda")

    nome = association_proxy("produto", "nome")