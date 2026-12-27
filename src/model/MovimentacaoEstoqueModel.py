""" class MovimentacaoEstoque(Base):
    __tablename__ = "movimentacoes_estoque"

    id = Column(Integer, primary_key=True)

    produto_id = Column(
        Integer,
        ForeignKey("produtos.id"),
        nullable=False,
    )

    quantidade = Column(Integer, nullable=False)

    # E = Entrada | S = Saída
    tipo = Column(String(1), nullable=False)

    data = Column(DateTime, nullable=False, default=datetime.utcnow)

    produto = relationship(
        "Produto",
        back_populates="movimentacoes",
    ) """