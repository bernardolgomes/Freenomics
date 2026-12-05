import streamlit as st
import streamlit.components.v1 as components
import yfinance as yf
import requests
import xml.etree.ElementTree as ET
from datetime import datetime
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
        "subtitulo": "Notícias de mercado actualizadas · ações, cripto e imobiliário.",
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
        "imob_reits_hint": "Adiciona também notícias de REITs como VNQ (EUA), IUKP.L (UK)",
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
        "imob_reits_hint": "Also add REIT news: VNQ (USA), IUKP.L (UK), EGL.L (Europe)",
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
        "imob_reits_hint": "Ajoutez aussi: VNQ (USA), IUKP.L (UK)",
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
        "imob_reits_hint": "Fügen Sie auch hinzu: VNQ (USA), IUKP.L (UK)",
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
        "imob_reits_hint": "Añade también: VNQ (EE.UU.), IUKP.L (UK)",
    },
}.get(lang, None) or {}

EXTRA = {
    "🇵🇹 Português": {"ex": "ex:", "min_tipo": "Seleciona pelo menos um tipo de notícias."},
    "🇬🇧 English": {"ex": "e.g.", "min_tipo": "Select at least one news type."},
    "🇫🇷 Français": {"ex": "ex :", "min_tipo": "Sélectionnez au moins un type d'actualités."},
    "🇩🇪 Deutsch": {"ex": "z. B.", "min_tipo": "Wählen Sie mindestens einen Nachrichtentyp aus."},
    "🇪🇸 Español": {"ex": "ej:", "min_tipo": "Selecciona al menos un tipo de noticias."},
}
LX = EXTRA.get(lang, EXTRA["🇬🇧 English"])

# ── CABEÇALHO ─────────────────────────────────────────────────
show_logo()
st.title(L["titulo"])
st.caption(L["subtitulo"])

# ── FORMULÁRIO ────────────────────────────────────────────────
st.markdown("#### " + L["tipo_label"])
col_a, col_c, col_i = st.columns(3)
inc_acoes  = col_a.checkbox(L["tipo_acoes"],  value=True)
inc_cripto = col_c.checkbox(L["tipo_cripto"], value=False)
inc_imob   = col_i.checkbox(L["tipo_imob"],   value=False)

st.markdown("---")

tickers_acoes = tickers_cripto = []
pais = query = ""
max_n_acoes = max_n_cripto = max_n_imob = 5

if inc_acoes:
    st.markdown(f"**{L['tipo_acoes']}**")
    tickers_acoes = [t.strip().upper() for t in
        st.text_input(L["tickers_label"], value="",
            key="tick_acoes", placeholder=f"{LX['ex']} SPY, AAPL, NVDA").split(",") if t.strip()]
    max_n_acoes = st.slider(L["max_label"], 3, 20, 5, key="max_acoes")
    st.markdown("")

if inc_cripto:
    st.markdown(f"**{L['tipo_cripto']}**")
    tickers_cripto = [t.strip().upper() for t in
        st.text_input(L["tickers_label"], value="",
            key="tick_cripto", placeholder=f"{LX['ex']} BTC-USD, ETH-USD, SOL-USD").split(",") if t.strip()]
    max_n_cripto = st.slider(L["max_label"], 3, 20, 5, key="max_cripto")
    st.markdown("")

if inc_imob:
    st.markdown(f"**{L['tipo_imob']}**")
    paises = L["paises"]
    # Valor interno = query de pesquisa (independente da língua); o nome do país traduz-se só na apresentação
    _pais_por_query = {v: k for k, v in paises.items()}
    query = st.selectbox(L["pais_label"], list(paises.values()),
                         format_func=lambda q: _pais_por_query.get(q, q), key="pais_sel_query")
    pais = query
    max_n_imob = st.slider(L["max_label"], 3, 20, 8, key="max_imob")
    st.caption(f"💡 {L['imob_reits_hint']}")
    st.markdown("")

ver = st.button(L["btn_ver"], type="primary", use_container_width=True)

if not ver and "noticias_resultado" not in st.session_state:
    st.stop()

if ver:
    if not any([inc_acoes, inc_cripto, inc_imob]):
        st.warning(LX["min_tipo"])
        st.stop()
    st.session_state["noticias_resultado"] = {
        "inc_acoes": inc_acoes, "inc_cripto": inc_cripto, "inc_imob": inc_imob,
        "tickers_acoes": tickers_acoes,
        "tickers_cripto": tickers_cripto,
        "pais": pais, "query": query,
        "max_n_acoes": max_n_acoes,
        "max_n_cripto": max_n_cripto,
        "max_n_imob": max_n_imob,
    }

cfg            = st.session_state.get("noticias_resultado", {})
inc_acoes      = cfg.get("inc_acoes", False)
inc_cripto     = cfg.get("inc_cripto", False)
inc_imob       = cfg.get("inc_imob", False)
tickers_acoes  = cfg.get("tickers_acoes", [])
tickers_cripto = cfg.get("tickers_cripto", [])
pais           = cfg.get("pais", "")
query          = cfg.get("query", "")
max_n_acoes    = cfg.get("max_n_acoes", 5)
max_n_cripto   = cfg.get("max_n_cripto", 5)
max_n_imob     = cfg.get("max_n_imob", 8)

# ── FUNÇÕES ───────────────────────────────────────────────────
def card_noticia(badge, fonte, data_str, titulo, resumo, url, badge_cor="#4A9FD4"):
    resumo_curto = resumo[:280] + "..." if len(resumo) > 280 else resumo
    st.markdown(f"""
    <div class='noticia-card'>
        <div class='noticia-meta'>
            <span style='display:inline-block;background:{badge_cor};color:#0A1628;
                border-radius:4px;padding:2px 8px;font-size:0.75rem;
                font-weight:700;margin-right:6px;'>{badge}</span>
            {fonte} · {data_str}
        </div>
        <div class='noticia-titulo'>{titulo}</div>
        <div class='noticia-resumo'>{resumo_curto}</div>
    </div>""", unsafe_allow_html=True)
    if url and url != "#":
        st.markdown(f"[{L['ler']}]({url})")

def formatar_data(data_str):
    if not data_str: return ""
    try:
        from dateutil import parser as dp
        return dp.parse(data_str).strftime("%d/%m/%Y %H:%M")
    except Exception:
        return data_str[:10] if len(data_str) >= 10 else data_str

st.markdown("---")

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


# ── AÇÕES ─────────────────────────────────────────────────────
if inc_acoes and tickers_acoes:
    st.subheader(L["tipo_acoes"])
    todas_acoes = []
    with st.spinner(L["a_carregar"]):
        for t in tickers_acoes:
            noticias = noticias_ticker(t, max_n_acoes, lang)
            if not noticias:
                st.warning(f"{L['aviso_ticker']} {t}.")
            for n in noticias:
                todas_acoes.append({"ticker": t, **n})

    if todas_acoes:
        opcoes = [None] + tickers_acoes  # None = "Todos" (valor interno independente da língua)
        filtro = st.selectbox(L["filtro_label"], opcoes, key="filtro_acoes",
                              format_func=lambda x: L["todos"] if x is None else x)
        filtradas = todas_acoes if filtro is None else [n for n in todas_acoes if n["ticker"] == filtro]
        st.caption(f"{len(filtradas)} {L['encontradas']}")
        for n in filtradas:
            card_noticia(n["ticker"], n["fonte"], formatar_data(n["data"]),
                         n["titulo"], n["resumo"], n["url"], "#4A9FD4")

        # Guarda o estado atual desta página para a página de Exportar reutilizar
        grouped = {}
        for n in todas_acoes:
            grouped.setdefault(n["ticker"], []).append({
                "titulo": n["titulo"],
                "resumo": (n["resumo"][:200] if n["resumo"] else ""),
                "fonte": n["fonte"],
                "data": (n["data"][:10] if n["data"] else ""),
            })
        st.session_state["export_noticias"] = grouped
    else:
        st.warning(L["sem_noticias"])

# ── CRIPTO ────────────────────────────────────────────────────
if inc_cripto and tickers_cripto:
    st.subheader(L["tipo_cripto"])
    todas_cripto = []
    with st.spinner(L["a_carregar"]):
        for t in tickers_cripto:
            noticias = noticias_ticker(t, max_n_cripto, lang, True)
            if not noticias:
                st.warning(f"{L['aviso_ticker']} {t}.")
            for n in noticias:
                todas_cripto.append({"ticker": t, **n})

    if todas_cripto:
        opcoes = [None] + tickers_cripto  # None = "Todos" (valor interno independente da língua)
        filtro = st.selectbox(L["filtro_label"], opcoes, key="filtro_cripto",
                              format_func=lambda x: L["todos"] if x is None else x)
        filtradas = todas_cripto if filtro is None else [n for n in todas_cripto if n["ticker"] == filtro]
        st.caption(f"{len(filtradas)} {L['encontradas']}")
        for n in filtradas:
            card_noticia(n["ticker"], n["fonte"], formatar_data(n["data"]),
                         n["titulo"], n["resumo"], n["url"], "#F7931A")
    else:
        st.warning(L["sem_noticias"])

# ── IMOBILIÁRIO ───────────────────────────────────────────────
if inc_imob and query:
    _pais_nome = {v: k for k, v in L["paises"].items()}.get(query, "")
    st.subheader(f"{L['tipo_imob']} · {_pais_nome}")

    def google_news_rss(query, max_n=10):
        import urllib.parse
        q = urllib.parse.quote(query)
        url = f"https://news.google.com/rss/search?q={q}&hl=pt&gl=PT&ceid=PT:pt"
        try:
            resp = requests.get(url, timeout=10, headers={"User-Agent": "Mozilla/5.0"})
            if resp.status_code != 200: return []
            root = ET.fromstring(resp.content)
            items = root.findall(".//item")
            noticias = []
            for item in items[:max_n]:
                titulo = item.findtext("title", "")
                link   = item.findtext("link", "#")
                fonte  = item.findtext("source", "Google News")
                data   = item.findtext("pubDate", "")
                if titulo:
                    noticias.append({"titulo": titulo, "url": link,
                                     "fonte": fonte, "data": data, "resumo": ""})
            return noticias
        except Exception:
            return []

    with st.spinner(L["a_carregar"]):
        noticias_imob = google_news_rss(query, max_n_imob)

    if noticias_imob:
        st.caption(f"{len(noticias_imob)} {L['encontradas']}")
        for n in noticias_imob:
            data_str = ""
            if n["data"]:
                try:
                    from dateutil import parser as dp
                    data_str = dp.parse(n["data"]).strftime("%d/%m/%Y")
                except Exception:
                    pass
            card_noticia("🏠", n["fonte"], data_str,
                         n["titulo"], n["resumo"], n["url"], "#6B8E7F")
    else:
        st.warning(L["sem_noticias"])

st.markdown("---")
st.caption(L["aviso"])
st.caption(L["rodape"])
