import streamlit as st
from translations import LINGUAS, NOMES_PAGINAS
import auth

st.set_page_config(page_title="Freenomics", layout="wide", page_icon="📊",
                   initial_sidebar_state="expanded")

# O modo demonstração pré-preenche widgets via session_state: evita o aviso amarelo de "valor duplicado"
# (também definido em .streamlit/config.toml; isto cobre execuções sem esse ficheiro).
try:
    from streamlit import config as _st_config
    _st_config.set_option("global.disableWidgetStateDuplicationWarning", True)
except Exception:
    pass

import streamlit.components.v1 as components
components.html("""
<script>
function fixDropdowns() {
    try {
        var doc = window.parent.document;
        // Opções da lista
        doc.querySelectorAll('li[role="option"]').forEach(function(el) {
            el.style.setProperty('color', '#FFFFFF', 'important');
            el.style.setProperty('background-color', '#1A2F4A', 'important');
        });
        // Container popup
        doc.querySelectorAll('[data-baseweb="popover"], [data-baseweb="menu"], ul[role="listbox"]').forEach(function(el) {
            el.style.setProperty('background-color', '#1A2F4A', 'important');
        });
        // Texto dentro de cada opção
        doc.querySelectorAll('[data-baseweb="option"]').forEach(function(el) {
            el.style.setProperty('color', '#FFFFFF', 'important');
            el.style.setProperty('background-color', '#1A2F4A', 'important');
            el.querySelectorAll('*').forEach(function(child) {
                child.style.setProperty('color', '#FFFFFF', 'important');
            });
        });
    } catch(e) {}
}
// Observer para apanhar dropdowns que abrem dinamicamente
try {
    var observer = new MutationObserver(fixDropdowns);
    observer.observe(window.parent.document.body, { childList: true, subtree: true });
} catch(e) {}
// Correr também periodicamente como fallback
setInterval(fixDropdowns, 200);
</script>
""", height=0)

st.markdown("""
<style>
[data-testid="stSidebarNav"]::before {
    content: "MONEY · MINDSET · FREEDOM";
    display: block;
    text-align: center;
    color: #FFFFFF;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 2.5px;
    padding: 14px 0 12px 0;
    border-bottom: 1px solid #C29A4B;
    margin-bottom: 16px;
    font-family: 'Inter', sans-serif;
}
/* Linha dourada no separador da sidebar */
[data-testid="stSidebarContent"] hr {
    border-color: #C29A4B !important;
    opacity: 1 !important;
}
/* ── Aspeto premium ─────────────────────────────────────── */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
html, body, [class*="css"], .stApp { font-family: 'Inter', sans-serif; }
.stApp {
    background: radial-gradient(1200px 600px at 80% -10%, #14355A 0%, #0A1628 55%) !important;
}
h1 { font-weight: 800 !important; letter-spacing: -0.5px; }
h2, h3 { font-weight: 700 !important; letter-spacing: -0.2px; }
/* Navegação lateral: ícones dourados, secções discretas, item ativo destacado */
[data-testid="stSidebarNav"] span[data-testid="stIconMaterial"],
[data-testid="stSidebarNav"] [data-testid="stSidebarNavLink"] span[class*="Icon"] {
    color: #C29A4B !important;
}
[data-testid="stSidebarNavLink"] {
    border-radius: 10px !important;
    margin: 2px 0 !important;
    padding: 6px 10px !important;
    transition: background 0.15s ease;
}
[data-testid="stSidebarNavLink"]:hover { background: rgba(194,154,75,0.12) !important; }
[data-testid="stSidebarNavLink"][aria-current="page"] {
    background: rgba(194,154,75,0.20) !important;
    border-left: 3px solid #C29A4B;
    font-weight: 700 !important;
}
[data-testid="stSidebarNavSeparator"],
[data-testid="stSidebarNav"] header {
    color: #8FA3B2 !important;
    text-transform: uppercase;
    font-size: 0.68rem !important;
    letter-spacing: 1.6px;
    font-weight: 700 !important;
}
/* Cartões e blocos com cantos suaves e sombra */
div[data-testid="stMetric"],
div[data-testid="stExpander"] {
    border-radius: 14px !important;
    box-shadow: 0 6px 20px rgba(0,0,0,0.22);
}
button[kind="primary"] { border-radius: 12px !important; font-weight: 700 !important; }
/* Esconde Fork/GitHub/Deploy no topo (aspeto de produto próprio).
   NÃO esconder o stToolbar inteiro: é lá que vive o botão de abrir a barra lateral. */
[data-testid="stToolbarActions"],
[data-testid="stAppDeployButton"],
[data-testid="stMainMenu"],
[data-testid="stStatusWidget"] { display: none !important; }
header[data-testid="stHeader"] { background: transparent !important; }
/* Garantir que o botão de abrir/fechar a barra lateral fica sempre visível */
[data-testid="stExpandSidebarButton"],
[data-testid="stSidebarCollapsedControl"],
[data-testid="stSidebarCollapseButton"] {
    display: flex !important; visibility: visible !important; opacity: 1 !important;
    color: #C29A4B !important;
}
/* Tenta esconder o selo/avatar da Streamlit Cloud (só visível para o dono) */
[class*="viewerBadge"], [class*="_profileContainer"], [class*="profilePreview"],
[data-testid="appCreatorAvatar"] { display: none !important; }

/* ── Separadores (tabs) em formato "pílula" premium ── */
div[data-baseweb="tab-list"] {
    gap: 6px; padding: 5px; border-radius: 14px;
    background: rgba(255,255,255,0.04); border: 1px solid rgba(194,154,75,0.22);
}
button[data-baseweb="tab"] {
    border-radius: 10px !important; padding: 8px 18px !important; height: auto !important;
    background: transparent !important; color: #C8D3DA !important;
    font-weight: 600 !important; transition: background 0.15s ease;
}
button[data-baseweb="tab"]:hover { background: rgba(194,154,75,0.14) !important; }
button[data-baseweb="tab"][aria-selected="true"] {
    background: linear-gradient(135deg, #D8B25F, #C29A4B) !important;
    color: #0E2A3D !important; font-weight: 800 !important;
    box-shadow: 0 4px 14px rgba(194,154,75,0.30);
}
div[data-baseweb="tab-highlight"], div[data-baseweb="tab-border"] { display: none !important; }

/* ── Expanders como cartões ── */
div[data-testid="stExpander"] details {
    background: rgba(255,255,255,0.035); border: 1px solid rgba(194,154,75,0.22) !important;
    border-radius: 14px !important;
}
div[data-testid="stExpander"] summary { padding: 12px 16px !important; font-weight: 600; }
div[data-testid="stExpander"] summary:hover { color: #C29A4B; }

/* ── Radios e seletores como botões em pílula ── */
div[role="radiogroup"] { gap: 8px !important; flex-wrap: wrap; }
div[role="radiogroup"] > label {
    background: rgba(255,255,255,0.05); border: 1px solid rgba(194,154,75,0.25);
    border-radius: 999px; padding: 6px 16px !important; cursor: pointer;
    transition: background 0.15s ease, border-color 0.15s ease;
}
div[role="radiogroup"] > label:hover { border-color: #C29A4B; }
div[role="radiogroup"] > label > div:first-child { display: none; }  /* esconde a bolinha */
div[role="radiogroup"] > label:has(input:checked) {
    background: linear-gradient(135deg, #D8B25F, #C29A4B); border-color: #C29A4B;
}
div[role="radiogroup"] > label:has(input:checked) p { color: #0E2A3D !important; font-weight: 800 !important; }

/* Campos mais compactos (menos altura, letra mais pequena nas etiquetas) */
div[data-baseweb="input"] input, div[data-baseweb="textarea"] textarea { padding-top: 7px !important; padding-bottom: 7px !important; font-size: 0.92rem !important; }
div[data-baseweb="select"] > div { min-height: 38px !important; font-size: 0.92rem !important; }
[data-testid="stWidgetLabel"] p { font-size: 0.85rem !important; margin-bottom: 2px !important; }
[data-testid="stVerticalBlock"] { gap: 0.75rem; }
[data-testid="stDataFrame"], [data-testid="stDataFrameResizable"] { border-radius: 12px; overflow: hidden; border: 1px solid rgba(194,154,75,0.25); }

/* Campos arredondados e foco dourado */
div[data-baseweb="input"], div[data-baseweb="select"] > div, div[data-baseweb="textarea"] {
    border-radius: 12px !important;
}
div[data-baseweb="input"]:focus-within, div[data-baseweb="select"]:focus-within > div {
    border-color: #C29A4B !important; box-shadow: 0 0 0 1px #C29A4B !important;
}
/* Barra superior (idioma + conta) mais discreta */
.stMainBlockContainer { padding-top: 2.2rem !important; }

/* Dropdown do idioma: garantir espaço suficiente para abrir sem cortar. */
[data-baseweb="popover"] {
    max-height: 70vh !important;
}
[data-baseweb="menu"],
ul[role="listbox"] {
    max-height: 65vh !important;
    overflow-y: auto !important;
    -webkit-overflow-scrolling: touch !important;
}
</style>
""", unsafe_allow_html=True)

if "lang" not in st.session_state:
    st.session_state["lang"] = "🇵🇹 Português"

auth.sync_google_login()
auth.refresh_plan()

# Barra superior: idioma + conta, sempre visíveis no canto superior direito
_, _c_lang, _c_login = st.columns([5, 1.6, 1.4], vertical_alignment="center")
with _c_lang:
    lang = st.selectbox(
        "Language", LINGUAS,
        index=LINGUAS.index(st.session_state["lang"]),
        label_visibility="collapsed",
        key="lang_selector"
    )
st.session_state["lang"] = lang
with _c_login:
    auth.render_login_widget_top_right(in_container=True)

n = NOMES_PAGINAS[lang]

EXPORTAR = {
    "🇵🇹 Português": "📄 Exportar Relatório",
    "🇬🇧 English":   "📄 Export Report",
    "🇫🇷 Français":  "📄 Exporter Rapport",
    "🇩🇪 Deutsch":   "📄 Bericht exportieren",
    "🇪🇸 Español":   "📄 Exportar Informe",
}

PATRIMONIO = {
    "🇵🇹 Português": "💎 Património",
    "🇬🇧 English":   "💎 Net Worth",
    "🇫🇷 Français":  "💎 Patrimoine",
    "🇩🇪 Deutsch":   "💎 Vermögen",
    "🇪🇸 Español":   "💎 Patrimonio",
}

ANALISE_ACAO = {
    "🇵🇹 Português": "🔎 Análise de Ação",
    "🇬🇧 English":   "🔎 Stock Analysis",
    "🇫🇷 Français":  "🔎 Analyse d'Action",
    "🇩🇪 Deutsch":   "🔎 Aktienanalyse",
    "🇪🇸 Español":   "🔎 Análisis de Acción",
}

CARTEIRA = {
    "🇵🇹 Português": "📈 Carteira",
    "🇬🇧 English":   "📈 Portfolio",
    "🇫🇷 Français":  "📈 Portefeuille",
    "🇩🇪 Deutsch":   "📈 Portfolio",
    "🇪🇸 Español":   "📈 Cartera",
}

SIMULAR = {
    "🇵🇹 Português": "🧪 Simular e Comparar",
    "🇬🇧 English":   "🧪 Simulate & Compare",
    "🇫🇷 Français":  "🧪 Simuler et Comparer",
    "🇩🇪 Deutsch":   "🧪 Simulieren & Vergleichen",
    "🇪🇸 Español":   "🧪 Simular y Comparar",
}

LEGAL = {
    "🇵🇹 Português": "📜 Termos e Privacidade",
    "🇬🇧 English":   "📜 Terms & Privacy",
    "🇫🇷 Français":  "📜 Conditions et Confidentialité",
    "🇩🇪 Deutsch":   "📜 AGB & Datenschutz",
    "🇪🇸 Español":   "📜 Términos y Privacidad",
}

SECOES = {
    "🇵🇹 Português": ["Começar", "As minhas finanças", "Investir", "Mercado e Relatório"],
    "🇬🇧 English":   ["Start", "My finances", "Invest", "Market & Report"],
    "🇫🇷 Français":  ["Démarrer", "Mes finances", "Investir", "Marché et Rapport"],
    "🇩🇪 Deutsch":   ["Start", "Meine Finanzen", "Investieren", "Markt & Bericht"],
    "🇪🇸 Español":   ["Empezar", "Mis finanzas", "Invertir", "Mercado e Informe"],
}[lang]

def _sem_emoji(texto):
    """Tira o emoji inicial do título ("👋 Início" -> "Início"); o ícone passa a ser Material."""
    partes = texto.split(" ", 1)
    return partes[1] if len(partes) == 2 and not partes[0][0].isalnum() else texto


def _pagina(ficheiro, titulo, icone, **kw):
    return st.Page(ficheiro, title=_sem_emoji(titulo), icon=f":material/{icone}:", **kw)


PAGINAS = {
    "boasvindas": _pagina("pages/11_BoasVindas.py", n["boasvindas"], "home", default=True),
    "precos":     _pagina("pages/10_Precos.py", n["precos"], "workspace_premium"),
    "orcamento":  _pagina("pages/8_Orcamento.py", n["orcamento"], "receipt_long"),
    "objetivos":  _pagina("pages/9_Objetivos.py", n["objetivos"], "flag"),
    "patrimonio": _pagina("pages/7_patrimonio.py", PATRIMONIO[lang], "account_balance_wallet"),
    "analise":    _pagina("pages/12_Analise_Acao.py", ANALISE_ACAO[lang], "query_stats"),
    "carteira":   _pagina("pages/13_Carteira.py", CARTEIRA[lang], "pie_chart"),
    "simular":    _pagina("pages/14_Simular_Comparar.py", SIMULAR[lang], "science"),
    "noticias":   _pagina("pages/5_Noticias.py", n["noticias"], "newspaper"),
    "exportar":   _pagina("pages/6_Exportar.py", EXPORTAR[lang], "description"),
    "legal":      _pagina("pages/15_Legal.py", LEGAL[lang], "gavel"),
}
# Disponível para st.page_link nas outras páginas (ex.: botão "Próximo passo")
st.session_state["_paginas"] = PAGINAS

P = PAGINAS
pg = st.navigation({
    SECOES[0]: [P["boasvindas"], P["precos"]],
    SECOES[1]: [P["orcamento"], P["objetivos"], P["patrimonio"]],
    SECOES[2]: [P["analise"], P["carteira"], P["simular"]],
    SECOES[3]: [P["noticias"], P["exportar"], P["legal"]],
})
pg.run()
