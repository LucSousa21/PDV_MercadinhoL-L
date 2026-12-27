from src.service.impressao_cupom import ImpressaoCupom


class ImpressaoService:

    def __init__(self, impressora=None, largura_papel=58):
        self.impressora = impressora
        self.largura_papel = largura_papel

        self.cupom = ImpressaoCupom(
            impressora=impressora,
            largura_papel=largura_papel
        )

    def configurar_impressora(self, impressora):
        """Define o nome da impressora instalada no Windows."""

        self.impressora = impressora
        self.cupom.impressora = impressora

    def imprimir_venda(
        self,
        venda,
        pagamentos,
        valor_recebido,
        troco
    ):
        try:
            conteudo = self.cupom.imprimir(
                venda=venda,
                pagamentos=pagamentos,
                valor_recebido=valor_recebido,
                troco=troco
            )

            resultado = self.imprimir_texto(conteudo)

            if not resultado["sucesso"]:
                return resultado

            return {
                "sucesso": True,
                "mensagem": "Cupom enviado para a fila de impressão.",
                "conteudo": conteudo
            }

        except Exception as erro:
            return {
                "sucesso": False,
                "mensagem": str(erro),
                "conteudo": None
            }

    def imprimir_texto(self, conteudo):
        """Envia um texto para a impressora térmica."""

        try:
            import win32print

            if not isinstance(conteudo, str):
                raise TypeError("O conteúdo precisa ser um texto.")

            if not conteudo.strip():
                raise ValueError("Não existe conteúdo para impressão.")

            if self.impressora:
                nome_impressora = self.impressora
            else:
                nome_impressora = win32print.GetDefaultPrinter()

            handle = win32print.OpenPrinter(nome_impressora)

            try:
                dados = conteudo.encode("cp850", errors="replace")
                dados += b"\n\n\n"

                win32print.StartDocPrinter(
                    handle,
                    1,
                    ("PDV Mercadinho", None, "RAW")
                )

                try:
                    win32print.StartPagePrinter(handle)
                    win32print.WritePrinter(handle, dados)
                    win32print.EndPagePrinter(handle)
                    win32print.EndDocPrinter(handle)

                except Exception:
                    win32print.AbortPrinter(handle)
                    raise

            finally:
                win32print.ClosePrinter(handle)

            return {
                "sucesso": True,
                "mensagem": "Texto enviado para a fila de impressão.",
                "conteudo": conteudo
            }

        except Exception as erro:
            return {
                "sucesso": False,
                "mensagem": str(erro),
                "conteudo": None
            }