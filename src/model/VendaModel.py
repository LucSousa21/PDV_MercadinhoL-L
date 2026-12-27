from datetime import datetime
from decimal import Decimal
from sqlalchemy import (
    Column,
    DateTime,
    ForeignKey,
    Integer,
    Numeric,
)
from sqlalchemy.orm import relationship
from src.model.base import Base

class Venda(Base):
    __tablename__ = "vendas"

    id = Column(Integer, primary_key=True)
    valor_total = Column(Numeric(10, 2), nullable=False, default=Decimal("0.00"))
    data = Column(DateTime, nullable=False, default=datetime.utcnow)

    # Cliente é opcional
    cliente_id = Column(
        Integer,
        ForeignKey("clientes.id"),
        nullable=True,
    )

    cliente = relationship("Cliente", back_populates="vendas")
    itens = relationship(
        "ItemVenda",
        back_populates="venda",
        cascade="all, delete-orphan",
    )