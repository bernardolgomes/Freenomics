import streamlit as st
import streamlit.components.v1 as components
import yfinance as yf
import requests
import re
import html as _html
import xml.etree.ElementTree as ET
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from utils import show_logo
from translations import CSS, FIX_DROPDOWNS_JS

st.markdown(CSS, unsafe_allow_html=True)
components.html(FIX_DROPDOWNS_JS, height=0)
lang = st.session_state.get("lang", "🇵🇹 Português")

L = {
    "🇵🇹 Português": {
        "titulo": "Notícias",
        "subtitulo": "Notícias de mercado atualizadas · ações, cripto e imobiliário.",
        "tipo_label": "Tipo de notícias",
        "tipo_acoes": "📈 Ações & ETFs",
        "tipo_cripto": "₿ Cripto",
        "tipo_imob": "🏠 Mercado Imobiliário",
        "tickers_label": "Tickers (separados por vírgula)",
        "max_label": "Notícias por ticker",
        "pais_label": "País / Região",
        "btn_ver": "📰 Ver notícias",
        "a_carregar": "A carregar notícias...",
        "sem_noticias": "Não foram encontradas notícias. Tenta outros tickers ou volta mais tarde.",
        "filtro_label": "Filtrar por",
        "todos": "Todos",
        "encontradas": "notícias encontradas",
        "ler": "Ler artigo completo ↗",
        "aviso_ticker": "Não foi possível carregar notícias para",
        "aviso": "⚠️ Conteúdo de terceiros. Freenomics não é responsável pelo conteúdo dos artigos.",
        "rodape": "Freenomics · Notícias via Yahoo Finance e Google News",
        "paises": {
            "🇵🇹 Portugal": "mercado imobiliário Portugal",
            "🇧🇷 Brasil": "mercado imobiliário Brasil",
            "🇬🇧 Reino Unido": "UK real estate market",
            "🇩🇪 Alemanha": "Immobilienmarkt Deutschland",
            "🇫🇷 França": "marché immobilier France",
            "🇺🇸 EUA": "US real estate market",
            "🇪🇸 Espanha": "mercado inmobiliario España",
        },
        "imob_reits": "ETFs Imobiliários (REIT)",
        "imob_reits_hint": "Para REITs, usa o separador Ações & ETFs com tickers como VNQ (EUA) ou IUKP.L (UK)",
    },
    "🇬🇧 English": {
        "titulo": "News",
        "subtitulo": "Up-to-date market news · stocks, crypto and real estate.",
        "tipo_label": "News type",
        "tipo_acoes": "📈 Stocks & ETFs",
        "tipo_cripto": "₿ Crypto",
        "tipo_imob": "🏠 Real Estate",
        "tickers_label": "Tickers (comma-separated)",
        "max_label": "News per ticker",
        "pais_label": "Country / Region",
        "btn_ver": "📰 View news",
        "a_carregar": "Loading news...",
        "sem_noticias": "No news found. Try other tickers or come back later.",
        "filtro_label": "Filter by",
        "todos": "All",
        "encontradas": "news found",
        "ler": "Read full article ↗",
        "aviso_ticker": "Could not load news for",
        "aviso": "⚠️ Third-party content. Freenomics is not responsible for article content.",
        "rodape": "Freenomics · News via Yahoo Finance and Google News",
        "paises": {
            "🇺🇸 USA": "US real estate market",
            "🇬🇧 UK": "UK real estate market",
            "🇵🇹 Portugal": "mercado imobiliário Portugal",
            "🇩🇪 Germany": "Immobilienmarkt Deutschland",
            "🇫🇷 France": "marché immobilier France",
            "🇧🇷 Brazil": "mercado imobiliário Brasil",
            "🇪🇸 Spain": "mercado inmobiliario España",
        },
        "imob_reits": "Real Estate ETFs (REITs)",
        "imob_reits_hint": "For REITs, use the Stocks & ETFs tab with tickers like VNQ (USA) or IUKP.L (UK)",
    },
    "🇫🇷 Français": {
        "titulo": "Actualités",
        "subtitulo": "Actualités de marché en temps réel · actions, crypto et immobilier.",
        "tipo_label": "Type d'actualités",
        "tipo_acoes": "📈 Actions & ETFs",
        "tipo_cripto": "₿ Crypto",
        "tipo_imob": "🏠 Marché Immobilier",
        "tickers_label": "Tickers (séparés par virgule)",
        "max_label": "Actualités par ticker",
        "pais_label": "Pays / Région",
        "btn_ver": "📰 Voir les actualités",
        "a_carregar": "Chargement des actualités...",
        "sem_noticias": "Aucune actualité trouvée.",
        "filtro_label": "Filtrer par",
        "todos": "Tous",
        "encontradas": "actualités trouvées",
        "ler": "Lire l'article complet ↗",
        "aviso_ticker": "Impossible de charger les actualités pour",
        "aviso": "⚠️ Contenu tiers. Freenomics n'est pas responsable du contenu des articles.",
        "rodape": "Freenomics · Actualités via Yahoo Finance et Google News",
        "paises": {
            "🇫🇷 France": "marché immobilier France",
            "🇩🇪 Allemagne": "Immobilienmarkt Deutschland",
            "🇵🇹 Portugal": "mercado imobiliário Portugal",
            "🇬🇧 Royaume-Uni": "UK real estate market",
            "🇺🇸 États-Unis": "US real estate market",
            "🇪🇸 Espagne": "mercado inmobiliario España",
        },
        "imob_reits": "ETFs Immobiliers (REITs)",
        "imob_reits_hint": "Pour les REITs, utilisez l'onglet Actions & ETFs avec VNQ (USA) ou IUKP.L (UK)",
    },
    "🇩🇪 Deutsch": {
        "titulo": "Nachrichten",
        "subtitulo": "Aktuelle Marktnachrichten · Aktien, Krypto und Immobilien.",
        "tipo_label": "Nachrichtentyp",
        "tipo_acoes": "📈 Aktien & ETFs",
        "tipo_cripto": "₿ Krypto",
        "tipo_imob": "🏠 Immobilienmarkt",
        "tickers_label": "Ticker (kommagetrennt)",
        "max_label": "Nachrichten pro Ticker",
        "pais_label": "Land / Region",
        "btn_ver": "📰 Nachrichten anzeigen",
        "a_carregar": "Nachrichten werden geladen...",
        "sem_noticias": "Keine Nachrichten gefunden.",
        "filtro_label": "Filtern nach",
        "todos": "Alle",
        "encontradas": "Nachrichten gefunden",
        "ler": "Vollständigen Artikel lesen ↗",
        "aviso_ticker": "Nachrichten konnten nicht geladen werden für",
        "aviso": "⚠️ Inhalte Dritter. Freenomics ist nicht für den Artikelinhalt verantwortlich.",
        "rodape": "Freenomics · Nachrichten via Yahoo Finance und Google News",
        "paises": {
            "🇩🇪 Deutschland": "Immobilienmarkt Deutschland",
            "🇦🇹 Österreich": "Immobilienmarkt Österreich",
            "🇵🇹 Portugal": "mercado imobiliário Portugal",
            "🇬🇧 UK": "UK real estate market",
            "🇺🇸 USA": "US real estate market",
            "🇫🇷 Frankreich": "marché immobilier France",
        },
        "imob_reits": "Immobilien-ETFs (REITs)",
        "imob_reits_hint": "Für REITs nutze den Tab Aktien & ETFs mit Tickern wie VNQ (USA) oder IUKP.L (UK)",
    },
    "🇪🇸 Español": {
        "titulo": "Noticias",
        "subtitulo": "Noticias de mercado actualizadas · acciones, cripto e inmobiliario.",
        "tipo_label": "Tipo de noticias",
        "tipo_acoes": "📈 Acciones & ETFs",
        "tipo_cripto": "₿ Cripto",
        "tipo_imob": "🏠 Mercado Inmobiliario",
        "tickers_label": "Tickers (separados por coma)",
        "max_label": "Noticias por ticker",
        "pais_label": "País / Región",
        "btn_ver": "📰 Ver noticias",
        "a_carregar": "Cargando noticias...",
        "sem_noticias": "No se encontraron noticias.",
        "filtro_label": "Filtrar por",
        "todos": "Todos",
        "encontradas": "noticias encontradas",
        "ler": "Leer artículo completo ↗",
        "aviso_ticker": "No se pudieron cargar noticias para",
        "aviso": "⚠️ Contenido de terceros. Freenomics no es responsable del contenido.",
        "rodape": "Freenomics · Noticias via Yahoo Finance y Google News",
        "paises": {
            "🇪🇸 España": "mercado inmobiliario España",
            "🇵🇹 Portugal": "mercado imobiliário Portugal",
            "🇺🇸 EE.UU.": "US real estate market",
            "🇬🇧 Reino Unido": "UK real estate market",
            "🇩🇪 Alemania": "Immobilienmarkt Deutschland",
            "🇫🇷 Francia": "marché immobilier France",
        },
        "imob_reits": "ETFs Inmobiliarios (REITs)",
        "imob_reits_hint": "Para REITs, usa la pestaña Acciones & ETFs con VNQ (EE.UU.) o IUKP.L (UK)",
    },
}.get(lang, None) or {}

EXTRA = {
    "🇵🇹 Português": {"ex": "ex:", "min_tipo": "Seleciona pelo menos um tipo de notícias.",
                      "sugestoes": "Sugestões populares (clica para acrescentar)",
                      "ler_curto": "Ler ↗",
                      "sem_tickers": "Escreve um ticker ou escolhe uma sugestão para ver notícias."},
    "🇬🇧 English": {"ex": "e.g.", "min_tipo": "Select at least one news type.",
                    "sugestoes": "Popular suggestions (click to add)",
                    "ler_curto": "Read ↗",
                    "sem_tickers": "Type a ticker or pick a suggestion to see news."},
    "🇫🇷 Français": {"ex": "ex :", "min_tipo": "Sélectionnez au moins un type d'actualités.",
                     "sugestoes": "Suggestions populaires (cliquez pour ajouter)",
                     "ler_curto": "Lire ↗",
                     "sem_tickers": "Saisissez un ticker ou choisissez une suggestion pour voir les actualités."},
    "🇩🇪 Deutsch": {"ex": "z. B.", "min_tipo": "Wählen Sie mindestens einen Nachrichtentyp aus.",
                    "sugestoes": "Beliebte Vorschläge (zum Hinzufügen klicken)",
                    "ler_curto": "Lesen ↗",
                    "sem_tickers": "Gib einen Ticker ein oder wähle einen Vorschlag, um Nachrichten zu sehen."},
    "🇪🇸 Español": {"ex": "ej:", "min_tipo": "Selecciona al menos un tipo de noticias.",
                    "sugestoes": "Sugerencias populares (haz clic para añadir)",
                    "ler_curto": "Leer ↗",
                    "sem_tickers": "Escribe un ticker o elige una sugerencia para ver noticias."},
}
LX = EXTRA.get(lang, EXTRA["🇬🇧 English"])

SUG_ACOES = ["SPY", "QQQ", "VWCE.DE", "AAPL", "MSFT", "NVDA"]
SUG_CRIPTO = ["BTC-USD", "ETH-USD", "SOL-USD"]
MAX_TICKERS = 12
MAX_FETCH = 20  # vai sempre buscar 20 (em cache) e o slider só corta a lista

# ── ESTILO LOCAL (cartões de notícia) ─────────────────────────
st.markdown("""
<style>
.nw-card {
    background: linear-gradient(160deg, #0E2A3D 0%, #12324A 100%);
    border: 1px solid #1E4060; border-radius: 14px;
    padding: 16px 20px; margin: 10px 0 4px 0;
    box-shadow: 0 4px 16px rgba(0,0,0,0.22);
}
.nw-meta { display:flex; align-items:center; flex-wrap:wrap; gap:8px;
    font-size:0.8rem; color:#9BAEC8; margin-bottom:8px; }
.nw-badge { display:inline-block; color:#0A1628; border-radius:999px;
    padding:2px 10px; font-size:0.74rem; font-weight:800; }
.nw-title { font-size:1.02rem; font-weight:700; color:#FAF8F3; line-height:1.35; margin-bottom:6px; }
.nw-sum { font-size:0.88rem; color:#C8D3DA; line-height:1.5; margin-bottom:10px; }
a.nw-btn { display:inline-block; margin-top:6px; padding:5px 16px; border-radius:999px;
    border:1px solid #C29A4B; color:#E3C27A !important; font-size:0.85rem; font-weight:600;
    text-decoration:none !important; }
a.nw-btn:hover { background:#C29A4B; color:#0A1628 !important; }
</style>
""", unsafe_allow_html=True)

# ── FUNÇÕES ───────────────────────────────────────────────────
# Parâmetros do Google News por língua (hl, gl, ceid)
_GN = {
    "🇵🇹 Português": ("pt-PT", "PT", "PT:pt-150"),
    "🇬🇧 English":   ("en-GB", "GB", "GB:en"),
    "🇫🇷 Français":  ("fr", "FR", "FR:fr"),
    "🇩🇪 Deutsch":   ("de", "DE", "DE:de"),
    "🇪🇸 Español":   ("es", "ES", "ES:es"),
}


@st.cache_data(ttl=900, show_spinner=False)
def noticias_ticker(ticker, max_n, lang_key, cripto=False):
    """Notícias de um ticker. Tenta o Yahoo Finance e, se vier vazio ou falhar
    (comum em servidores cloud), usa o Google News RSS, que é mais estável."""
    itens = []
    # 1) Yahoo Finance (suporta o formato novo e o antigo)
    try:
        for n in (yf.Ticker(ticker).news or [])[:max_n]:
            c = n.get("content") or {}
            titulo = c.get("title") or n.get("title", "")
            if not titulo:
                continue
            ts = n.get("providerPublishTime")
            data = c.get("pubDate", "")
            if not data and ts:
                import datetime as _dt
                data = _dt.datetime.fromtimestamp(ts).isoformat()
            itens.append({
                "titulo": titulo,
                "resumo": c.get("summary", ""),
                "url": (c.get("canonicalUrl") or {}).get("url") or n.get("link", "#"),
                "fonte": (c.get("provider") or {}).get("displayName") or n.get("publisher", ""),
                "data": data,
            })
    except Exception:
        pass
    if itens:
        return itens

    # 2) Google News RSS
    try:
        import urllib.parse
        hl, gl, ceid = _GN.get(lang_key, _GN["🇬🇧 English"])
        termo = ticker.split("-")[0] + (" crypto" if cripto else " stock")
        url = (f"https://news.google.com/rss/search?q={urllib.parse.quote(termo)}"
               f"&hl={hl}&gl={gl}&ceid={ceid}")
        resp = requests.get(url, timeout=10, headers={"User-Agent": "Mozilla/5.0"})
        if resp.status_code == 200:
            root = ET.fromstring(resp.content)
            for item in root.findall(".//item")[:max_n]:
                titulo = item.findtext("title", "")
                if titulo:
                    itens.append({
                        "titulo": titulo, "resumo": "",
                        "url": item.findtext("link", "#"),
                        "fonte": item.findtext("source", "Google News"),
                        "data": item.findtext("pubDate", ""),
                    })
    except Exception:
        pass
    return itens


@st.cache_data(ttl=900, show_spinner=False)
def noticias_imobiliario(query, max_n, lang_key):
    """Notícias de imobiliário via Google News RSS (na língua escolhida)."""
    import urllib.parse
    hl, gl, ceid = _GN.get(lang_key, _GN["🇬🇧 English"])
    url = (f"https://news.google.com/rss/search?q={urllib.parse.quote(query)}"
           f"&hl={hl}&gl={gl}&ceid={ceid}")
    out = []
    try:
        resp = requests.get(url, timeout=10, headers={"User-Agent": "Mozilla/5.0"})
        if resp.status_code != 200:
            return []
        root = ET.fromstring(resp.content)
        for item in root.findall(".//item")[:max_n]:
            titulo = item.findtext("title", "")
            if titulo:
                out.append({"titulo": titulo, "url": item.findtext("link", "#"),
                            "fonte": item.findtext("source", "Google News"),
                            "data": item.findtext("pubDate", ""), "resumo": ""})
    except Exception:
        return []
    return out


def formatar_data(data_str):
    if not data_str:
        return ""
    try:
        from dateutil import parser as dp
        return dp.parse(data_str).strftime("%d/%m/%Y %H:%M")
    except Exception:
        return data_str[:10] if len(data_str) >= 10 else data_str


def _limpa(txt, limite=220):
    """Remove HTML do resumo, corta e escapa para ser seguro em HTML."""
    txt = re.sub(r"<[^>]+>", " ", txt or "")
    txt = re.sub(r"\s+", " ", _html.unescape(txt)).strip()
    if len(txt) > limite:
        txt = txt[:limite].rsplit(" ", 1)[0] + "..."
    return _html.escape(txt)


def card_noticia(badge, fonte, data_str, titulo, resumo, url, badge_cor="#C29A4B"):
    meta = " · ".join(p for p in [_html.escape(fonte or ""), _html.escape(data_str or "")] if p)
    resumo_html = f"<div class='nw-sum'>{_limpa(resumo)}</div>" if resumo else ""
    botao = ""
    if url and str(url).startswith(("http://", "https://")):
        botao = (f"<a class='nw-btn' href='{_html.escape(url, quote=True)}' target='_blank' "
                 f"rel='noopener noreferrer'>{LX['ler_curto']}</a>")
    st.markdown(
        f"<div class='nw-card'><div class='nw-meta'>"
        f"<span class='nw-badge' style='background:{badge_cor};'>{_html.escape(badge)}</span>"
        f"<span>{meta}</span></div>"
        f"<div class='nw-title'>{_html.escape(titulo)}</div>"
        f"{resumo_html}{botao}</div>",
        unsafe_allow_html=True)


def _parse_tickers(txt):
    """Lista de tickers únicos, em maiúsculas, mantendo a ordem."""
    vistos, out = set(), []
    for t in re.split(r"[,;\s]+", txt or ""):
        t = t.strip().upper()
        if t and t not in vistos:
            vistos.add(t)
            out.append(t)
    return out[:MAX_TICKERS]


def _acrescentar(prefix):
    """Callback das sugestões: acrescenta o ticker clicado ao campo."""
    pk = f"sug_{prefix}"
    escolhido = st.session_state.get(pk)
    if escolhido:
        atuais = _parse_tickers(st.session_state.get(f"tick_{prefix}", ""))
        if escolhido not in atuais:
            atuais.append(escolhido)
        st.session_state[f"tick_{prefix}"] = ", ".join(atuais[:MAX_TICKERS])
    st.session_state[pk] = None


def render_tickers(prefix, sugestoes, placeholder, cripto, cor):
    """Separador de tickers: campo + sugestões + slider + notícias automáticas.
    Devolve {ticker: [noticias]} para a página Exportar."""
    chave = f"tick_{prefix}"
    st.text_input(L["tickers_label"], key=chave, placeholder=f"{LX['ex']} {placeholder}")
    st.caption(LX["sugestoes"])
    st.pills(LX["sugestoes"], sugestoes, selection_mode="single", default=None,
             key=f"sug_{prefix}", on_change=_acrescentar, args=(prefix,),
             label_visibility="collapsed")
    col_s, _col_v = st.columns([1, 2])
    with col_s:
        max_n = st.slider(L["max_label"], 3, MAX_FETCH, 6, key=f"max_{prefix}")

    tickers = _parse_tickers(st.session_state.get(chave, ""))
    if not tickers:
        st.info(LX["sem_tickers"])
        return {}

    todas = []
    with st.spinner(L["a_carregar"]):
        for t in tickers:
            noticias = noticias_ticker(t, MAX_FETCH, lang, cripto)
            if not noticias:
                st.warning(f"{L['aviso_ticker']} {t}.")
            for n in noticias[:max_n]:
                todas.append({"ticker": t, **n})

    if not todas:
        st.warning(L["sem_noticias"])
        return {}

    # Filtro por ticker em pílulas (valor interno independente da língua)
    TODOS = "__todos__"
    if len(tickers) > 1:
        filtro = st.pills(L["filtro_label"], [TODOS] + tickers, selection_mode="single",
                          default=TODOS, key=f"filtro_{prefix}_{'_'.join(tickers)}",
                          format_func=lambda x: L["todos"] if x == TODOS else x)
    else:
        filtro = TODOS
    filtradas = todas if filtro in (None, TODOS) else [n for n in todas if n["ticker"] == filtro]
    st.caption(f"{len(filtradas)} {L['encontradas']}")
    for n in filtradas:
        card_noticia(n["ticker"], n["fonte"], formatar_data(n["data"]),
                     n["titulo"], n["resumo"], n["url"], cor)

    grouped = {}
    for n in todas:
        grouped.setdefault(n["ticker"], []).append({
            "titulo": n["titulo"],
            "resumo": (n["resumo"][:200] if n["resumo"] else ""),
            "fonte": n["fonte"],
            "data": (n["data"][:10] if n["data"] else ""),
        })
    return grouped


# ── CABEÇALHO ─────────────────────────────────────────────────
show_logo()
st.title(L["titulo"])
st.caption(L["subtitulo"])

tab_a, tab_c, tab_i = st.tabs([L["tipo_acoes"], L["tipo_cripto"], L["tipo_imob"]])

with tab_a:
    grupo_acoes = render_tickers("acoes", SUG_ACOES, "SPY, AAPL, NVDA", False, "#C29A4B")

with tab_c:
    grupo_cripto = render_tickers("cripto", SUG_CRIPTO, "BTC-USD, ETH-USD, SOL-USD", True, "#F7931A")

with tab_i:
    paises = L["paises"]
    # Valor interno = query de pesquisa (independente da língua); o nome do país traduz-se só na apresentação
    _pais_por_query = {v: k for k, v in paises.items()}
    query = st.selectbox(L["pais_label"], list(paises.values()),
                         format_func=lambda q: _pais_por_query.get(q, q), key="pais_sel_query")
    col_s, _col_v = st.columns([1, 2])
    with col_s:
        max_n_imob = st.slider(L["max_label"], 3, MAX_FETCH, 8, key="max_imob")
    st.caption(f"💡 {L['imob_reits_hint']}")

    with st.spinner(L["a_carregar"]):
        noticias_imob = noticias_imobiliario(query, MAX_FETCH, lang)[:max_n_imob]
    if noticias_imob:
        st.caption(f"{len(noticias_imob)} {L['encontradas']}")
        for n in noticias_imob:
            card_noticia("🏠", n["fonte"], formatar_data(n["data"]),
                         n["titulo"], n["resumo"], n["url"], "#6B8E7F")
    else:
        st.warning(L["sem_noticias"])

# ── Guarda para a página de Exportar (ações e cripto) ─────────
_export = {}
_export.update(grupo_acoes or {})
_export.update(grupo_cripto or {})
if _export:
    st.session_state["export_noticias"] = _export
else:
    st.session_state.pop("export_noticias", None)

st.markdown("---")
st.caption(L["aviso"])
st.caption(L["rodape"])
