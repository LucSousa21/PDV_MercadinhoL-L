from sqlalchemy import (Column, Integer, String)
from sqlalchemy.orm import relationship
from src.model.base import Base

class Cliente(Base):
    __tablename__ = "clientes"

    id = Column(Integer, primary_key=True)
    nome = Column(String(100), nullable=False)
    email = Column(String(100), unique=True)
    telefone = Column(String(20))
    

    vendas = relationship("Venda", back_populates="cliente")