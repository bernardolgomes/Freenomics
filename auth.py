"""
auth.py · Freenomics
Autenticação e planos de subscrição, usando Supabase (Auth + tabela "profiles").

Planos possíveis em profiles.plan: "free", "premium", "admin".
- free: pode navegar e preencher todas as páginas, mas os resultados ficam bloqueados.
- premium: acesso completo (subscritor pago).
- admin: acesso completo (a tua conta).
"""

import streamlit as st

try:
    from supabase import create_client
except ImportError:
    create_client = None


# ── Traduções ──────────────────────────────────────────────────────────────
_PT, _EN, _FR, _DE, _ES = "🇵🇹 Português", "🇬🇧 English", "🇫🇷 Français", "🇩🇪 Deutsch", "🇪🇸 Español"

AUTH_T = {
    "not_configured_side": {
        _PT: "⚠️ Contas ainda não configuradas (falta ligar o Supabase).",
        _EN: "⚠️ Accounts not configured yet (Supabase is not connected).",
        _FR: "⚠️ Comptes pas encore configurés (Supabase non connecté).",
        _DE: "⚠️ Konten noch nicht konfiguriert (Supabase nicht verbunden).",
        _ES: "⚠️ Cuentas aún no configuradas (falta conectar Supabase).",
    },
    "not_configured_top": {
        _PT: "⚠️ Contas por configurar",
        _EN: "⚠️ Accounts not set up",
        _FR: "⚠️ Comptes à configurer",
        _DE: "⚠️ Konten nicht eingerichtet",
        _ES: "⚠️ Cuentas por configurar",
    },
    "plan_free": {
        _PT: "🔓 Gratuito", _EN: "🔓 Free", _FR: "🔓 Gratuit", _DE: "🔓 Kostenlos", _ES: "🔓 Gratuito",
    },
    "plan_premium": {
        _PT: "⭐ Premium", _EN: "⭐ Premium", _FR: "⭐ Premium", _DE: "⭐ Premium", _ES: "⭐ Premium",
    },
    "plan_admin": {
        _PT: "👑 Admin", _EN: "👑 Admin", _FR: "👑 Admin", _DE: "👑 Admin", _ES: "👑 Admin",
    },
    "logout": {
        _PT: "Sair", _EN: "Log out", _FR: "Se déconnecter", _DE: "Abmelden", _ES: "Cerrar sesión",
    },
    "login_expander": {
        _PT: "🔐 Entrar / Criar conta",
        _EN: "🔐 Log in / Sign up",
        _FR: "🔐 Se connecter / Créer un compte",
        _DE: "🔐 Anmelden / Konto erstellen",
        _ES: "🔐 Entrar / Crear cuenta",
    },
    "login_popover": {
        _PT: "🔐 Entrar", _EN: "🔐 Log in", _FR: "🔐 Connexion", _DE: "🔐 Anmelden", _ES: "🔐 Entrar",
    },
    "tab_login": {
        _PT: "Entrar", _EN: "Log in", _FR: "Connexion", _DE: "Anmelden", _ES: "Entrar",
    },
    "tab_signup": {
        _PT: "Criar conta", _EN: "Sign up", _FR: "Créer un compte", _DE: "Konto erstellen", _ES: "Crear cuenta",
    },
    "btn_google": {
        _PT: "Continuar com Google", _EN: "Continue with Google", _FR: "Continuer avec Google",
        _DE: "Weiter mit Google", _ES: "Continuar con Google",
    },
    "or_email": {
        _PT: "ou com email", _EN: "or with email", _FR: "ou avec e-mail",
        _DE: "oder mit E-Mail", _ES: "o con correo electrónico",
    },
    "email": {
        _PT: "Email", _EN: "Email", _FR: "E-mail", _DE: "E-Mail", _ES: "Correo electrónico",
    },
    "password": {
        _PT: "Password", _EN: "Password", _FR: "Mot de passe", _DE: "Passwort", _ES: "Contraseña",
    },
    "password_min": {
        _PT: "Password (mín. 6 caracteres)",
        _EN: "Password (min. 6 characters)",
        _FR: "Mot de passe (min. 6 caractères)",
        _DE: "Passwort (mind. 6 Zeichen)",
        _ES: "Contraseña (mín. 6 caracteres)",
    },
    "btn_login": {
        _PT: "Entrar", _EN: "Log in", _FR: "Se connecter", _DE: "Anmelden", _ES: "Entrar",
    },
    "btn_signup": {
        _PT: "Criar conta", _EN: "Sign up", _FR: "Créer un compte", _DE: "Konto erstellen", _ES: "Crear cuenta",
    },
    "err_login": {
        _PT: "Email ou password inválidos.",
        _EN: "Invalid email or password.",
        _FR: "E-mail ou mot de passe invalide.",
        _DE: "Ungültige E-Mail oder ungültiges Passwort.",
        _ES: "Correo electrónico o contraseña no válidos.",
    },
    "err_pw_short": {
        _PT: "A password precisa de pelo menos 6 caracteres.",
        _EN: "The password must have at least 6 characters.",
        _FR: "Le mot de passe doit contenir au moins 6 caractères.",
        _DE: "Das Passwort muss mindestens 6 Zeichen lang sein.",
        _ES: "La contraseña debe tener al menos 6 caracteres.",
    },
    "ok_signup": {
        _PT: "Conta criada! Verifica o teu email para confirmar (se pedido) e depois inicia sessão no separador 'Entrar'.",
        _EN: "Account created! Check your email to confirm it (if requested) and then log in on the 'Log in' tab.",
        _FR: "Compte créé ! Vérifie ton e-mail pour confirmer (si demandé), puis connecte-toi dans l'onglet 'Connexion'.",
        _DE: "Konto erstellt! Bestätige deine E-Mail (falls erforderlich) und melde dich dann im Tab 'Anmelden' an.",
        _ES: "¡Cuenta creada! Revisa tu correo para confirmar (si se pide) y luego inicia sesión en la pestaña 'Entrar'.",
    },
    "err_signup": {
        _PT: "Não foi possível criar a conta: {e}",
        _EN: "Could not create the account: {e}",
        _FR: "Impossible de créer le compte : {e}",
        _DE: "Das Konto konnte nicht erstellt werden: {e}",
        _ES: "No se pudo crear la cuenta: {e}",
    },
    "locked_title": {
        _PT: "🔒 Resultados disponíveis para subscritores",
        _EN: "🔒 Results available to subscribers",
        _FR: "🔒 Résultats disponibles pour les abonnés",
        _DE: "🔒 Ergebnisse für Abonnenten verfügbar",
        _ES: "🔒 Resultados disponibles para suscriptores",
    },
    "locked_body": {
        _PT: "Cria conta e subscreve para desbloqueares esta análise completa.",
        _EN: "Create an account and subscribe to unlock this full analysis.",
        _FR: "Crée un compte et abonne-toi pour débloquer cette analyse complète.",
        _DE: "Erstelle ein Konto und abonniere, um diese vollständige Analyse freizuschalten.",
        _ES: "Crea una cuenta y suscríbete para desbloquear este análisis completo.",
    },
}


def _t(key, **kw):
    """Devolve o texto de AUTH_T na língua atual (PT por defeito)."""
    lang = st.session_state.get("lang", _PT)
    d = AUTH_T[key]
    txt = d.get(lang) or d[_PT]
    return txt.format(**kw) if kw else txt


def _plan_labels():
    return {"free": _t("plan_free"), "premium": _t("plan_premium"), "admin": _t("plan_admin")}


def secret(name, default=None):
    """Lê um secret sem rebentar quando não existe ficheiro secrets.toml."""
    try:
        return st.secrets.get(name, default)
    except Exception:
        return default


@st.cache_resource
def get_client():
    """Cria (e reutiliza) o cliente Supabase a partir dos secrets. Devolve None se não configurado."""
    if create_client is None:
        return None
    url = secret("SUPABASE_URL")
    key = secret("SUPABASE_ANON_KEY")
    if not url or not key:
        return None
    return create_client(url, key)


def is_configured():
    return get_client() is not None


# ── Login com Google (st.login/OIDC) ─────────────────────────────
# A identidade vem do Google (st.user). O plano guarda-se na tabela "oauth_profiles"
# (chave: email), lida só no servidor com a chave service_role dos secrets.

def _plano_efetivo(profile):
    """Plano a aplicar, tendo em conta a data de validade (premium_until).
    'premium' com premium_until no passado passa a 'free'. Sem data = sem expiração.
    O 'admin' nunca expira."""
    if not profile:
        return "free"
    plano = profile.get("plan") or "free"
    ate = profile.get("premium_until")
    if plano == "premium" and ate:
        import datetime as _dt
        try:
            if _dt.date.fromisoformat(str(ate)[:10]) < _dt.date.today():
                return "free"
        except ValueError:
            pass
    return plano


@st.cache_resource
def get_service_client():
    url = secret("SUPABASE_URL")
    key = secret("SUPABASE_SERVICE_KEY")
    if create_client is None or not url or not key:
        return None
    return create_client(url, key)


def google_enabled():
    return bool(secret("auth")) and get_service_client() is not None and hasattr(st, "login")


def _google_email():
    try:
        if st.user.get("is_logged_in") and st.user.get("email"):
            return str(st.user.get("email")).lower()
    except Exception:
        pass
    return None


def _oauth_profile(email):
    client = get_service_client()
    try:
        res = client.table("oauth_profiles").select("*").eq("email", email).limit(1).execute()
        if res.data:
            return res.data[0]
        client.table("oauth_profiles").insert({"email": email, "plan": "free"}).execute()
    except Exception:
        pass
    return {"email": email, "plan": "free"}


def sync_google_login():
    """Se o visitante entrou com Google e ainda não temos sessão da app, cria-a."""
    if not google_enabled() or current_user():
        return
    email = _google_email()
    if email:
        prof = _oauth_profile(email)
        st.session_state["user"] = {"id": email, "email": email, "provider": "google"}
        st.session_state["user_plan"] = _plano_efetivo(prof)


def sign_up(email, password):
    client = get_client()
    return client.auth.sign_up({"email": email, "password": password})


def sign_in(email, password):
    client = get_client()
    return client.auth.sign_in_with_password({"email": email, "password": password})


def sign_out():
    user = st.session_state.get("user") or {}
    client = get_client()
    if client and user.get("provider") != "google":
        try:
            client.auth.sign_out()
        except Exception:
            pass
    st.session_state.pop("user", None)
    st.session_state.pop("user_plan", None)
    if user.get("provider") == "google":
        try:
            st.logout()  # limpa o cookie de sessão do Google e volta a correr a app
        except Exception:
            pass


def get_profile(user_id):
    client = get_client()
    try:
        res = client.table("profiles").select("*").eq("id", user_id).single().execute()
        return res.data
    except Exception:
        return None


def ensure_profile(user_id, email):
    """Vai buscar o perfil do utilizador; cria-o com plano 'free' se ainda não existir."""
    client = get_client()
    profile = get_profile(user_id)
    if profile is None:
        try:
            client.table("profiles").insert({"id": user_id, "email": email, "plan": "free"}).execute()
        except Exception:
            pass
        profile = {"id": user_id, "email": email, "plan": "free"}
    return profile


def current_user():
    return st.session_state.get("user")


def current_plan():
    return st.session_state.get("user_plan", "free")


def is_logged_in():
    return current_user() is not None


def has_full_access():
    """True se o utilizador tem acesso completo às funcionalidades (premium ou admin)."""
    return current_plan() in ("premium", "admin")


def refresh_plan(max_age_s=60):
    """Volta a ler o plano do Supabase (no máx. 1x por minuto), para apanhar
    upgrades/cancelamentos feitos pelo webhook da Stripe sem novo login."""
    import time
    user = current_user()
    if not user or not is_configured():
        return
    agora = time.time()
    if agora - st.session_state.get("_plan_checked", 0) < max_age_s:
        return
    st.session_state["_plan_checked"] = agora
    if user.get("provider") == "google":
        profile = _oauth_profile(user["email"]) if google_enabled() else None
    else:
        profile = get_profile(user["id"])
    if profile and profile.get("plan"):
        st.session_state["user_plan"] = _plano_efetivo(profile)


def checkout_url(kind):
    """URL do Stripe Payment Link ('monthly' ou 'yearly') com o utilizador associado.
    Devolve None se não estiver configurado ou se não houver sessão iniciada."""
    user = current_user()
    if not user:
        return None
    base = secret("STRIPE_LINK_MONTHLY" if kind == "monthly" else "STRIPE_LINK_YEARLY")
    if not base:
        return None
    import urllib.parse
    q = urllib.parse.urlencode({"client_reference_id": user["id"], "prefilled_email": user["email"]})
    return f"{base}{'&' if '?' in base else '?'}{q}"


def _login_form(suffix):
    """Separadores de login e registo; suffix distingue as keys entre sidebar e topo."""
    if google_enabled():
        st.button(_t("btn_google"), on_click=st.login, key=f"btn_google{suffix}",
                  use_container_width=True, icon=":material/login:")
        st.caption(_t("or_email"))
    tab_login, tab_signup = st.tabs([_t("tab_login"), _t("tab_signup")])

    with tab_login:
        email = st.text_input(_t("email"), key=f"login_email{suffix}")
        pw = st.text_input(_t("password"), type="password", key=f"login_pw{suffix}")
        if st.button(_t("btn_login"), key=f"btn_login{suffix}", use_container_width=True):
            try:
                res = sign_in(email, pw)
                profile = ensure_profile(res.user.id, email)
                st.session_state["user"] = {"id": res.user.id, "email": email}
                st.session_state["user_plan"] = _plano_efetivo(profile)
                st.rerun()
            except Exception:
                st.error(_t("err_login"))

    with tab_signup:
        email_s = st.text_input(_t("email"), key=f"signup_email{suffix}")
        pw_s = st.text_input(_t("password_min"), type="password", key=f"signup_pw{suffix}")
        if st.button(_t("btn_signup"), key=f"btn_signup{suffix}", use_container_width=True):
            if len(pw_s) < 6:
                st.error(_t("err_pw_short"))
            else:
                try:
                    sign_up(email_s, pw_s)
                    st.success(_t("ok_signup"))
                except Exception as e:
                    st.error(_t("err_signup", e=e))


def render_login_widget():
    """Widget de login/registo/sessão a colocar no topo da sidebar."""
    with st.sidebar:
        if not is_configured():
            st.caption(_t("not_configured_side"))
            st.markdown("---")
            return

        if is_logged_in():
            plano_labels = _plan_labels()
            st.markdown(f"👤 **{current_user()['email']}**")
            st.caption(plano_labels.get(current_plan(), current_plan()))
            if st.button(_t("logout"), use_container_width=True, key="btn_logout"):
                sign_out()
                st.rerun()
        else:
            with st.expander(_t("login_expander"), expanded=False):
                _login_form("")
        st.markdown("---")


def render_login_widget_top_right(in_container=False):
    """Widget de login/registo/sessão compacto, no canto superior direito de cada página."""
    st.markdown("""
    <style>
    div[data-testid="stPopover"] {
        display: flex;
        justify-content: flex-end;
    }
    </style>
    """, unsafe_allow_html=True)

    def _corpo():
        if not is_configured():
            st.caption(_t("not_configured_top"))
            return

        if is_logged_in():
            plano_labels = _plan_labels()
            rotulo = f"👤 {current_user()['email'].split('@')[0]}"
            with st.popover(rotulo, use_container_width=True):
                st.markdown(f"**{current_user()['email']}**")
                st.caption(plano_labels.get(current_plan(), current_plan()))
                if st.button(_t("logout"), use_container_width=True, key="btn_logout_top"):
                    sign_out()
                    st.rerun()
        else:
            with st.popover(_t("login_popover"), use_container_width=True):
                _login_form("_top")

    # in_container=True: já estamos dentro de uma coluna criada por quem chama
    if in_container:
        _corpo()
    else:
        _, col_right = st.columns([5, 1])
        with col_right:
            _corpo()


# O que o Premium desbloqueia, por contexto (3 pontos por língua)
_BENEFICIOS = {
    "generico": {
        _PT: ["Resultados completos e gráficos em todas as páginas", "Exportação de relatórios em PDF e Excel", "Comparação mês a mês da tua evolução"],
        _EN: ["Full results and charts on every page", "PDF and Excel report exports", "Month-to-month comparison of your progress"],
        _FR: ["Résultats et graphiques complets sur toutes les pages", "Export de rapports en PDF et Excel", "Comparaison mois par mois de ton évolution"],
        _DE: ["Vollständige Ergebnisse und Diagramme auf allen Seiten", "PDF- und Excel-Berichtsexport", "Monatsvergleich deiner Entwicklung"],
        _ES: ["Resultados y gráficos completos en todas las páginas", "Exportación de informes en PDF y Excel", "Comparación mes a mes de tu evolución"],
    },
    "orcamento": {
        _PT: ["Distribuição das despesas em gráfico", "Análise automática da tua taxa de poupança e de esforço", "Capacidade de investir pronta a usar nos Objetivos e no Simulador"],
        _EN: ["Expense breakdown chart", "Automatic analysis of your savings and effort rates", "Investing capacity ready to use in Goals and the Simulator"],
        _FR: ["Graphique de la répartition des dépenses", "Analyse automatique de ton taux d'épargne et d'effort", "Capacité d'investir prête pour les Objectifs et le Simulateur"],
        _DE: ["Diagramm der Ausgabenverteilung", "Automatische Analyse deiner Sparquote und Belastungsquote", "Investitionsfähigkeit direkt für Ziele und Simulator nutzbar"],
        _ES: ["Gráfico de la distribución de gastos", "Análisis automático de tu tasa de ahorro y de esfuerzo", "Capacidad de invertir lista para Objetivos y el Simulador"],
    },
    "objetivos": {
        _PT: ["Os 4 cenários de retorno comparados lado a lado", "Tempo estimado para cada objetivo e gráfico comparativo", "Insight automático sobre o melhor caminho"],
        _EN: ["All 4 return scenarios compared side by side", "Estimated time for each goal plus a comparison chart", "Automatic insight on the best path"],
        _FR: ["Les 4 scénarios de rendement comparés côte à côte", "Temps estimé pour chaque objectif et graphique comparatif", "Analyse automatique du meilleur chemin"],
        _DE: ["Alle 4 Renditeszenarien im direkten Vergleich", "Geschätzte Dauer je Ziel mit Vergleichsdiagramm", "Automatische Einschätzung des besten Wegs"],
        _ES: ["Los 4 escenarios de rentabilidad comparados", "Tiempo estimado por objetivo y gráfico comparativo", "Análisis automático del mejor camino"],
    },
    "patrimonio": {
        _PT: ["Gráficos da composição do teu património", "Comparação com fotografias anteriores (snapshots)", "Download da tua posição para acompanhar a evolução"],
        _EN: ["Charts of your net worth composition", "Comparison with previous snapshots", "Download your position to track progress"],
        _FR: ["Graphiques de la composition de ton patrimoine", "Comparaison avec des instantanés précédents", "Téléchargement de ta situation pour suivre l'évolution"],
        _DE: ["Diagramme zur Zusammensetzung deines Vermögens", "Vergleich mit früheren Momentaufnahmen", "Download deiner Position zur Verlaufskontrolle"],
        _ES: ["Gráficos de la composición de tu patrimonio", "Comparación con instantáneas anteriores", "Descarga tu posición para seguir la evolución"],
    },
    "analise": {
        _PT: ["Tabela de projeções e preço estimado por ano", "Preço-alvo com margem de segurança e gráfico", "Veredicto com checklist de 7 critérios"],
        _EN: ["Projection table and estimated price per year", "Target price with margin of safety and chart", "Verdict with a 7-criteria checklist"],
        _FR: ["Tableau de projections et prix estimé par an", "Prix cible avec marge de sécurité et graphique", "Verdict avec checklist de 7 critères"],
        _DE: ["Projektionstabelle und geschätzter Kurs je Jahr", "Zielkurs mit Sicherheitsmarge und Diagramm", "Fazit mit Checkliste aus 7 Kriterien"],
        _ES: ["Tabla de proyecciones y precio estimado por año", "Precio objetivo con margen de seguridad y gráfico", "Veredicto con checklist de 7 criterios"],
    },
    "carteira": {
        _PT: ["Gráficos de desempenho, correlação e drawdown", "Teste de stress, VaR e análise de risco completa", "Calendário e tabelas de dividendos"],
        _EN: ["Performance, correlation and drawdown charts", "Stress tests, VaR and full risk analysis", "Dividend calendar and tables"],
        _FR: ["Graphiques de performance, corrélation et drawdown", "Tests de stress, VaR et analyse de risque complète", "Calendrier et tableaux de dividendes"],
        _DE: ["Diagramme zu Performance, Korrelation und Drawdown", "Stresstests, VaR und vollständige Risikoanalyse", "Dividendenkalender und Tabellen"],
        _ES: ["Gráficos de rendimiento, correlación y drawdown", "Pruebas de estrés, VaR y análisis de riesgo completo", "Calendario y tablas de dividendos"],
    },
    "simular": {
        _PT: ["Gráfico de crescimento com marcos ao longo dos anos", "Valor final nominal e real (ajustado à inflação)", "Comparação de carteiras com métricas e análise automática"],
        _EN: ["Growth chart with milestones over the years", "Nominal and real final value (inflation-adjusted)", "Portfolio comparison with metrics and automatic analysis"],
        _FR: ["Graphique de croissance avec jalons au fil des ans", "Valeur finale nominale et réelle (ajustée à l'inflation)", "Comparaison de portefeuilles avec métriques et analyse automatique"],
        _DE: ["Wachstumsdiagramm mit Meilensteinen über die Jahre", "Nominaler und realer Endwert (inflationsbereinigt)", "Portfolio-Vergleich mit Kennzahlen und automatischer Analyse"],
        _ES: ["Gráfico de crecimiento con hitos a lo largo de los años", "Valor final nominal y real (ajustado a la inflación)", "Comparación de carteras con métricas y análisis automático"],
    },
    "exportar": {
        _PT: ["Relatório em PDF com tudo organizado, pronto a guardar", "Excel com folha Resumo e uma folha por secção", "Ficheiro com a data para comparares no mês seguinte"],
        _EN: ["Organized PDF report, ready to save", "Excel with a Summary sheet and one sheet per section", "Dated file so you can compare next month"],
        _FR: ["Rapport PDF organisé, prêt à conserver", "Excel avec une feuille Résumé et une feuille par section", "Fichier daté pour comparer le mois suivant"],
        _DE: ["Übersichtlicher PDF-Bericht zum Speichern", "Excel mit Zusammenfassung und einem Blatt je Abschnitt", "Datierte Datei für den Vergleich im nächsten Monat"],
        _ES: ["Informe en PDF organizado, listo para guardar", "Excel con hoja Resumen y una hoja por sección", "Archivo con fecha para comparar el mes siguiente"],
    },
    "comparar": {
        _PT: ["Carrega o Excel do mês passado e vê a evolução de cada métrica", "Variação em valor e em %, com cores (melhorou ou piorou)", "Inclui a comparação no teu novo relatório"],
        _EN: ["Upload last month's Excel and see how each metric changed", "Change in value and %, color-coded (improved or worsened)", "Include the comparison in your new report"],
        _FR: ["Charge l'Excel du mois dernier et vois l'évolution de chaque métrique", "Variation en valeur et en %, avec couleurs (amélioré ou dégradé)", "Inclus la comparaison dans ton nouveau rapport"],
        _DE: ["Lade das Excel vom Vormonat hoch und sieh die Entwicklung jeder Kennzahl", "Änderung in Wert und %, farblich (besser oder schlechter)", "Vergleich in den neuen Bericht aufnehmen"],
        _ES: ["Sube el Excel del mes pasado y mira la evolución de cada métrica", "Variación en valor y %, con colores (mejoró o empeoró)", "Incluye la comparación en tu nuevo informe"],
    },
}

_LOCK_UI = {
    "titulo": {_PT: "🔒 Desbloqueia com o Premium", _EN: "🔒 Unlock with Premium", _FR: "🔒 Débloque avec Premium",
               _DE: "🔒 Mit Premium freischalten", _ES: "🔒 Desbloquea con Premium"},
    "preco": {_PT: "Desde 4,99 €/mês, cancela quando quiseres", _EN: "From 4.99 €/month, cancel anytime",
              _FR: "Dès 4,99 €/mois, résiliable à tout moment", _DE: "Ab 4,99 €/Monat, jederzeit kündbar",
              _ES: "Desde 4,99 €/mes, cancela cuando quieras"},
    "cta": {_PT: "Ver planos", _EN: "See plans", _FR: "Voir les offres", _DE: "Pläne ansehen", _ES: "Ver planes"},
}


def render_locked_section(chave="generico", mensagem_extra=""):
    """Cartão de 'conteúdo bloqueado' com o que o Premium desbloqueia nesse contexto.
    chave: generico, orcamento, objetivos, patrimonio, analise, carteira, simular, exportar, comparar."""
    lang = st.session_state.get("lang", _PT)
    itens = _BENEFICIOS.get(chave, _BENEFICIOS["generico"]).get(lang) or _BENEFICIOS["generico"][_EN]
    lis = "".join(
        f'<li style="margin:4px 0;"><span style="color:#C29A4B;font-weight:800;">&#10003;</span> {i}</li>'
        for i in itens)
    extra = f'<p style="color:#C8D3DA;font-size:0.85rem;margin:8px 0 0 0;">{mensagem_extra}</p>' if mensagem_extra else ""
    st.markdown(f"""
    <div style="background:linear-gradient(135deg,#0E2A3D,#14355A);border-radius:14px;padding:22px 26px;border:1.5px dashed #C29A4B;margin:16px 0 8px 0;">
        <p style="color:#FAF8F3;font-size:1.15rem;font-weight:800;margin:0 0 10px 0;">{_LOCK_UI["titulo"].get(lang, _LOCK_UI["titulo"][_EN])}</p>
        <ul style="list-style:none;padding:0;margin:0;color:#E8EEF2;font-size:0.95rem;line-height:1.5;">{lis}</ul>
        <p style="color:#C29A4B;font-size:0.85rem;font-weight:700;margin:12px 0 0 0;">{_LOCK_UI["preco"].get(lang, _LOCK_UI["preco"][_EN])}</p>
        {extra}
    </div>
    """, unsafe_allow_html=True)
    paginas = st.session_state.get("_paginas") or {}
    if "precos" in paginas:
        try:
            st.page_link(paginas["precos"], label=_LOCK_UI["cta"].get(lang, _LOCK_UI["cta"][_EN]),
                         icon=":material/workspace_premium:", use_container_width=True)
        except Exception:
            pass
