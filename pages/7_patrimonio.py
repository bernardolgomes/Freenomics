import streamlit as st
import streamlit.components.v1 as components
import json
import plotly.graph_objects as go
from datetime import datetime
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
import pandas as pd
from utils import show_logo, demo_bar, next_step, editar_tabela, texto_limpo, numero_limpo, tabela_dica
import auth
from translations import CSS, FIX_DROPDOWNS_JS, PLOT_COLORS, COR_POSITIVO, COR_NEGATIVO, style_fig

st.markdown(CSS, unsafe_allow_html=True)
components.html(FIX_DROPDOWNS_JS, height=0)
lang = st.session_state.get("lang", "🇵🇹 Português")

LALL = {
    "🇵🇹 Português": {
        "titulo": "Valor de Património",
        "subtitulo": "Regista os teus ativos e passivos para acompanhar a evolução do teu património líquido ao longo do tempo.",
        "contas": "🏦 Contas Bancárias",
        "investimentos": "📈 Investimentos & Brokers",
        "reforma": "🏖️ Planos de Reforma",
        "imoveis": "🏠 Imóveis",
        "outros": "🚗 Outros Ativos",
        "passivos": "💳 Passivos & Dívidas",
        "nome_label": "Nome / Descrição",
        "valor_label": "Valor",
        "moeda_label": "Moeda",
        "btn_add": "➕ Adicionar",
        "btn_calcular": "💎 Calcular Património",
        "resumo_titulo": "💎 Resumo do Património",
        "total_ativos": "Total de Ativos",
        "total_passivos": "Total de Passivos",
        "patrimonio_liq": "Património Líquido",
        "dist_titulo": "Distribuição por categoria",
        "snap_titulo": "📅 Guardar / Comparar",
        "snap_desc": "Guarda um snapshot do teu património atual para comparar a evolução futura.",
        "btn_guardar": "💾 Guardar snapshot",
        "btn_upload": "📂 Carregar snapshot anterior",
        "upload_label": "Seleciona o ficheiro JSON de um snapshot anterior",
        "evolucao_titulo": "📈 Evolução desde o último snapshot",
        "data_anterior": "Data do snapshot anterior",
        "data_atual": "Data atual",
        "variacao": "Variação",
        "por_categoria": "Variação por categoria",
        "aviso": "Os valores são guardados localmente no teu dispositivo. Os teus dados não são partilhados.",
        "rodape": "Freenomics · Calculadora de Património Líquido",
        "passivos_nota": "Os passivos são subtraídos do total para calcular o património líquido.",
        "snapshot_nome": "freenomics_patrimonio",
        "categorias": ["🏦 Contas Bancárias", "📈 Investimentos & Brokers", "🏖️ Planos de Reforma", "🏠 Imóveis", "🚗 Outros Ativos"],
        "cat_keys": ["contas", "investimentos", "reforma", "imoveis", "outros"],
    },
    "🇬🇧 English": {
        "titulo": "Net Worth Tracker",
        "subtitulo": "Record your assets and liabilities to track the evolution of your net worth over time.",
        "contas": "🏦 Bank Accounts",
        "investimentos": "📈 Investments & Brokers",
        "reforma": "🏖️ Retirement Plans",
        "imoveis": "🏠 Real Estate",
        "outros": "🚗 Other Assets",
        "passivos": "💳 Liabilities & Debts",
        "nome_label": "Name / Description",
        "valor_label": "Value",
        "moeda_label": "Currency",
        "btn_add": "➕ Add",
        "btn_calcular": "💎 Calculate Net Worth",
        "resumo_titulo": "💎 Net Worth Summary",
        "total_ativos": "Total Assets",
        "total_passivos": "Total Liabilities",
        "patrimonio_liq": "Net Worth",
        "dist_titulo": "Distribution by category",
        "snap_titulo": "📅 Save / Compare",
        "snap_desc": "Save a snapshot of your current net worth to compare future evolution.",
        "btn_guardar": "💾 Save snapshot",
        "btn_upload": "📂 Load previous snapshot",
        "upload_label": "Select the JSON file from a previous snapshot",
        "evolucao_titulo": "📈 Evolution since last snapshot",
        "data_anterior": "Previous snapshot date",
        "data_atual": "Current date",
        "variacao": "Change",
        "por_categoria": "Change by category",
        "aviso": "Values are saved locally on your device. Your data is not shared.",
        "rodape": "Freenomics · Net Worth Calculator",
        "passivos_nota": "Liabilities are subtracted from the total to calculate net worth.",
        "snapshot_nome": "freenomics_networth",
        "categorias": ["🏦 Bank Accounts", "📈 Investments & Brokers", "🏖️ Retirement Plans", "🏠 Real Estate", "🚗 Other Assets"],
        "cat_keys": ["contas", "investimentos", "reforma", "imoveis", "outros"],
    },
    "🇫🇷 Français": {
        "titulo": "Patrimoine Net",
        "subtitulo": "Enregistrez vos actifs et passifs pour suivre l'évolution de votre patrimoine net.",
        "contas": "🏦 Comptes Bancaires",
        "investimentos": "📈 Investissements & Brokers",
        "reforma": "🏖️ Plans Retraite",
        "imoveis": "🏠 Immobilier",
        "outros": "🚗 Autres Actifs",
        "passivos": "💳 Passifs & Dettes",
        "nome_label": "Nom / Description",
        "valor_label": "Valeur",
        "moeda_label": "Devise",
        "btn_add": "➕ Ajouter",
        "btn_calcular": "💎 Calculer le Patrimoine",
        "resumo_titulo": "💎 Résumé du Patrimoine",
        "total_ativos": "Total des Actifs",
        "total_passivos": "Total des Passifs",
        "patrimonio_liq": "Patrimoine Net",
        "dist_titulo": "Répartition par catégorie",
        "snap_titulo": "📅 Sauvegarder / Comparer",
        "snap_desc": "Sauvegardez un instantané de votre patrimoine actuel pour comparer l'évolution future.",
        "btn_guardar": "💾 Sauvegarder",
        "btn_upload": "📂 Charger un instantané précédent",
        "upload_label": "Sélectionnez le fichier JSON d'un instantané précédent",
        "evolucao_titulo": "📈 Évolution depuis le dernier instantané",
        "data_anterior": "Date de l'instantané précédent",
        "data_atual": "Date actuelle",
        "variacao": "Variation",
        "por_categoria": "Variation par catégorie",
        "aviso": "Les valeurs sont sauvegardées localement sur votre appareil.",
        "rodape": "Freenomics · Calculateur de Patrimoine Net",
        "passivos_nota": "Les passifs sont soustraits du total pour calculer le patrimoine net.",
        "snapshot_nome": "freenomics_patrimoine",
        "categorias": ["🏦 Comptes Bancaires", "📈 Investissements & Brokers", "🏖️ Plans Retraite", "🏠 Immobilier", "🚗 Autres Actifs"],
        "cat_keys": ["contas", "investimentos", "reforma", "imoveis", "outros"],
    },
    "🇩🇪 Deutsch": {
        "titulo": "Vermögensrechner",
        "subtitulo": "Erfassen Sie Ihre Vermögenswerte und Schulden, um die Entwicklung Ihres Nettovermögens zu verfolgen.",
        "contas": "🏦 Bankkonten",
        "investimentos": "📈 Investitionen & Broker",
        "reforma": "🏖️ Rentenpläne",
        "imoveis": "🏠 Immobilien",
        "outros": "🚗 Sonstige Vermögenswerte",
        "passivos": "💳 Verbindlichkeiten & Schulden",
        "nome_label": "Name / Beschreibung",
        "valor_label": "Wert",
        "moeda_label": "Währung",
        "btn_add": "➕ Hinzufügen",
        "btn_calcular": "💎 Vermögen berechnen",
        "resumo_titulo": "💎 Vermögensübersicht",
        "total_ativos": "Gesamtvermögen",
        "total_passivos": "Gesamtschulden",
        "patrimonio_liq": "Nettovermögen",
        "dist_titulo": "Verteilung nach Kategorie",
        "snap_titulo": "📅 Speichern / Vergleichen",
        "snap_desc": "Speichern Sie einen Schnappschuss Ihres aktuellen Vermögens.",
        "btn_guardar": "💾 Schnappschuss speichern",
        "btn_upload": "📂 Vorherigen Schnappschuss laden",
        "upload_label": "Wählen Sie die JSON-Datei eines vorherigen Schnappschusses",
        "evolucao_titulo": "📈 Entwicklung seit dem letzten Schnappschuss",
        "data_anterior": "Datum des vorherigen Schnappschusses",
        "data_atual": "Aktuelles Datum",
        "variacao": "Veränderung",
        "por_categoria": "Veränderung nach Kategorie",
        "aviso": "Werte werden lokal auf Ihrem Gerät gespeichert. Ihre Daten werden nicht geteilt.",
        "rodape": "Freenomics · Nettovermögensrechner",
        "passivos_nota": "Verbindlichkeiten werden vom Gesamtvermögen abgezogen.",
        "snapshot_nome": "freenomics_vermoegen",
        "categorias": ["🏦 Bankkonten", "📈 Investitionen & Broker", "🏖️ Rentenpläne", "🏠 Immobilien", "🚗 Sonstige Vermögenswerte"],
        "cat_keys": ["contas", "investimentos", "reforma", "imoveis", "outros"],
    },
    "🇪🇸 Español": {
        "titulo": "Patrimonio Neto",
        "subtitulo": "Registra tus activos y pasivos para seguir la evolución de tu patrimonio neto a lo largo del tiempo.",
        "contas": "🏦 Cuentas Bancarias",
        "investimentos": "📈 Inversiones & Brokers",
        "reforma": "🏖️ Planes de Jubilación",
        "imoveis": "🏠 Inmuebles",
        "outros": "🚗 Otros Activos",
        "passivos": "💳 Pasivos & Deudas",
        "nome_label": "Nombre / Descripción",
        "valor_label": "Valor",
        "moeda_label": "Divisa",
        "btn_add": "➕ Añadir",
        "btn_calcular": "💎 Calcular Patrimonio",
        "resumo_titulo": "💎 Resumen del Patrimonio",
        "total_ativos": "Total de Activos",
        "total_passivos": "Total de Pasivos",
        "patrimonio_liq": "Patrimonio Neto",
        "dist_titulo": "Distribución por categoría",
        "snap_titulo": "📅 Guardar / Comparar",
        "snap_desc": "Guarda un instantáneo de tu patrimonio actual para comparar la evolución futura.",
        "btn_guardar": "💾 Guardar instantáneo",
        "btn_upload": "📂 Cargar instantáneo anterior",
        "upload_label": "Selecciona el archivo JSON de un instantáneo anterior",
        "evolucao_titulo": "📈 Evolución desde el último instantáneo",
        "data_anterior": "Fecha del instantáneo anterior",
        "data_atual": "Fecha actual",
        "variacao": "Variación",
        "por_categoria": "Variación por categoría",
        "aviso": "Los valores se guardan localmente en tu dispositivo. Tus datos no se comparten.",
        "rodape": "Freenomics · Calculadora de Patrimonio Neto",
        "passivos_nota": "Los pasivos se restan del total para calcular el patrimonio neto.",
        "snapshot_nome": "freenomics_patrimonio",
        "categorias": ["🏦 Cuentas Bancarias", "📈 Inversiones & Brokers", "🏖️ Planes de Jubilación", "🏠 Inmuebles", "🚗 Otros Activos"],
        "cat_keys": ["contas", "investimentos", "reforma", "imoveis", "outros"],
    },
}
L = LALL.get(lang, LALL["🇬🇧 English"])

EXTRA = {
    "🇵🇹 Português": {"ex_nome": "ex: Conta CGD", "eur_cat": "€ por categoria", "eur_var": "€ variação", "erro_ficheiro": "Erro ao ler o ficheiro"},
    "🇬🇧 English": {"ex_nome": "e.g. Savings account", "eur_cat": "€ by category", "eur_var": "€ change", "erro_ficheiro": "Error reading the file"},
    "🇫🇷 Français": {"ex_nome": "ex : Compte épargne", "eur_cat": "€ par catégorie", "eur_var": "€ variation", "erro_ficheiro": "Erreur de lecture du fichier"},
    "🇩🇪 Deutsch": {"ex_nome": "z. B. Sparkonto", "eur_cat": "€ pro Kategorie", "eur_var": "€ Veränderung", "erro_ficheiro": "Fehler beim Lesen der Datei"},
    "🇪🇸 Español": {"ex_nome": "ej: Cuenta de ahorro", "eur_cat": "€ por categoría", "eur_var": "€ variación", "erro_ficheiro": "Error al leer el archivo"},
}
LX = EXTRA.get(lang, EXTRA["🇬🇧 English"])

# ── CABEÇALHO ─────────────────────────────────────────────────
show_logo()
st.title(L["titulo"])
st.caption(L["subtitulo"])
demo_bar("patrimonio")

# ── INICIALIZAR SESSION STATE ─────────────────────────────────
cat_keys    = L["cat_keys"]
cat_labels  = L["categorias"]

COLS_PAT = ["nome", "valor", "moeda"]   # nomes internos (independentes da língua)


def _df_pat(items):
    """DataFrame base de uma categoria (colunas internas, tipos estáveis)."""
    df = pd.DataFrame(list(items), columns=COLS_PAT)
    df["nome"] = df["nome"].astype("object")
    df["valor"] = df["valor"].astype("float64")
    df["moeda"] = df["moeda"].astype("object")
    return df


for key in cat_keys + ["passivos"]:
    if f"pat_df_{key}" not in st.session_state:
        st.session_state[f"pat_df_{key}"] = _df_pat([{"nome": "", "valor": 0.0, "moeda": "EUR"}])

# Itens limpos de cada categoria (preenchido ao desenhar as tabelas, usado nos cálculos)
ITEMS = {}


def _limpar_itens(df):
    """Do DataFrame do editor para lista de dicts segura (sem NaN, sem negativos, moeda válida)."""
    itens = []
    for r in df.to_dict("records"):
        nome = texto_limpo(r.get("nome"))
        valor = numero_limpo(r.get("valor"))
        moeda = texto_limpo(r.get("moeda")).upper()
        if moeda not in ("EUR", "USD"):
            moeda = "EUR"
        if not nome and valor == 0.0:
            continue  # linha vazia
        itens.append({"nome": nome, "valor": valor, "moeda": moeda})
    return itens


# ── FUNÇÃO PARA RENDERIZAR UMA CATEGORIA ─────────────────────
def render_categoria(key, titulo, cor_borda="#C29A4B"):
    st.markdown(f"""
    <div style="border-left:4px solid {cor_borda};padding-left:12px;margin-bottom:8px;">
        <p style="color:#FAF8F3;font-size:1.1rem;font-weight:700;margin:0;">{titulo}</p>
    </div>""", unsafe_allow_html=True)

    editado = editar_tabela(
        f"pat_df_{key}", f"pat_ed_{key}",
        {
            "nome": st.column_config.TextColumn(L["nome_label"], help=LX["ex_nome"], width="large"),
            "valor": st.column_config.NumberColumn(L["valor_label"], min_value=0.0, step=100.0,
                                                   format="%.2f", default=0.0, width="medium"),
            "moeda": st.column_config.SelectboxColumn(L["moeda_label"], options=["EUR", "USD"],
                                                      default="EUR", width="small"),
        })
    ITEMS[key] = _limpar_itens(editado)

# ── FUNÇÃO PARA SOMAR UMA CATEGORIA ──────────────────────────
@st.cache_data(ttl=3600)
def get_eurusd_rate():
    try:
        import yfinance as yf
        fx = yf.download("EURUSD=X", period="1d", progress=False)
        close = fx["Close"]
        if hasattr(close, 'iloc'):
            import pandas as pd
            if isinstance(close, pd.DataFrame):
                close = close.iloc[:, 0]
            return float(close.squeeze().iloc[-1])
    except Exception:
        pass
    return 1.08

def total_categoria_eur(key):
    eurusd = get_eurusd_rate()
    usdeur = 1 / eurusd
    total = 0.0
    for item in ITEMS.get(key, []):
        v = item["valor"]
        if item["moeda"] == "USD":
            v = v * usdeur
        total += v
    return total

# ── FORMULÁRIO ────────────────────────────────────────────────
st.markdown("---")
tabela_dica()

# Ativos
for key, label in zip(cat_keys, cat_labels):
    render_categoria(key, label)
    st.markdown("")

st.markdown("---")

# Passivos
render_categoria("passivos", L["passivos"], cor_borda=COR_NEGATIVO)
st.caption(L["passivos_nota"])

st.markdown("---")

# Botão calcular
calcular = st.button(L["btn_calcular"], type="primary", use_container_width=True)

if not calcular and "pat_resultado" not in st.session_state:
    st.stop()

if calcular:
    totais = {key: total_categoria_eur(key) for key in cat_keys}
    totais["passivos"] = total_categoria_eur("passivos")
    st.session_state["pat_resultado"] = {
        "totais": totais,
        "data": datetime.today().strftime("%Y-%m-%d %H:%M"),
        "items": {key: [dict(x) for x in ITEMS.get(key, [])] for key in cat_keys + ["passivos"]},
    }

res = st.session_state.get("pat_resultado", {})
totais = res.get("totais", {})
data_atual = res.get("data", datetime.today().strftime("%Y-%m-%d %H:%M"))

total_ativos   = sum(totais.get(k, 0) for k in cat_keys)
total_passivos = totais.get("passivos", 0)
patrimonio     = total_ativos - total_passivos

def cor(v): return "#4CAF50" if v >= 0 else "#F44336"

# ── RESUMO ────────────────────────────────────────────────────
st.markdown("---")
st.subheader(L["resumo_titulo"])

c1, c2, c3 = st.columns(3)
def big_card(label, valor, cor_hex):
    return f"""<div style="background:#0E2A3D;border-radius:10px;padding:20px 24px;
        border-left:4px solid {cor_hex};margin-bottom:12px;">
        <p style="color:#C8D3DA;font-size:0.85rem;margin:0 0 6px 0;">{label}</p>
        <p style="color:{cor_hex};font-size:2rem;font-weight:700;margin:0;">€{valor:,.0f}</p>
    </div>"""

with c1: st.markdown(big_card(L["total_ativos"],   total_ativos,   "#C29A4B"), unsafe_allow_html=True)
with c2: st.markdown(big_card(L["total_passivos"], total_passivos, "#F44336"), unsafe_allow_html=True)
with c3: st.markdown(big_card(L["patrimonio_liq"], patrimonio,     cor(patrimonio)), unsafe_allow_html=True)

# Guarda o estado atual desta página para a página de Exportar reutilizar
st.session_state["export_patrimonio"] = {
    "total_ativos": total_ativos, "total_passivos": total_passivos,
    "patrimonio": patrimonio,
    "categorias": [(label, totais.get(k, 0)) for k, label in zip(cat_keys, cat_labels)],
    # Nomes das categorias em todas as línguas: o relatório usa a língua escolhida ao exportar
    "categorias_por_lang": {_lg: [(_Ll["categorias"][i], totais.get(k, 0)) for i, k in enumerate(cat_keys)]
                            for _lg, _Ll in LALL.items()},
    "data": data_atual,
}
# Património líquido para outras páginas (ex.: "Já tens poupado" nos Objetivos)
st.session_state["patrimonio_total"] = patrimonio

# ── GRÁFICOS (só para subscritores) ───────────────────────────
_full = auth.has_full_access()
if not _full:
    auth.render_locked_section("patrimonio")

col_pie, col_bar = st.columns(2) if _full else (None, None)

if _full:
  with col_pie:
    st.subheader(L["dist_titulo"])
    labels_pie = [L[k] for k in cat_keys if totais.get(k, 0) > 0]
    values_pie = [totais.get(k, 0) for k in cat_keys if totais.get(k, 0) > 0]
    cores = list(PLOT_COLORS[:5])
    if values_pie:
        # Cada categoria mantém a sua cor mesmo quando alguma está a zero
        cores_pie = [cores[i] for i, k in enumerate(cat_keys) if totais.get(k, 0) > 0]
        fig_pie = go.Figure(go.Pie(
            labels=labels_pie, values=values_pie,
            marker=dict(colors=cores_pie),
            textinfo="label+percent", hole=0.45, textposition="outside"))
        style_fig(fig_pie, height=360, legenda=False, margin=dict(l=40, r=40, t=30, b=30))
        st.plotly_chart(fig_pie, use_container_width=True)

  with col_bar:
    cores = list(PLOT_COLORS[:5])
    st.subheader(LX["eur_cat"])
    todas_cats   = cat_labels + [L["passivos"]]
    todas_values = [totais.get(k, 0) for k in cat_keys] + [totais.get("passivos", 0)]
    todas_cores  = cores[:len(cat_keys)] + [COR_NEGATIVO]
    fig_bar = go.Figure(go.Bar(
        x=todas_cats, y=todas_values,
        marker_color=todas_cores, opacity=0.92,
        text=[f"€{v:,.0f}" for v in todas_values], textposition="outside", cliponaxis=False))
    style_fig(fig_bar, height=360, legenda=False, yaxis_title="€",
              margin=dict(l=12, r=12, t=40, b=12))
    fig_bar.update_xaxes(tickangle=-25)
    st.plotly_chart(fig_bar, use_container_width=True)

# ── SNAPSHOT: GUARDAR (só para subscritores) ──────────────────
uploaded = None
if _full:
    st.markdown("---")
    st.subheader(L["snap_titulo"])
    st.caption(L["snap_desc"])

    snapshot_data = {
        "data": data_atual,
        "lingua": lang,
        "patrimonio_liquido": patrimonio,
        "total_ativos": total_ativos,
        "total_passivos": total_passivos,
        "totais_por_categoria": totais,
        "items": res.get("items", {}),
    }

    nome_ficheiro = f"{L['snapshot_nome']}_{data_atual[:10]}.json"
    st.download_button(
        label=L["btn_guardar"],
        data=json.dumps(snapshot_data, ensure_ascii=False, indent=2),
        file_name=nome_ficheiro,
        mime="application/json",
        use_container_width=True,
    )
    st.caption(f"💡 {L['aviso']}")

    # ── SNAPSHOT: COMPARAR ────────────────────────────────────
    st.markdown("---")
    uploaded = st.file_uploader(L["btn_upload"], type=["json"], label_visibility="visible")

if uploaded:
    try:
        anterior = json.loads(uploaded.read())
        pat_anterior = anterior.get("patrimonio_liquido", 0)
        totais_ant   = anterior.get("totais_por_categoria", {})
        data_ant     = anterior.get("data", "?")

        st.subheader(L["evolucao_titulo"])

        col_d1, col_d2, col_d3 = st.columns(3)
        variacao_total = patrimonio - pat_anterior
        variacao_pct   = (variacao_total / pat_anterior * 100) if pat_anterior != 0 else 0

        with col_d1:
            st.markdown(big_card(L["data_anterior"], pat_anterior, "#6B7280"), unsafe_allow_html=True)
            st.caption(f"📅 {data_ant}")
        with col_d2:
            st.markdown(big_card(L["data_atual"], patrimonio, "#C29A4B"), unsafe_allow_html=True)
            st.caption(f"📅 {data_atual}")
        with col_d3:
            st.markdown(big_card(L["variacao"],
                variacao_total, cor(variacao_total)), unsafe_allow_html=True)
            st.caption(f"{variacao_pct:+.1f}%")

        # Variação por categoria
        st.subheader(L["por_categoria"])
        cat_vars   = []
        cat_names  = []
        cat_colors = []
        for k, label in zip(cat_keys, cat_labels):
            atual_v = totais.get(k, 0)
            ant_v   = totais_ant.get(k, 0)
            diff    = atual_v - ant_v
            cat_vars.append(diff)
            cat_names.append(label)
            cat_colors.append(COR_POSITIVO if diff >= 0 else COR_NEGATIVO)

        fig_ev = go.Figure(go.Bar(
            x=cat_names, y=cat_vars,
            marker_color=cat_colors, opacity=0.92,
            text=[f"€{v:+,.0f}" for v in cat_vars],
            textposition="outside", cliponaxis=False))
        style_fig(fig_ev, height=400, legenda=False, yaxis_title=LX["eur_var"],
                  margin=dict(l=12, r=12, t=40, b=12))
        fig_ev.add_hline(y=0, line_color="rgba(250,248,243,0.45)", line_width=1)
        st.plotly_chart(fig_ev, use_container_width=True)

    except Exception as e:
        st.error(f"{LX['erro_ficheiro']}: {e}")

st.markdown("---")
next_step("patrimonio")

st.markdown("---")
st.caption(L["rodape"])
