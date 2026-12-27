import customtkinter as ctk


# ==========================================================
# FONTES
# ==========================================================

FONTE_TITULO = ctk.CTkFont(
    size=28,
    weight="bold",
)

FONTE_SUBTITULO = ctk.CTkFont(
    size=20,
    weight="bold",
)

FONTE_NORMAL = ctk.CTkFont(
    size=17,
)

FONTE_PEQUENA = ctk.CTkFont(
    size=14,
)

FONTE_BOTAO = ctk.CTkFont(
    size=17,
    weight="bold",
)

FONTE_DESTAQUE = ctk.CTkFont(
    size=25,
    weight="bold",
)


# ==========================================================
# TAMANHOS
# ==========================================================

ALTURA_ENTRY = 50
ALTURA_BOTAO = 52
ALTURA_BOTAO_GRANDE = 60


# ==========================================================
# ESPAÇAMENTOS
# ==========================================================

PADRAO_X = 18
PADRAO_Y = 12

ESPACAMENTO_SECOES = 20


# ==========================================================
# CORES
# ==========================================================

COR_PRIMARIA = "#2563A6"
COR_SUCESSO = "#218838"
COR_ERRO = "#C0392B"
COR_AVISO = "#D68910"

COR_TEXTO = ("#202020", "#F5F5F5")
COR_FUNDO = ("#F5F6F8", "#242424")


# ==========================================================
# APARÊNCIA
# ==========================================================

def configurar_aparencia():

    ctk.set_appearance_mode("light")
    ctk.set_default_color_theme("blue")
