"""
Glossário Freenomics (sem dependências de Streamlit, reutilizável em qualquer página).

Estrutura:
    GLOSSARIO[lingua][id_conceito] = {"nome": ..., "definicao": ..., "referencia": ...}
    CHAVE_CONCEITO[chave_do_resumo] -> id_conceito        (ex. "orcamento.taxa_poupanca")
    SECAO_CONCEITOS[secao] -> [id_conceito, ...]          (conceitos que aparecem em cada secção)
    avaliar(chave, valor, contexto=None) -> "bom" | "atencao" | "mau" | None

As línguas são as chaves usadas em st.session_state["lang"].
Os limiares são orientações simples e educativas, não aconselhamento financeiro.
"""

import math

LINGUAS = ("🇵🇹 Português", "🇬🇧 English", "🇫🇷 Français", "🇩🇪 Deutsch", "🇪🇸 Español")

# Rótulos do estado, por língua
ESTADOS = {
    "🇵🇹 Português": {"bom": "Bom", "atencao": "Atenção", "mau": "Mau"},
    "🇬🇧 English":   {"bom": "Good", "atencao": "Watch", "mau": "Poor"},
    "🇫🇷 Français":  {"bom": "Bon", "atencao": "Attention", "mau": "Mauvais"},
    "🇩🇪 Deutsch":   {"bom": "Gut", "atencao": "Achtung", "mau": "Schlecht"},
    "🇪🇸 Español":   {"bom": "Bueno", "atencao": "Atención", "mau": "Malo"},
}

# Cores sugeridas por estado (preenchimento claro, texto escuro), em hexadecimal sem "#"
CORES_ESTADO = {
    "bom":     {"fundo": "C8E6C9", "texto": "1B5E20"},
    "atencao": {"fundo": "FFF3C4", "texto": "7A5B00"},
    "mau":     {"fundo": "F8C9C4", "texto": "8E1B10"},
}

S_P = "10.7"  # retorno médio anual do S&P 500 a longo prazo (%)


def _loc(s, i):
    """Troca o ponto decimal por vírgula em todas as línguas menos o inglês."""
    return s if i == 1 else s.replace(".", ",")


def _ref(bom, atencao, mau):
    """Texto de referência 'Bom: ... | Atenção: ... | Mau: ...' nas 5 línguas (valores neutros em língua)."""
    out = []
    for i, lang in enumerate(LINGUAS):
        e = ESTADOS[lang]
        out.append(f"{e['bom']}: {_loc(bom, i)}  |  {e['atencao']}: {_loc(atencao, i)}  |  {e['mau']}: {_loc(mau, i)}")
    return tuple(out)


GLOSSARIO = {lang: {} for lang in LINGUAS}


def _c(cid, nome, definicao, referencia):
    """Regista um conceito. Cada argumento é um tuplo de 5 textos, pela ordem de LINGUAS."""
    for i, lang in enumerate(LINGUAS):
        GLOSSARIO[lang][cid] = {"nome": nome[i], "definicao": definicao[i], "referencia": referencia[i]}


# ── ORÇAMENTO ────────────────────────────────────────────────
_c("rendimento_total",
   ("Rendimento total", "Total income", "Revenu total", "Gesamteinkommen", "Ingresos totales"),
   ("Dinheiro que entra por mês, depois de impostos, vindo do salário e de outras fontes.",
    "Money that comes in each month after tax, from salary and other sources.",
    "Argent qui entre chaque mois après impôts, issu du salaire et d'autres sources.",
    "Geld, das jeden Monat nach Steuern eingeht, aus Gehalt und anderen Quellen.",
    "Dinero que entra cada mes después de impuestos, del salario y otras fuentes."),
   ("Sem valor ideal. O que importa é compará-lo com as despesas.",
    "No ideal value. What matters is how it compares with your expenses.",
    "Pas de valeur idéale. L'important est de le comparer aux dépenses.",
    "Kein Idealwert. Wichtig ist der Vergleich mit den Ausgaben.",
    "Sin valor ideal. Lo importante es compararlo con los gastos."))

_c("despesas_totais",
   ("Despesas totais", "Total expenses", "Dépenses totales", "Gesamtausgaben", "Gastos totales"),
   ("Tudo o que gastas por mês: casa, comida, transportes, lazer e outros.",
    "Everything you spend each month: housing, food, transport, leisure and more.",
    "Tout ce que vous dépensez chaque mois : logement, nourriture, transports, loisirs, etc.",
    "Alles, was Sie jeden Monat ausgeben: Wohnen, Essen, Verkehr, Freizeit und mehr.",
    "Todo lo que gastas cada mes: vivienda, comida, transporte, ocio y más."),
   ("Sem valor ideal. Convém ficar até 70% do rendimento.",
    "No ideal value. Ideally stay at or below 70% of income.",
    "Pas de valeur idéale. Idéalement, rester à 70 % du revenu ou moins.",
    "Kein Idealwert. Idealerweise höchstens 70 % des Einkommens.",
    "Sin valor ideal. Conviene quedarse en un 70 % del ingreso o menos."))

_c("capacidade_mensal",
   ("Capacidade de investir por mês", "Investing capacity per month", "Capacité d'investir par mois",
    "Investitionsfähigkeit pro Monat", "Capacidad de invertir al mes"),
   ("Dinheiro que sobra por mês depois das despesas, disponível para poupar ou investir.",
    "Money left over each month after expenses, available to save or invest.",
    "Argent qui reste chaque mois après les dépenses, disponible pour épargner ou investir.",
    "Geld, das nach den Ausgaben jeden Monat übrig bleibt und zum Sparen oder Investieren dient.",
    "Dinero que sobra cada mes tras los gastos, disponible para ahorrar o invertir."),
   _ref("> 0 €", "0 €", "< 0 €"))

_c("taxa_esforco",
   ("Taxa de esforço", "Expense ratio", "Taux d'effort", "Ausgabenquote", "Tasa de esfuerzo"),
   ("Parte do rendimento que vai para despesas (despesas a dividir pelo rendimento).",
    "Share of income that goes to expenses (expenses divided by income).",
    "Part du revenu consacrée aux dépenses (dépenses divisées par le revenu).",
    "Anteil des Einkommens, der für Ausgaben draufgeht (Ausgaben geteilt durch Einkommen).",
    "Parte del ingreso que se va en gastos (gastos divididos entre ingresos)."),
   _ref("≤ 70%", "70-85%", "> 85%"))

_c("taxa_poupanca",
   ("Taxa de poupança", "Savings rate", "Taux d'épargne", "Sparquote", "Tasa de ahorro"),
   ("Parte do rendimento que consegues guardar ou investir.",
    "Share of income that you manage to save or invest.",
    "Part du revenu que vous parvenez à épargner ou investir.",
    "Anteil des Einkommens, den Sie sparen oder investieren können.",
    "Parte del ingreso que consigues ahorrar o invertir."),
   _ref("≥ 20%", "10-20%", "< 10%"))

# ── PATRIMÓNIO ───────────────────────────────────────────────
_c("ativos_totais",
   ("Total de ativos", "Total assets", "Total des actifs", "Gesamtvermögen (Aktiva)", "Total de activos"),
   ("Tudo o que tens e tem valor: poupanças, investimentos, casa, carro.",
    "Everything you own that has value: savings, investments, home, car.",
    "Tout ce que vous possédez et qui a de la valeur : épargne, placements, logement, voiture.",
    "Alles, was Sie besitzen und das Wert hat: Ersparnisse, Anlagen, Haus, Auto.",
    "Todo lo que tienes y tiene valor: ahorros, inversiones, casa, coche."),
   ("Sem valor ideal. Convém que cresça ao longo do tempo e seja bem superior aos passivos.",
    "No ideal value. It should grow over time and stay well above your liabilities.",
    "Pas de valeur idéale. Il doit croître avec le temps et rester bien au-dessus des passifs.",
    "Kein Idealwert. Er sollte mit der Zeit wachsen und deutlich über den Schulden liegen.",
    "Sin valor ideal. Debe crecer con el tiempo y estar muy por encima de los pasivos."))

_c("passivos_totais",
   ("Total de passivos", "Total liabilities", "Total des passifs", "Gesamtschulden", "Total de pasivos"),
   ("Tudo o que deves: crédito à habitação, crédito pessoal, cartões.",
    "Everything you owe: mortgage, personal loans, credit cards.",
    "Tout ce que vous devez : crédit immobilier, crédit personnel, cartes.",
    "Alles, was Sie schulden: Hypothek, Privatkredite, Kreditkarten.",
    "Todo lo que debes: hipoteca, préstamos personales, tarjetas."),
   tuple(
       f"{ESTADOS[l]['bom']}: ≤ 30% {t}  |  {ESTADOS[l]['atencao']}: 30-50% {t}  |  {ESTADOS[l]['mau']}: > 50% {t}"
       for l, t in zip(LINGUAS, ("dos ativos", "of assets", "des actifs", "des Vermögens", "de los activos"))))

_c("patrimonio_liquido",
   ("Património líquido", "Net worth", "Patrimoine net", "Nettovermögen", "Patrimonio neto"),
   ("O que realmente é teu: ativos menos passivos.",
    "What is really yours: assets minus liabilities.",
    "Ce qui est vraiment à vous : actifs moins passifs.",
    "Was wirklich Ihnen gehört: Vermögen minus Schulden.",
    "Lo que realmente es tuyo: activos menos pasivos."),
   _ref("> 0 €", "0 €", "< 0 €"))

_c("divida_capital",
   ("Rácio dívida/património (empresas)", "Debt-to-equity ratio (companies)",
    "Ratio dette/capitaux propres (entreprises)", "Verschuldungsgrad (Unternehmen)",
    "Ratio deuda/patrimonio (empresas)"),
   ("Compara o que a empresa deve com o dinheiro que é dos acionistas. Mais dívida significa mais risco.",
    "Compares what a company owes with the money that belongs to shareholders. More debt means more risk.",
    "Compare ce que l'entreprise doit à l'argent des actionnaires. Plus de dette signifie plus de risque.",
    "Vergleicht die Schulden eines Unternehmens mit dem Geld der Aktionäre. Mehr Schulden bedeuten mehr Risiko.",
    "Compara lo que la empresa debe con el dinero de los accionistas. Más deuda significa más riesgo."),
   _ref("< 1", "1-2", "> 2") )

# ── OBJETIVOS ────────────────────────────────────────────────
_c("progresso_objetivos",
   ("Progresso dos objetivos", "Goal progress", "Progrès des objectifs", "Zielfortschritt", "Progreso de los objetivos"),
   ("Percentagem média do valor-alvo dos teus objetivos que já foi alcançada.",
    "Average share of your goals' target amounts already reached.",
    "Part moyenne du montant cible de vos objectifs déjà atteinte.",
    "Durchschnittlicher Anteil der Zielbeträge, der schon erreicht ist.",
    "Porcentaje medio del importe objetivo que ya has alcanzado."),
   tuple(
       f"{ESTADOS[l]['bom']}: ≥ 50%  |  {ESTADOS[l]['atencao']}: < 50% ({t})"
       for l, t in zip(LINGUAS, ("normal no início", "normal at the start", "normal au début",
                                  "am Anfang normal", "normal al principio"))))

_c("alocacao_mensal",
   ("Alocação mensal total", "Total monthly allocation", "Allocation mensuelle totale",
    "Gesamte monatliche Zuweisung", "Asignación mensual total"),
   ("Soma do que reservas por mês para todos os objetivos.",
    "Sum of what you set aside each month for all your goals.",
    "Somme de ce que vous mettez de côté chaque mois pour tous vos objectifs.",
    "Summe dessen, was Sie jeden Monat für alle Ziele zurücklegen.",
    "Suma de lo que reservas cada mes para todos tus objetivos."),
   ("Sem valor ideal. Não deve ultrapassar a tua capacidade de investir por mês.",
    "No ideal value. It should not exceed your monthly investing capacity.",
    "Pas de valeur idéale. Elle ne doit pas dépasser votre capacité d'investir mensuelle.",
    "Kein Idealwert. Sie sollte Ihre monatliche Investitionsfähigkeit nicht übersteigen.",
    "Sin valor ideal. No debe superar tu capacidad de invertir al mes."))

# ── CARTEIRA ─────────────────────────────────────────────────
_c("retorno",
   ("Retorno", "Return", "Rendement", "Rendite", "Rentabilidad"),
   ("Quanto o investimento subiu ou desceu no período escolhido.",
    "How much the investment rose or fell over the chosen period.",
    "De combien le placement a monté ou baissé sur la période choisie.",
    "Um wie viel die Anlage im gewählten Zeitraum gestiegen oder gefallen ist.",
    "Cuánto subió o bajó la inversión en el periodo elegido."),
   tuple(
       f"{ESTADOS[l]['bom']}: ≥ {_loc(S_P, i)}%  |  {ESTADOS[l]['atencao']}: 0-{_loc(S_P, i)}%  |  {ESTADOS[l]['mau']}: < 0%  ({t})"
       for i, (l, t) in enumerate(zip(LINGUAS, (
           "10,7% é a média anual do S&P 500; depende do período",
           "10.7% is the S&P 500 yearly average; depends on the period",
           "10,7 % est la moyenne annuelle du S&P 500 ; dépend de la période",
           "10,7 % ist der Jahresdurchschnitt des S&P 500; abhängig vom Zeitraum",
           "10,7 % es la media anual del S&P 500; depende del periodo")))))

_c("volatilidade",
   ("Volatilidade anual", "Annual volatility", "Volatilité annuelle", "Jährliche Volatilität", "Volatilidad anual"),
   ("Mede o quanto o preço oscila ao longo de um ano. Mais oscilação, mais incerteza.",
    "Measures how much the price swings over a year. More swings mean more uncertainty.",
    "Mesure l'ampleur des variations du prix sur un an. Plus de variations, plus d'incertitude.",
    "Misst, wie stark der Preis über ein Jahr schwankt. Mehr Schwankung bedeutet mehr Unsicherheit.",
    "Mide cuánto oscila el precio a lo largo de un año. Más oscilación, más incertidumbre."),
   _ref("< 10%", "10-20%", "> 20%"))

_c("max_drawdown",
   ("Max Drawdown", "Max Drawdown", "Drawdown maximal", "Max. Drawdown", "Max Drawdown"),
   ("A maior queda desde um máximo até ao mínimo seguinte, no período.",
    "The biggest fall from a peak to the next low during the period.",
    "La plus forte baisse entre un sommet et le creux suivant sur la période.",
    "Der stärkste Rückgang von einem Höchststand bis zum nächsten Tiefpunkt im Zeitraum.",
    "La mayor caída desde un máximo hasta el mínimo siguiente en el periodo."),
   _ref("> -20%", "-20% / -40%", "< -40%"))

_c("sharpe",
   ("Rácio de Sharpe", "Sharpe ratio", "Ratio de Sharpe", "Sharpe-Ratio", "Ratio de Sharpe"),
   ("Retorno obtido por cada unidade de risco assumida. Quanto mais alto, melhor.",
    "Return earned for each unit of risk taken. The higher, the better.",
    "Rendement obtenu pour chaque unité de risque prise. Plus il est élevé, mieux c'est.",
    "Rendite pro eingegangener Risikoeinheit. Je höher, desto besser.",
    "Rentabilidad obtenida por cada unidad de riesgo asumida. Cuanto más alto, mejor."),
   _ref("> 1", "0-1", "< 0"))

_c("correlacao",
   ("Correlação", "Correlation", "Corrélation", "Korrelation", "Correlación"),
   ("Indica se dois ativos sobem e descem ao mesmo tempo (de -1 a 1).",
    "Shows whether two assets rise and fall together (from -1 to 1).",
    "Indique si deux actifs montent et baissent ensemble (de -1 à 1).",
    "Zeigt, ob zwei Anlagen gleichzeitig steigen und fallen (von -1 bis 1).",
    "Indica si dos activos suben y bajan a la vez (de -1 a 1)."),
   _ref("< 0.3", "0.3-0.7", "> 0.7"))

# ── RISCO ────────────────────────────────────────────────────
_c("var",
   ("VaR 95% por dia", "VaR 95% per day", "VaR 95 % par jour", "VaR 95 % pro Tag", "VaR 95 % al día"),
   ("Perda diária que só deve ser ultrapassada em 5% dos dias. Aparece como valor negativo.",
    "Daily loss that should only be exceeded on 5% of days. Shown as a negative number.",
    "Perte quotidienne qui ne devrait être dépassée que 5 % des jours. Affichée en valeur négative.",
    "Tagesverlust, der nur an 5 % der Tage überschritten werden sollte. Wird als negative Zahl gezeigt.",
    "Pérdida diaria que solo debería superarse el 5 % de los días. Se muestra como valor negativo."),
   _ref("≥ -2%", "-2% / -3.5%", "< -3.5%"))

_c("stress",
   ("Cenários de stress", "Stress scenarios", "Scénarios de stress", "Stressszenarien", "Escenarios de estrés"),
   ("Simulam o que acontece ao teu capital numa queda forte do mercado, como em 2008 ou 2020.",
    "Simulate what happens to your capital in a sharp market fall, like 2008 or 2020.",
    "Simulent ce qui arrive à votre capital lors d'une forte chute du marché, comme en 2008 ou 2020.",
    "Simulieren, was mit Ihrem Kapital bei einem starken Markteinbruch passiert, wie 2008 oder 2020.",
    "Simulan qué le pasa a tu capital en una fuerte caída del mercado, como en 2008 o 2020."),
   ("Sem valor único. Pergunta a ti próprio se aguentavas a perda do pior cenário sem vender.",
    "No single value. Ask yourself whether you could bear the worst-case loss without selling.",
    "Pas de valeur unique. Demandez-vous si vous supporteriez la perte du pire scénario sans vendre.",
    "Kein einzelner Wert. Fragen Sie sich, ob Sie den Verlust im schlimmsten Fall ohne Verkauf aushalten würden.",
    "Sin valor único. Pregúntate si aguantarías la pérdida del peor escenario sin vender."))

# ── DIVIDENDOS ───────────────────────────────────────────────
_c("dividend_yield",
   ("Dividend yield", "Dividend yield", "Rendement du dividende", "Dividendenrendite", "Rentabilidad por dividendo"),
   ("Dividendos anuais em percentagem do preço da ação.",
    "Yearly dividends as a percentage of the share price.",
    "Dividendes annuels en pourcentage du prix de l'action.",
    "Jährliche Dividenden in Prozent des Aktienkurses.",
    "Dividendos anuales como porcentaje del precio de la acción."),
   tuple(
       f"{ESTADOS[l]['bom']}: 2-5%  |  {ESTADOS[l]['atencao']}: < 2% / 5-8%  |  {ESTADOS[l]['mau']}: > 8% ({t})"
       for l, t in zip(LINGUAS, ("pode não ser sustentável", "may not be sustainable", "peut ne pas être durable",
                                  "möglicherweise nicht nachhaltig", "puede no ser sostenible"))))

# ── SIMULADOR ────────────────────────────────────────────────
_c("total_investido",
   ("Total investido", "Total invested", "Total investi", "Gesamt investiert", "Total invertido"),
   ("Soma do investimento inicial com todas as contribuições mensais.",
    "Initial investment plus all monthly contributions.",
    "Investissement initial plus toutes les contributions mensuelles.",
    "Anfangsinvestition plus alle monatlichen Beiträge.",
    "Inversión inicial más todas las aportaciones mensuales."),
   ("Sem valor ideal. A diferença para o valor final é o ganho.",
    "No ideal value. The gap to the final value is your gain.",
    "Pas de valeur idéale. L'écart avec la valeur finale est votre gain.",
    "Kein Idealwert. Der Abstand zum Endwert ist Ihr Gewinn.",
    "Sin valor ideal. La diferencia con el valor final es tu ganancia."))

_c("valor_final",
   ("Valor final (nominal)", "Final value (nominal)", "Valeur finale (nominale)", "Endwert (nominal)", "Valor final (nominal)"),
   ("Valor estimado no fim do horizonte, sem descontar a inflação.",
    "Estimated value at the end of the horizon, without adjusting for inflation.",
    "Valeur estimée à la fin de l'horizon, sans tenir compte de l'inflation.",
    "Geschätzter Wert am Ende des Zeitraums, ohne Inflationsbereinigung.",
    "Valor estimado al final del horizonte, sin descontar la inflación."),
   ("Sem valor ideal. Compara sempre com o valor real.",
    "No ideal value. Always compare with the real value.",
    "Pas de valeur idéale. Comparez toujours avec la valeur réelle.",
    "Kein Idealwert. Vergleichen Sie ihn immer mit dem realen Wert.",
    "Sin valor ideal. Compáralo siempre con el valor real."))

_c("valor_real",
   ("Valor final (real)", "Final value (real)", "Valeur finale (réelle)", "Endwert (real)", "Valor final (real)"),
   ("Valor final ajustado à inflação, isto é, o poder de compra que terás.",
    "Final value adjusted for inflation, that is, the purchasing power you will have.",
    "Valeur finale ajustée de l'inflation, c'est-à-dire le pouvoir d'achat que vous aurez.",
    "Endwert, inflationsbereinigt, also die Kaufkraft, die Sie haben werden.",
    "Valor final ajustado a la inflación, es decir, el poder adquisitivo que tendrás."),
   ("Sem valor ideal. Quanto mais perto do nominal, menor o efeito da inflação.",
    "No ideal value. The closer to the nominal value, the smaller the effect of inflation.",
    "Pas de valeur idéale. Plus il est proche du nominal, plus l'effet de l'inflation est faible.",
    "Kein Idealwert. Je näher am Nominalwert, desto geringer der Inflationseffekt.",
    "Sin valor ideal. Cuanto más cerca del nominal, menor el efecto de la inflación."))

_c("juro_composto",
   ("Juro composto", "Compound interest", "Intérêts composés", "Zinseszins", "Interés compuesto"),
   ("Juros que também rendem juros. Com o tempo, o efeito cresce cada vez mais depressa.",
    "Interest that earns interest too. Over time the effect grows faster and faster.",
    "Intérêts qui rapportent eux-mêmes des intérêts. Avec le temps, l'effet s'accélère.",
    "Zinsen, die selbst wieder Zinsen bringen. Mit der Zeit wächst der Effekt immer schneller.",
    "Intereses que también generan intereses. Con el tiempo el efecto crece cada vez más rápido."),
   ("Regra dos 72: com 7% ao ano, o capital duplica em cerca de 10 anos.",
    "Rule of 72: at 7% a year, capital doubles in about 10 years.",
    "Règle de 72 : à 7 % par an, le capital double en environ 10 ans.",
    "72er-Regel: Bei 7 % pro Jahr verdoppelt sich das Kapital in etwa 10 Jahren.",
    "Regla del 72: al 7 % anual, el capital se duplica en unos 10 años."))

_c("inflacao",
   ("Inflação", "Inflation", "Inflation", "Inflation", "Inflación"),
   ("Subida geral dos preços, que reduz o poder de compra do dinheiro.",
    "General rise in prices, which reduces what your money can buy.",
    "Hausse générale des prix, qui réduit le pouvoir d'achat de l'argent.",
    "Allgemeiner Preisanstieg, der die Kaufkraft des Geldes senkt.",
    "Subida general de los precios, que reduce el poder adquisitivo del dinero."),
   tuple(
       f"{ESTADOS[l]['bom']}: ≤ 2%  |  {ESTADOS[l]['atencao']}: 2-4%  |  {ESTADOS[l]['mau']}: > 4%  ({t})"
       for l, t in zip(LINGUAS, ("2% é a meta do BCE", "2% is the ECB target", "2 % est l'objectif de la BCE",
                                  "2 % ist das Ziel der EZB", "2 % es el objetivo del BCE"))))

# ── ANÁLISE DE AÇÃO ──────────────────────────────────────────
_c("retorno_esperado",
   ("Retorno anual esperado", "Expected annual return", "Rendement annuel attendu",
    "Erwartete Jahresrendite", "Rentabilidad anual esperada"),
   ("Retorno por ano que se espera de um investimento, incluindo dividendos, segundo as projeções.",
    "Yearly return expected from an investment, dividends included, according to the projections.",
    "Rendement annuel attendu d'un placement, dividendes inclus, selon les projections.",
    "Jährlich erwartete Rendite einer Anlage, inklusive Dividenden, laut den Prognosen.",
    "Rentabilidad anual esperada de una inversión, con dividendos, según las proyecciones."),
   tuple(
       f"{ESTADOS[l]['bom']}: ≥ {_loc(S_P, i)}% (S&P 500)  |  {ESTADOS[l]['atencao']}: 6-{_loc(S_P, i)}%  |  {ESTADOS[l]['mau']}: < 6%"
       for i, l in enumerate(LINGUAS)))

_c("pontuacao",
   ("Pontuação da análise", "Analysis score", "Score de l'analyse", "Analysepunktzahl", "Puntuación del análisis"),
   ("Quantos dos 7 critérios da análise de ação são cumpridos.",
    "How many of the 7 criteria of the stock analysis are met.",
    "Combien des 7 critères de l'analyse de l'action sont remplis.",
    "Wie viele der 7 Kriterien der Aktienanalyse erfüllt sind.",
    "Cuántos de los 7 criterios del análisis de la acción se cumplen."),
   _ref("5-7", "3-4", "0-2"))

_c("margem_liquida",
   ("Margem líquida", "Net margin", "Marge nette", "Nettomarge", "Margen neto"),
   ("Percentagem das vendas que fica como lucro depois de todos os custos.",
    "Percentage of sales left as profit after all costs.",
    "Pourcentage des ventes qui reste en bénéfice après tous les coûts.",
    "Prozentsatz des Umsatzes, der nach allen Kosten als Gewinn bleibt.",
    "Porcentaje de las ventas que queda como beneficio tras todos los costes."),
   tuple(
       f"{_ref('> 15%', '5-15%', '< 5%')[i]}  ({t})"
       for i, t in enumerate(("varia por setor", "varies by sector", "varie selon le secteur",
                              "je nach Branche unterschiedlich", "varía según el sector"))))

_c("pe",
   ("P/E (preço/lucro)", "P/E (price/earnings)", "P/E (cours/bénéfice)", "KGV (Kurs-Gewinn-Verhältnis)", "P/E (precio/beneficio)"),
   ("Quantos anos de lucro estás a pagar pela ação. Preço da ação a dividir pelo lucro por ação.",
    "How many years of profit you pay for the share. Share price divided by earnings per share.",
    "Combien d'années de bénéfices vous payez pour l'action. Cours divisé par le bénéfice par action.",
    "Wie viele Jahresgewinne Sie für die Aktie zahlen. Aktienkurs geteilt durch Gewinn je Aktie.",
    "Cuántos años de beneficio pagas por la acción. Precio de la acción dividido entre el beneficio por acción."),
   tuple(
       f"{_ref('≤ 15', '15-25', '> 25')[i]}  ({t})"
       for i, t in enumerate(("varia por setor e crescimento", "varies by sector and growth",
                              "varie selon le secteur et la croissance", "abhängig von Branche und Wachstum",
                              "varía según el sector y el crecimiento"))))

_c("eps",
   ("EPS (lucro por ação)", "EPS (earnings per share)", "BPA (bénéfice par action)", "EPS (Gewinn je Aktie)", "BPA (beneficio por acción)"),
   ("Lucro da empresa dividido pelo número de ações.",
    "Company profit divided by the number of shares.",
    "Bénéfice de l'entreprise divisé par le nombre d'actions.",
    "Unternehmensgewinn geteilt durch die Anzahl der Aktien.",
    "Beneficio de la empresa dividido entre el número de acciones."),
   ("Bom: positivo e a crescer todos os anos  |  Atenção: estagnado  |  Mau: negativo",
    "Good: positive and growing every year  |  Watch: flat  |  Poor: negative",
    "Bon : positif et en hausse chaque année  |  Attention : stagnant  |  Mauvais : négatif",
    "Gut: positiv und jedes Jahr steigend  |  Achtung: stagnierend  |  Schlecht: negativ",
    "Bueno: positivo y creciendo cada año  |  Atención: estancado  |  Malo: negativo"))

_c("sp500",
   ("S&P 500", "S&P 500", "S&P 500", "S&P 500", "S&P 500"),
   ("Índice das 500 maiores empresas dos EUA, usado como termo de comparação.",
    "Index of the 500 largest US companies, used as a yardstick.",
    "Indice des 500 plus grandes entreprises américaines, utilisé comme référence.",
    "Index der 500 größten US-Unternehmen, als Vergleichsmaßstab genutzt.",
    "Índice de las 500 mayores empresas de EE. UU., usado como referencia."),
   ("Retorno médio anual de cerca de 10,7% a longo prazo, antes de inflação.",
    "Average return of about 10.7% a year over the long run, before inflation.",
    "Rendement moyen d'environ 10,7 % par an à long terme, avant inflation.",
    "Durchschnittliche Rendite von etwa 10,7 % pro Jahr langfristig, vor Inflation.",
    "Rentabilidad media de cerca del 10,7 % anual a largo plazo, antes de inflación."))


# ── LIGAÇÕES ENTRE O RESUMO, AS SECÇÕES E O GLOSSÁRIO ────────
# Chave do Resumo (secao.metrica) -> conceito
CHAVE_CONCEITO = {
    "orcamento.rendimento_total": "rendimento_total",
    "orcamento.despesas_totais": "despesas_totais",
    "orcamento.capacidade_mensal": "capacidade_mensal",
    "orcamento.taxa_poupanca": "taxa_poupanca",
    "orcamento.taxa_esforco": "taxa_esforco",
    "patrimonio.ativos_totais": "ativos_totais",
    "patrimonio.passivos_totais": "passivos_totais",
    "patrimonio.patrimonio_liquido": "patrimonio_liquido",
    "objetivos.alocacao_mensal_total": "alocacao_mensal",
    "objetivos.progresso_medio": "progresso_objetivos",
    "dashboard.retorno_medio": "retorno",
    "dashboard.volatilidade_media": "volatilidade",
    "dashboard.max_drawdown_medio": "max_drawdown",
    "risco.volatilidade_media": "volatilidade",
    "risco.var_medio": "var",
    "simulador.total_investido": "total_investido",
    "simulador.valor_final": "valor_final",
    "simulador.valor_final_real": "valor_real",
    "dividendos.yield_medio": "dividend_yield",
    "analise_acao.retorno_anual_esperado": "retorno_esperado",
    "analise_acao.pontuacao": "pontuacao",
}

# Secção do relatório -> conceitos que aparecem nessa secção (painel "Como ler")
SECAO_CONCEITOS = {
    "orcamento": ["rendimento_total", "despesas_totais", "capacidade_mensal", "taxa_esforco", "taxa_poupanca"],
    "objetivos": ["progresso_objetivos", "alocacao_mensal"],
    "patrimonio": ["ativos_totais", "passivos_totais", "patrimonio_liquido"],
    "dashboard": ["retorno", "volatilidade", "max_drawdown", "sharpe"],
    "comparador": ["retorno", "volatilidade", "max_drawdown", "sharpe"],
    "simulador": ["total_investido", "juro_composto", "inflacao", "valor_final", "valor_real"],
    "risco": ["volatilidade", "var", "stress"],
    "dividendos": ["dividend_yield"],
    "noticias": [],
}


# ── API ──────────────────────────────────────────────────────
def _lingua(lang):
    return lang if lang in GLOSSARIO else LINGUAS[0]


def conceito(cid, lang):
    """{'nome', 'definicao', 'referencia'} do conceito na língua pedida (ou None)."""
    return GLOSSARIO[_lingua(lang)].get(cid)


def conceito_da_chave(chave, lang):
    """Conceito associado a uma chave do Resumo (ou None)."""
    cid = CHAVE_CONCEITO.get(chave)
    return conceito(cid, lang) if cid else None


def conceitos_secao(secao, lang):
    """Lista de conceitos (dicts) que aparecem numa secção, na língua pedida."""
    return [GLOSSARIO[_lingua(lang)][c] for c in SECAO_CONCEITOS.get(secao, [])]


def todos(lang):
    """Todos os conceitos na língua pedida, pela ordem de registo."""
    return list(GLOSSARIO[_lingua(lang)].values())


def rotulo_estado(estado, lang):
    """Texto do estado ('bom' | 'atencao' | 'mau') na língua pedida; '' se desconhecido."""
    return ESTADOS[_lingua(lang)].get(estado, "")


def _num(v):
    if isinstance(v, bool):
        return None
    try:
        f = float(v)
    except (TypeError, ValueError):
        return None
    return f if math.isfinite(f) else None


def _faixa_maior(v, bom, atencao):
    """Quanto maior, melhor: v >= bom -> bom; v >= atencao -> atencao; senão mau."""
    return "bom" if v >= bom else ("atencao" if v >= atencao else "mau")


def _faixa_menor(v, bom, atencao):
    """Quanto menor, melhor: v <= bom -> bom; v <= atencao -> atencao; senão mau."""
    return "bom" if v <= bom else ("atencao" if v <= atencao else "mau")


def _sinal(v):
    return "bom" if v > 0 else ("atencao" if v == 0 else "mau")


def _r_passivos(v, ctx):
    ativos = _num((ctx or {}).get("patrimonio.ativos_totais"))
    if ativos is None:
        return None
    if ativos <= 0:
        return "mau" if v > 0 else None
    return _faixa_menor(v / ativos * 100, 30, 50)


def _r_yield(v, ctx):
    if 2 <= v <= 5:
        return "bom"
    return "mau" if v > 8 else "atencao"


_REGRAS = {
    "orcamento.taxa_poupanca": lambda v, c: _faixa_maior(v, 20, 10),
    "orcamento.taxa_esforco": lambda v, c: _faixa_menor(v, 70, 85),
    "orcamento.capacidade_mensal": lambda v, c: _sinal(v),
    "patrimonio.patrimonio_liquido": lambda v, c: _sinal(v),
    "patrimonio.passivos_totais": _r_passivos,
    "objetivos.progresso_medio": lambda v, c: "bom" if v >= 50 else "atencao",
    "dashboard.retorno_medio": lambda v, c: "bom" if v >= float(S_P) else ("atencao" if v >= 0 else "mau"),
    "dashboard.volatilidade_media": lambda v, c: _faixa_menor(v, 10, 20),
    "risco.volatilidade_media": lambda v, c: _faixa_menor(v, 10, 20),
    "dashboard.max_drawdown_medio": lambda v, c: _faixa_maior(v, -20, -40),
    "risco.var_medio": lambda v, c: _faixa_maior(v, -2, -3.5),
    "dividendos.yield_medio": _r_yield,
    "analise_acao.retorno_anual_esperado": lambda v, c: _faixa_maior(v, float(S_P), 6),
    "analise_acao.pontuacao": lambda v, c: "bom" if v >= 5 else ("atencao" if v >= 3 else "mau"),
}


def avaliar(chave, valor, contexto=None):
    """Classifica o valor de uma métrica do Resumo como 'bom', 'atencao' ou 'mau'.
    Devolve None se a métrica não tem regra (valores absolutos sem juízo) ou o valor não é numérico.
    `contexto` é um dict {chave: valor} com as outras métricas (usado, por exemplo, para
    comparar os passivos com os ativos)."""
    regra = _REGRAS.get(chave)
    v = _num(valor)
    if regra is None or v is None:
        return None
    try:
        return regra(v, contexto)
    except (TypeError, ValueError, ZeroDivisionError):
        return None
