
import customtkinter as ctk


# ==========================================================
# FONTES
# ==========================================================

# As fontes são inicializadas depois da criação da janela.
FONTE_TITULO = None
FONTE_SUBTITULO = None
FONTE_NORMAL = None
FONTE_PEQUENA = None
FONTE_BOTAO = None
FONTE_DESTAQUE = None


def configurar_fontes():

    global FONTE_TITULO
    global FONTE_SUBTITULO
    global FONTE_NORMAL
    global FONTE_PEQUENA
    global FONTE_BOTAO
    global FONTE_DESTAQUE

    FONTE_TITULO = ctk.CTkFont(
        family="Consolas",
        size=28,
        weight="bold",
    )

    FONTE_SUBTITULO = ctk.CTkFont(
        family="Consolas",
        size=20,
        weight="bold",
    )

    FONTE_NORMAL = ctk.CTkFont(
        family="Consolas",
        size=17,
    )

    FONTE_PEQUENA = ctk.CTkFont(
        family="Consolas",
        size=14,
    )

    FONTE_BOTAO = ctk.CTkFont(
        family="Consolas",
        size=16,
        weight="bold",
    )

    FONTE_DESTAQUE = ctk.CTkFont(
        family="Consolas",
        size=34,
        weight="bold",
    )


# ==========================================================
# TAMANHOS
# ==========================================================

ALTURA_ENTRY = 50
ALTURA_BOTAO = 52
ALTURA_BOTAO_GRANDE = 60
ALTURA_BOTAO_ATALHO = 58


# ==========================================================
# ESPAÇAMENTOS
# ==========================================================

PADRAO_X = 18
PADRAO_Y = 12

ESPACAMENTO_SECOES = 20


# ==========================================================
# CORES DOS BOTÕES
# ==========================================================

COR_BOTAO_PRIMARIO = "#2563A6"
COR_BOTAO_PRIMARIO_HOVER = "#1D4F85"

COR_BOTAO_SUCESSO = "#218838"
COR_BOTAO_SUCESSO_HOVER = "#176B2B"

COR_BOTAO_PERIGO = "#C0392B"
COR_BOTAO_PERIGO_HOVER = "#922B21"

COR_BOTAO_AVISO = "#D68910"
COR_BOTAO_AVISO_HOVER = "#A96B0B"

COR_BOTAO_SECUNDARIO = "#64748B"
COR_BOTAO_SECUNDARIO_HOVER = "#475569"

COR_TEXTO_BOTAO = "#FFFFFF"


# ==========================================================
# CORES GERAIS
# ==========================================================

COR_TEXTO = ("#202020", "#F5F5F5")
COR_FUNDO = ("#F5F6F8", "#242424")


# ==========================================================
# CORES DO TOTAL
# ==========================================================

COR_FUNDO_TOTAL = "#E8F5E9"
COR_BORDA_TOTAL = "#218838"
COR_TEXTO_TOTAL = "#176B2B"


# ==========================================================
# APARÊNCIA
# ==========================================================

def configurar_aparencia():

    ctk.set_appearance_mode("Light")
    ctk.set_default_color_theme("blue")
