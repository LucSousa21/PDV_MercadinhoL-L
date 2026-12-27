import customtkinter as ctk
from tkinter import messagebox

from decimal import Decimal

from src.schemas.item_vendas import ItemVendaCreate
from src.service.venda_service import finalizar_venda
from src.service.consultar_produto import exibir_produto
from src.views.componentes import LinhaProduto
from src.views.pagamento import JanelaPagamento
from src.views.venda import VendaView
from src.core.updater_service import check_atualizacao
from src.views.janela_atualizacao import perguntar_atualizacao
from src.core.impressora_service import ImpressaoService
from src.views.cadastro_produto import abrir_cadastro
from src.views.estoque_baixo import JanelaEstoqueBaixo
from src.service.estoque_service import impressao_reposicao_estoque

from src.views import layout


class PDV(ctk.CTkFrame):
    """
    Tela principal do caixa.
    """

    def __init__(self, master):
            
        super().__init__(master)
      
        self.venda = VendaView()
        self.quantidade_pendente = 1

        self.fiado = 0
        self.impressao_service = ImpressaoService(
            impressora="POS58 Printer",
            largura_papel=58
        )

        self._criar_interface()
        self._configurar_teclas()
        self.after(2000, self.entry_codigo.focus_set)
        self.after(5000, self._abrir_alerta_estoque)

    # ==========================================================
    # INTERFACE
    # ==========================================================

    def _criar_interface(self):
        self.grid_rowconfigure(2, weight=1)
        self.grid_columnconfigure(0, weight=1)

        self._criar_cabecalho()
        self._criar_area_produto()
        self._criar_lista_itens()
        self._criar_rodape()

    def _criar_cabecalho(self):
        frame = ctk.CTkFrame(self)

        frame.grid(
            row=0,
            column=0,
            padx=15,
            pady=(15, 10),
            sticky="ew",
        )

        frame.grid_columnconfigure(0, weight=1)

        titulo = ctk.CTkLabel(
            frame,
            text="CAIXA",
            font=layout.FONTE_TITULO,
        )

        titulo.grid(
            row=0,
            column=0,
            padx=20,
            pady=(15, 2),
            sticky="w",
        )

        subtitulo = ctk.CTkLabel(
            frame,
            text="PDV Mercadinho L&L",
            font=ctk.CTkFont(size=14),
        )

        subtitulo = ctk.CTkLabel(
            frame,
            text="PDV Mercadinho L&L",
            font=layout.FONTE_SUBTITULO,
        )

    def _criar_area_produto(self):
        frame = ctk.CTkFrame(self)

        frame.grid(
            row=1,
            column=0,
            padx=15,
            pady=5,
            sticky="ew",
        )

        frame.grid_columnconfigure(0, weight=1)

        self.label_status = ctk.CTkLabel(
            frame,
            text="Passe o código de barras ou digite para buscar",
            font=layout.FONTE_NORMAL,
        )

        self.label_status.grid(
            row=0,
            column=0,
            padx=15,
            pady=(12, 5),
            sticky="w",
        )

        self.entry_codigo = ctk.CTkEntry(
            frame,
            placeholder_text="Código de barras ou nome do produto",
            height=layout.ALTURA_ENTRY,
            font=layout.FONTE_NORMAL,
        )

        self.entry_codigo.grid(
            row=1,
            column=0,
            padx=15,
            pady=(0, 12),
            sticky="ew",
        )

        self.entry_codigo.bind(
            "<Return>",
            self._adicionar_produto,
        )

    def _criar_lista_itens(self):
        frame = ctk.CTkFrame(self)

        frame.grid(
            row=2,
            column=0,
            padx=15,
            pady=5,
            sticky="nsew",
        )

        frame.grid_rowconfigure(1, weight=1)
        frame.grid_columnconfigure(0, weight=1)

        cabecalho = ctk.CTkLabel(
            frame,
            text="Itens da venda",
            font=layout.FONTE_SUBTITULO,
        )

        cabecalho.grid(
            row=0,
            column=0,
            padx=15,
            pady=10,
            sticky="w",
        )

        self.lista = ctk.CTkScrollableFrame(frame)

        self.lista.grid(
            row=1,
            column=0,
            padx=10,
            pady=(0, 10),
            sticky="nsew",
        )

    def _criar_rodape(self):
        frame = ctk.CTkFrame(self)

        frame.grid(
            row=3,
            column=0,
            padx=15,
            pady=(5, 15),
            sticky="ew"
        )

        frame.grid_columnconfigure(0, weight=1)

        # ==========================================
        # BOTÕES DE ATALHO
        # ==========================================

        frame_botoes = ctk.CTkFrame(
            frame,
            fg_color="transparent"
        )

        frame_botoes.grid(
            row=0,
            column=0,
            padx=10,
            pady=10,
            sticky="w"
        )

        botoes = [
            ("F2 - BUSCAR", self._f2_buscar,
            layout.COR_BOTAO_PRIMARIO,
            layout.COR_BOTAO_PRIMARIO_HOVER),

            ("F3 - CADASTRAR", self._f3_cadastrar_produto,
            layout.COR_BOTAO_PRIMARIO,
            layout.COR_BOTAO_PRIMARIO_HOVER),

            ("F4 - QUANTIDADE", self._f4_quantidade,
            layout.COR_BOTAO_SECUNDARIO,
            layout.COR_BOTAO_SECUNDARIO_HOVER),

            ("F6 - REMOVER", self._f6_remover,
            layout.COR_BOTAO_AVISO,
            layout.COR_BOTAO_AVISO_HOVER),

            ("F8 - CANCELAR", self._f8_cancelar,
            layout.COR_BOTAO_PERIGO,
            layout.COR_BOTAO_PERIGO_HOVER),

            ("F10 - PAGAR", self._f10_pagamento,
            layout.COR_BOTAO_SUCESSO,
            layout.COR_BOTAO_SUCESSO_HOVER),

            ("F12 - SAIR", self._f12_encerrar,
            layout.COR_BOTAO_SECUNDARIO,
            layout.COR_BOTAO_SECUNDARIO_HOVER),
        ]

        for texto, comando, cor, cor_hover in botoes:

            botao = ctk.CTkButton(
                frame_botoes,
                text=texto,
                font=layout.FONTE_BOTAO,
                height=layout.ALTURA_BOTAO_ATALHO,
                fg_color=cor,
                hover_color=cor_hover,
                text_color=layout.COR_TEXTO_BOTAO,
                command=comando
            )

            botao.pack(
                side="left",
                padx=4
            )

        
        # ==========================================
        # TOTAL DA VENDA
        # ==========================================

        frame_total = ctk.CTkFrame(
            frame,
            fg_color="#E8F5E9",
            corner_radius=12,
            border_width=2,
            border_color="#218838"
        )

        frame_total.grid(
            row=0,
            column=1,
            padx=20,
            pady=10,
            sticky="nsew"
        )

        self.label_total = ctk.CTkLabel(
            frame_total,
            text="TOTAL DA VENDA\nR$ 0,00",
            font=layout.FONTE_DESTAQUE,
            text_color="#176B2B"
        )

        self.label_total.pack(
            padx=30,
            pady=18
        )

        # ==========================================
        # AVISO DE FIADO
        # ==========================================

        self.label_fiado = ctk.CTkLabel(
            frame,
            text="",
            font=layout.FONTE_NORMAL,
            text_color=layout.COR_BOTAO_AVISO
        )

        self.label_fiado.grid(
            row=1,
            column=0,
            padx=15,
            pady=(0, 5),
            sticky="w"
        )

        # ==========================================
        # DIREITOS AUTORAIS
        # ==========================================

        direitos = ctk.CTkLabel(
            frame,
            text="© 2026 Lucas Carvalho | Todos os direitos reservados.",
            font=ctk.CTkFont(size=11),
            text_color="#A0A0A0"
        )

        direitos.grid(
            row=2,
            column=0,
            columnspan=2,
            padx=20,
            pady=(0, 5),
            sticky="ew"
        )

    # ==========================================================
    # TECLADO
    # ==========================================================

    def _configurar_teclas(self):
        janela = self.winfo_toplevel()

        janela.bind(
            "<F1>",
            self._f1_imprimir_reposicao,
        )

        janela.bind(
            "<F2>",
            self._f2_buscar,
        )
        janela.bind(
            "<F3>",
            self._f3_cadastrar_produto,
        )
        janela.bind(
            "<F4>",
            self._f4_quantidade,
        )
        janela.bind(
            "<F5>",
            self._fiado_f5,
        )

        janela.bind(
            "<F6>",
            self._f6_remover,
        )

        janela.bind(
            "<F8>",
            self._f8_cancelar,
        )

        janela.bind(
            "<F10>",
            self._f10_pagamento,
        )

        janela.bind(
            "<F12>",
            self._f12_encerrar
        )

        janela.bind(
            "<Escape>",
            self._escape,
        )

    def _f1_imprimir_reposicao(self, event=None):

        confirmar = ctk.CTkInputDialog(
            text="Digite o código de impressão:",
            title="Reposição de estoque",
        )

        resposta = confirmar.get_input()

        if resposta is None:
            return

        if resposta.strip() != "278":
            return

        conteudo = impressao_reposicao_estoque()

        resultado = self.impressao_service.imprimir_texto(conteudo)

        if resultado["sucesso"]:
            messagebox.showinfo(
                "Reposição de estoque",
                "Lista de reposição preparada com sucesso!"
            )
            self.label_status.configure(
                text="Lista de reposição preparada com sucesso."
            )
        else:
            messagebox.showerror(
                "Erro na impressão",
                resultado["mensagem"]
            )
            
        

    def _f2_buscar(self, event=None):
        self.entry_codigo.focus_set()

        self.entry_codigo.select_range(
            0,
            "end",
        )

        self.label_status.configure(
            text="Digite o código de barras ou nome do produto"
        )

    def _f3_cadastrar_produto(self, event=None):

        janela = abrir_cadastro(self.winfo_toplevel())

        self.winfo_toplevel().wait_window(janela)

        self.entry_codigo.focus_set()

    # ==========================================================
    # PRODUTOS
    # ==========================================================

    def _adicionar_produto(self, event=None):

        codigo = self.entry_codigo.get().strip()

        if not codigo:
            return

        produto = exibir_produto(codigo)

        if produto is None:
            self.label_status.configure(
                text="Produto não encontrado."
            )

            self.entry_codigo.select_range(
                0,
                "end",
            )

            return

        if produto.estoque <= 0:
            self.label_status.configure(
                text=f"Produto sem estoque: {produto.nome}"
            )

            self.entry_codigo.select_range(
                0,
                "end",
            )

            return

        quantidade = self.quantidade_pendente

        if produto.estoque < quantidade:
            self.label_status.configure(
                text=(
                    f"Estoque insuficiente. "
                    f"Disponível: {produto.estoque}"
                )
            )

            self.quantidade_pendente = 1

            self.entry_codigo.select_range(
                0,
                "end",
            )

            return

        self.venda.adicionar_item(
            produto_id=produto.id,
            nome=produto.nome,
            codigo_barras=produto.cd_barras,
            preco=Decimal(str(produto.preco)),
            quantidade=quantidade,
        )

        self.quantidade_pendente = 1

        self._atualizar_lista()

        self.entry_codigo.delete(
            0,
            "end",
        )

        self.entry_codigo.focus_set()

        self.label_status.configure(
            text="Passe o próximo produto"
        )

    # ==========================================================
    # LISTA
    # ==========================================================

    def _atualizar_lista(self):

        for widget in self.lista.winfo_children():
            widget.destroy()

        for indice, item in enumerate(self.venda.itens):

            LinhaProduto(
                master=self.lista,
                numero=indice + 1,
                nome=item.nome,
                quantidade=item.quantidade,
                preco=item.preco,
                subtotal=item.subtotal,
            ).pack(
                fill="x",
                padx=5,
                pady=3,
            )

        self._atualizar_total()

        self.after(
            50,
            self._rolar_para_baixo,
        )

    def _rolar_para_baixo(self):

        try:
            self.lista._parent_canvas.yview_moveto(1.0)

        except Exception:
            pass

    # ==========================================================
    # TOTAL
    # ==========================================================
    def _atualizar_total(self):

        if self.fiado == 1:

            total = self.calcular_total_fiado()

            self.label_fiado.configure(
                text="VENDA A PRAZO - TAXA DE 5%"
            )

        else:

            total = self.venda.total

            self.label_fiado.configure(
                text=""
            )

        self.label_total.configure(
            text=f"TOTAL: R$ {total:.2f}".replace(".", ",")
        )


    # ==========================================================
    # QUANTIDADE
    # ==========================================================

    def _f4_quantidade(self, event=None):

        janela = ctk.CTkInputDialog(
            text="Digite a quantidade:",
            title="Quantidade",
        )

        valor = janela.get_input()

        if valor is None:
            return

        try:
            quantidade = int(valor)

        except ValueError:
            self.label_status.configure(
                text="Quantidade inválida."
            )
            return

        if quantidade <= 0:
            self.label_status.configure(
                text="A quantidade deve ser maior que zero."
            )
            return

        self.quantidade_pendente = quantidade

        self.label_status.configure(
            text=f"Próximo produto: quantidade {quantidade}"
        )

        self.entry_codigo.focus_set()

    # ==========================================================
    # REMOVER ITEM
    # ==========================================================

    def _f6_remover(self, event=None):

        if self.venda.esta_vazia():

            self.label_status.configure(
                text="Não há produtos para remover."
            )

            return

        janela = ctk.CTkInputDialog(
            text="Digite o número do item para remover:",
            title="Remover item",
        )

        valor = janela.get_input()

        if valor is None:
            return

        try:
            indice = int(valor) - 1

        except ValueError:
            self.label_status.configure(
                text="Número de item inválido."
            )

            return

        try:
            self.venda.remover_item(indice)

        except IndexError:
            self.label_status.configure(
                text="Item não encontrado."
            )

            return

        self._atualizar_lista()

        self.label_status.configure(
            text="Item removido."
        )

        self.entry_codigo.focus_set()

    # ==========================================================
    # CANCELAR VENDA
    # ==========================================================

    def _f8_cancelar(self, event=None):

        if self.venda.esta_vazia():

            self.label_status.configure(
                text="Não há venda para cancelar."
            )

            return

        confirmar = ctk.CTkInputDialog(
            text="Digite o código de cancelamento:",
            title="Cancelar venda",
        )

        resposta = confirmar.get_input()

        if resposta is None:
            return

        if resposta.strip().upper() != "278":
            return

        self.limpar_venda()
        self.label_status.configure(
            text="Venda cancelada. Caixa pronto para nova venda."
        )

    # ==========================================================
    # PAGAMENTO
    # ==========================================================

    def _f10_pagamento(self, event=None):

        if self.venda.esta_vazia():

            self.label_status.configure(
                text="Adicione pelo menos um produto."
            )

            return

        if self.fiado == 1:
            self._pagamento_confirmado(
                pagamentos=[{"forma": "Fiado",
                             "valor": self.venda.total * Decimal("1.05"),
                             }],
                             valor_recebido=self.venda.total * Decimal("1.05"),
                             troco=Decimal("0.00")
            )

            return

        JanelaPagamento(
            master=self.winfo_toplevel(),
            total=self.venda.total,
            ao_confirmar=self._pagamento_confirmado,
        )

    def _f12_encerrar(self, event=None):
        confirmar = ctk.CTkInputDialog(
            text="Digite o código de encerramento:",
            title="Encerrar sistema",
        )

        resposta = confirmar.get_input()

        if resposta is None:
            return

        if resposta.strip().upper() == "278":
            self.winfo_toplevel().destroy()
    # ==========================================================
    # PAGAMENTO CONFIRMADO
    # ==========================================================

    
    def _pagamento_confirmado(
            self,
            pagamentos,
            valor_recebido,
            troco,
    ):
            
        """
        Registra a venda e prepara a impressão do cupom.
        """

        total_venda = self.venda.total

        itens_venda = []

        for item in self.venda.itens:

            itens_venda.append(
                ItemVendaCreate(
                    produto_id=item.produto_id,
                    quantidade=item.quantidade,
                )
            )

        try:

            venda_registrada = finalizar_venda(
                itens=itens_venda,
            )

        except Exception as erro:

            self.label_status.configure(
                text=f"Erro ao registrar venda: {erro}"
            )

            return
        
        

    # ======================================================
    # PREPARAR CUPOM
    # ======================================================

        resultado_impressao = self.impressao_service.imprimir_venda(
            venda=venda_registrada,
            pagamentos=pagamentos,
            valor_recebido=valor_recebido,
            troco=troco,
        )

        # ======================================================
        # VERIFICAR RESULTADO
        # ======================================================

        if resultado_impressao["sucesso"]:

            print("\n========== CUPOM GERADO ==========\n")
            print(resultado_impressao["conteudo"])
            print("\n==================================\n")

        else:

            print(
                "Não foi possível preparar o cupom:",
                resultado_impressao["mensagem"]
            )

        # ======================================================
        # MOSTRAR RESUMO DO PAGAMENTO
        # ======================================================

        self._mostrar_resumo_pagamento(
            pagamentos=pagamentos,
            total=total_venda,
            valor_recebido=valor_recebido,
            troco=troco,
        )

        # ======================================================
        # LIMPAR VENDA
        # ======================================================

        self.limpar_venda()

        self.label_status.configure(
            text=(
                f"Venda #{venda_registrada.id} concluída. "
                f"Troco: R$ {troco:.2f}"
            ).replace(".", ",")
        )

    def _abrir_alerta_estoque(self):

        JanelaEstoqueBaixo(
            master=self.winfo_toplevel()
        )

        self.entry_codigo.focus_set()


    def _mostrar_resumo_pagamento(
        self,
        pagamentos,
        total,
        valor_recebido,
        troco,
    ):
        """
        Mostra uma janela grande com:

        - Total da venda
        - Cada forma de pagamento
        - Valor recebido
        - Troco
        """

        janela = ctk.CTkToplevel(
            self.winfo_toplevel()
        )

        janela.title(
            "Pagamento confirmado"
        )

        # Janela maior
        janela.geometry(
            "650x650"
        )

        janela.minsize(
            650,
            650,
        )

        janela.resizable(
            False,
            False,
        )

        janela.transient(
            self.winfo_toplevel()
        )

        janela.attributes(
            "-topmost",
            True,
        )

        janela.grab_set()

        # ======================================================
        # TÍTULO
        # ======================================================

        titulo = ctk.CTkLabel(
            janela,
            text="PAGAMENTO CONFIRMADO",
            font=ctk.CTkFont(
                size=32,
                weight="bold",
            ),
        )

        titulo.pack(
            pady=(30, 20),
        )

        # ======================================================
        # TOTAL DA VENDA
        # ======================================================

        label_total_titulo = ctk.CTkLabel(
            janela,
            text="TOTAL DA VENDA",
            font=ctk.CTkFont(
                size=19,
                weight="bold",
            ),
        )

        label_total_titulo.pack(
            pady=(5, 0),
        )

        label_total = ctk.CTkLabel(
            janela,
            text=f"R$ {total:.2f}".replace(".", ","),
            font=ctk.CTkFont(
                size=38,
                weight="bold",
            ),
        )

        label_total.pack(
            pady=(0, 20),
        )

        # ======================================================
        # FORMAS DE PAGAMENTO
        # ======================================================

        titulo_formas = ctk.CTkLabel(
            janela,
            text="FORMA(S) DE PAGAMENTO",
            font=ctk.CTkFont(
                size=20,
                weight="bold",
            ),
        )

        titulo_formas.pack(
            pady=(5, 10),
        )

        frame_pagamentos = ctk.CTkFrame(
            janela,
            corner_radius=10,
        )

        frame_pagamentos.pack(
            fill="x",
            padx=70,
            pady=5,
        )

        for pagamento in pagamentos:

            forma = pagamento["forma"]
            valor = Decimal(
                str(pagamento["valor"])
            )

            linha = ctk.CTkFrame(
                frame_pagamentos,
                fg_color="transparent",
            )

            linha.pack(
                fill="x",
                padx=20,
                pady=7,
            )

            label_forma = ctk.CTkLabel(
                linha,
                text=forma,
                font=ctk.CTkFont(
                    size=19,
                    weight="bold",
                ),
            )

            label_forma.pack(
                side="left",
            )

            label_valor = ctk.CTkLabel(
                linha,
                text=f"R$ {valor:.2f}".replace(
                    ".",
                    ",",
                ),
                font=ctk.CTkFont(
                    size=19,
                    weight="bold",
                ),
            )

            label_valor.pack(
                side="right",
            )

        # ======================================================
        # SEPARADOR
        # ======================================================

        separador = ctk.CTkFrame(
            janela,
            height=2,
        )

        separador.pack(
            fill="x",
            padx=70,
            pady=15,
        )

        # ======================================================
        # VALOR RECEBIDO
        # ======================================================

        label_recebido = ctk.CTkLabel(
            janela,
            text=(
                f"VALOR RECEBIDO: "
                f"R$ {valor_recebido:.2f}"
            ).replace(
                ".",
                ",",
            ),
            font=ctk.CTkFont(
                size=23,
                weight="bold",
            ),
        )

        label_recebido.pack(
            pady=5,
        )

        # ======================================================
        # TROCO
        # ======================================================

        label_troco = ctk.CTkLabel(
            janela,
            text=(
                f"TROCO: "
                f"R$ {troco:.2f}"
            ).replace(
                ".",
                ",",
            ),
            font=ctk.CTkFont(
                size=30,
                weight="bold",
            ),
        )

        label_troco.pack(
            pady=(5, 20),
        )

        # ======================================================
        # BOTÃO OK
        # ======================================================

        botao = ctk.CTkButton(
            janela,
            text="OK [ENTER]",
            height=55,
            width=240,
            font=ctk.CTkFont(
                size=20,
                weight="bold",
            ),
            command=janela.destroy,
        )

        botao.pack(pady=10)

        janela.bind(
            "<Return>",
            lambda event: janela.destroy()
        )

        janela.lift()
        janela.focus_force()

    # ==========================================================
    # ESC
    # ==========================================================

    def _escape(self, event=None):
        self.entry_codigo.focus_set()

    # ==========================================================
    # LIMPAR VENDA
    # ==========================================================

    def limpar_venda(self):
        """
        Limpa completamente a venda atual
        e prepara o caixa para uma nova venda.
        """

        # Limpa os itens
        self.venda.limpar()

        self.fiado = 0

        # Reseta quantidade
        self.quantidade_pendente = 1

        # Atualiza a lista
        self._atualizar_lista()

        # Limpa código
        self.entry_codigo.delete(
            0,
            "end",
        )

        # Volta foco
        self.entry_codigo.focus_set()

        # Garante total zerado
        self.label_total.configure(
            text="TOTAL: R$ 0,00"
        )

    def _fiado_f5(self, event=None):
        if self.venda.esta_vazia():
            self.label_status.configure(
                text="Adicione produtos antes de selecionar fiado."
                )
            return
    
        if self.fiado == 1:
            return
            

        confirmar = ctk.CTkInputDialog(
            text="Digite 1 para confirmar a venda a prazo:",
            title="Venda a prazo",
        )

        resposta = confirmar.get_input()

        if resposta == "1":

            self.fiado = 1

            self.label_status.configure(
                text="VENDA A PRAZO CONFIRMADA!"
            )

            self._atualizar_total()

    def calcular_total_fiado(self):
        taxa = Decimal("0.05")

        total = self.venda.total

        return total + (total * taxa)