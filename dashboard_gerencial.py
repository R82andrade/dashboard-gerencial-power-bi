"""Dashboard Gerencial — Projeto DIO Power BI Analyst (Rodrigo Andrade).

Calcula os indicadores a partir de dados/Financial Sample.xlsx e gera as
três páginas do relatório (1792x1008) em imagens/:
  01_capa_navegacao.png      capa/template com botões de navegação
  02_visao_executiva.png     KPIs + matriz de descrição de vendas
                             (segmento x país: vendas, lucro e margem,
                             com formatação condicional tipo heatmap)
  03_storytelling.png        conclusões e recomendações para o cliente

Uso: python3 dashboard_gerencial.py
Requer: pandas, matplotlib, openpyxl.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Ellipse
import pandas as pd

BASE = Path(__file__).resolve().parent
BG = "#eef4f6"
NAVY = "#12344d"
TEAL = "#0f7d86"
TEAL_D = "#0b5f66"
TEAL_L = "#3a9aa3"
GOLD = "#d9a84e"
RED = "#c65b54"
GREY = "#5b7183"
LINE = "#d7e4ea"
plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": NAVY,
                     "figure.facecolor": BG})

# ---------------------------------------------------------------- dados
df = pd.read_excel(BASE / "dados" / "Financial Sample.xlsx")
df.columns = [c.strip() for c in df.columns]
df["Date"] = pd.to_datetime(df["Date"])

total_vendas = df["Sales"].sum()
total_lucro = df["Profit"].sum()
margem = total_lucro / total_vendas

seg_vendas = df.groupby("Segment")["Sales"].sum()
seg_lucro = df.groupby("Segment")["Profit"].sum()
gov_share_lucro_pos = seg_lucro["Government"] / seg_lucro[seg_lucro > 0].sum()

# matriz segmento x país (ordem: segmentos por vendas; países por margem)
paises_pt = {"Canada": "Canadá", "France": "França", "Germany": "Alemanha",
             "Mexico": "México", "United States of America": "EUA"}
mat_v = df.pivot_table(index="Segment", columns="Country", values="Sales",
                       aggfunc="sum", margins=True, margins_name="Total")
mat_l = df.pivot_table(index="Segment", columns="Country", values="Profit",
                       aggfunc="sum", margins=True, margins_name="Total")
ordem_seg = list(seg_vendas.sort_values(ascending=False).index) + ["Total"]
margem_pais = (df.groupby("Country")["Profit"].sum()
               / df.groupby("Country")["Sales"].sum())
ordem_pais = list(margem_pais.sort_values(ascending=False).index) + ["Total"]
mat_v = mat_v.loc[ordem_seg, ordem_pais]
mat_l = mat_l.loc[ordem_seg, ordem_pais]
mat_m = mat_l / mat_v * 100


def mi(v, casas=1):
    return f"{v/1e6:,.{casas}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def pct(v, casas=1):
    return f"{v:.{casas}f}%".replace(".", ",")


def nova_pagina():
    fig = plt.figure(figsize=(17.92, 10.08), dpi=100)
    # faixa superior do template: azul-petróleo + dourado
    fig.patches.append(plt.Rectangle((0, 0.988), 0.72, 0.012,
                                     facecolor=TEAL, edgecolor="none",
                                     transform=fig.transFigure, zorder=5))
    fig.patches.append(plt.Rectangle((0.72, 0.988), 0.28, 0.012,
                                     facecolor=GOLD, edgecolor="none",
                                     transform=fig.transFigure, zorder=5))
    return fig


def header(fig, kicker, title, subtitle):
    fig.text(0.035, 0.955, kicker, fontsize=16, fontweight="bold", color=TEAL)
    fig.text(0.035, 0.905, title, fontsize=33, fontweight="bold", color=NAVY)
    fig.text(0.035, 0.866, subtitle, fontsize=14.5, color=GREY)


def footer(fig, extra=""):
    fig.text(0.035, 0.020,
             "Fonte: Financial Sample (amostra do curso, 700 registros, set/2013 a dez/2014). "
             f"Valores em US$. {extra}",
             fontsize=10.5, color=GREY)


def card(fig, x, y, w, h, face="white", edge=LINE, lw=1.2, radius=0.012):
    p = FancyBboxPatch((x, y), w, h,
                       boxstyle=f"round,pad=0,rounding_size={radius}",
                       facecolor=face, edgecolor=edge, linewidth=lw,
                       transform=fig.transFigure, zorder=1)
    fig.patches.append(p)
    return p


def texto(fig, x, y, s, size=14, color=NAVY, bold=False, ha="left", va="top",
          spacing=1.35):
    fig.text(x, y, s.replace("$", r"\$"), fontsize=size, color=color, ha=ha, va=va, zorder=3,
             fontweight="bold" if bold else "normal", linespacing=spacing)


# ================================================================ PÁGINA 1
fig = nova_pagina()
texto(fig, 0.035, 0.945, "POWER BI ANALYST  /  DASHBOARD GERENCIAL",
      16, TEAL, bold=True)
texto(fig, 0.035, 0.915, "Dashboard\nGerencial de Vendas", 47, NAVY,
      bold=True, spacing=1.08)
texto(fig, 0.035, 0.715,
      "Relatório criativo adequado ao template: navegação por botões,\n"
      "matriz de descrição de vendas e uma página de storytelling\n"
      "pronta para apresentar ao cliente.",
      16.5, GREY, spacing=1.45)

# KPIs de abertura
kpis_capa = [("VENDAS", f"US$ {mi(total_vendas)} mi"),
             ("LUCRO", f"US$ {mi(total_lucro)} mi"),
             ("MARGEM", pct(margem * 100))]
for i, (label, value) in enumerate(kpis_capa):
    x = 0.035 + i * 0.168
    card(fig, x, 0.475, 0.155, 0.115)
    texto(fig, x + 0.014, 0.568, label, 12.5, TEAL, bold=True)
    texto(fig, x + 0.014, 0.535, value, 23, NAVY, bold=True)

texto(fig, 0.035, 0.425,
      "700 registros  •  set/2013 a dez/2014  •  5 países  •  5 segmentos  •  6 produtos",
      14, NAVY, bold=True)
texto(fig, 0.035, 0.390,
      "Países: Canadá, EUA, França, Alemanha e México.\n"
      "Base: Financial Sample, amostra fornecida no curso da DIO.",
      13.5, GREY, spacing=1.45)

card(fig, 0.035, 0.105, 0.485, 0.165, face="#e2eef0", edge="#c4dde1")
texto(fig, 0.058, 0.245, "Como navegar", 16, TEAL_D, bold=True)
texto(fig, 0.058, 0.208,
      "No Power BI, cada botão usa a ação de navegação entre páginas\n"
      "(e indicador/bookmark para a matriz). Clique em um botão ao lado\n"
      "para ir direto à seção desejada.",
      13.5, NAVY, spacing=1.45)

# Botões de navegação
botoes = [
    ("1", "Visão Executiva", "PÁGINA 2",
     "KPIs do período e a leitura rápida do resultado:\nquem vende, quem lucra e quem perde dinheiro.",
     TEAL, "white", "white"),
    ("2", "Matriz de Vendas", "PÁGINA 2 · MATRIZ",
     "Segmento × país com vendas, lucro e margem em\ncada célula e formatação condicional (heatmap).",
     "white", TEAL, NAVY),
    ("3", "Storytelling", "PÁGINA 3",
     "Conclusões e recomendações acionáveis,\nprontas para apresentar ao cliente.",
     NAVY, NAVY, "white"),
]
for i, (num, titulo, tag, desc, face, edge, fg) in enumerate(botoes):
    y = 0.695 - i * 0.225
    card(fig, 0.565, y, 0.400, 0.195, face=face, edge=edge, lw=2.0,
         radius=0.018)
    circ = Ellipse((0.612, y + 0.128), 0.030, 0.053,
                   facecolor=GOLD if face != "white" else TEAL,
                   edgecolor="none", transform=fig.transFigure, zorder=3)
    fig.patches.append(circ)
    texto(fig, 0.612, y + 0.128, num, 19, "white", bold=True,
          ha="center", va="center")
    texto(fig, 0.655, y + 0.158, titulo, 25, fg, bold=True)
    texto(fig, 0.655, y + 0.108, tag, 11.5,
          GOLD if face != "white" else TEAL, bold=True)
    texto(fig, 0.655, y + 0.078, desc, 13.5,
          fg if face == "white" else "#e8f1f3", spacing=1.4)
    texto(fig, 0.940, y + 0.098, "›", 38, GOLD, bold=True,
          ha="center", va="center")

texto(fig, 0.565, 0.085,
      "Template: fundo claro, azul-petróleo e dourado, letra grande (1792 × 1008).",
      12, GREY)
footer(fig, "Capa e navegação do relatório.")
fig.savefig(BASE / "imagens" / "01_capa_navegacao.png", facecolor=BG)
plt.close(fig)

# ================================================================ PÁGINA 2
fig = nova_pagina()
header(fig, "DASHBOARD GERENCIAL   /   VISÃO EXECUTIVA",
       "Visão executiva e matriz de descrição de vendas",
       "Government sustenta o lucro; Enterprise perde dinheiro em todos os países.")

kpis = [("VENDAS", f"US$ {mi(total_vendas)} mi", NAVY),
        ("LUCRO", f"US$ {mi(total_lucro)} mi", NAVY),
        ("MARGEM", pct(margem * 100), NAVY),
        ("GOVERNMENT", f"{pct(gov_share_lucro_pos*100)} do lucro +", TEAL_D),
        ("ENTERPRISE", f"−US$ {mi(abs(seg_lucro['Enterprise']), 2)} mi", RED)]
for i, (label, value, cor) in enumerate(kpis):
    x = 0.035 + i * 0.19
    card(fig, x, 0.752, 0.172, 0.088)
    texto(fig, x + 0.012, 0.822, label, 12, TEAL, bold=True)
    texto(fig, x + 0.012, 0.792, value, 21 if len(value) < 13 else 18.5,
          cor, bold=True)

texto(fig, 0.035, 0.725, "Matriz de vendas — segmento × país", 19, NAVY,
      bold=True)
texto(fig, 0.965, 0.725,
      "Cada célula: vendas / lucro / margem   •   cor = margem (heatmap)",
      12.5, GREY, ha="right")


def cor_margem(m):
    """Formatação condicional: vermelho < 0, dourado baixo, petróleo alto."""
    if m < 0:
        return "#f4c7c2", NAVY
    if m < 12:
        return "#fbe9c9", NAVY
    if m < 20:
        return "#d7ebe9", NAVY
    if m < 30:
        return "#a9d2d4", NAVY
    return TEAL, "white"          # Channel Partners (73%): teto da escala


x0, topo = 0.035, 0.695
larguras = [0.175] + [0.122] * 5 + [0.145]
xs = [x0]
for w in larguras:
    xs.append(xs[-1] + w)
alt_cab, alt_linha = 0.055, 0.095

# cabeçalho da matriz
for j, pais in enumerate(ordem_pais):
    x, w = xs[j + 1], larguras[j + 1]
    total_col = pais == "Total"
    card(fig, x + 0.002, topo - alt_cab, w - 0.004, alt_cab - 0.004,
         face=NAVY if total_col else TEAL, edge="none", radius=0.006)
    nome = "TOTAL" if total_col else paises_pt[pais]
    texto(fig, x + w / 2, topo - 0.008, nome, 15, "white", bold=True,
          ha="center")
    texto(fig, x + w / 2, topo - 0.032,
          f"margem {pct(mat_m.loc['Total', pais])}", 11, "#cfe3e6",
          ha="center")
card(fig, xs[0] + 0.002, topo - alt_cab, larguras[0] - 0.004, alt_cab - 0.004,
     face=NAVY, edge="none", radius=0.006)
texto(fig, xs[0] + 0.014, topo - 0.014, "SEGMENTO", 13.5, "white", bold=True)

# linhas da matriz
for i, seg in enumerate(ordem_seg):
    y = topo - alt_cab - (i + 1) * alt_linha
    total_row = seg == "Total"
    card(fig, xs[0] + 0.002, y + 0.002, larguras[0] - 0.004, alt_linha - 0.004,
         face="#dce9ed" if total_row else "white",
         edge=NAVY if total_row else LINE, lw=1.6 if total_row else 1.0,
         radius=0.006)
    texto(fig, xs[0] + 0.014, y + alt_linha - 0.016,
          "TOTAL" if total_row else seg, 15.5, NAVY, bold=True)
    share = mat_v.loc[seg, "Total"] / total_vendas * 100
    texto(fig, xs[0] + 0.014, y + alt_linha - 0.052,
          f"{pct(share)} das vendas", 11.5, GREY)
    for j, pais in enumerate(ordem_pais):
        x, w = xs[j + 1], larguras[j + 1]
        v, l, m = mat_v.loc[seg, pais], mat_l.loc[seg, pais], mat_m.loc[seg, pais]
        face, fg = cor_margem(m)
        card(fig, x + 0.002, y + 0.002, w - 0.004, alt_linha - 0.004,
             face=face, edge=NAVY if (total_row or pais == "Total") else "white",
             lw=1.6 if (total_row or pais == "Total") else 1.0, radius=0.006)
        sub = "#e8f1f3" if fg == "white" else GREY
        texto(fig, x + w / 2, y + alt_linha - 0.018, f"{mi(v, 2)} mi",
              15, fg, bold=True, ha="center")
        texto(fig, x + w / 2, y + alt_linha - 0.050,
              f"lucro {mi(l, 2)} mi", 11.5, RED if l < 0 and fg != "white" else sub,
              bold=l < 0, ha="center")
        texto(fig, x + w / 2, y + alt_linha - 0.078,
              f"margem {pct(m)}", 11.5, fg, bold=True, ha="center")

footer(fig, "Heatmap pela margem: vermelho = prejuízo, dourado = baixa, "
            "azul-petróleo = alta (Channel Partners = 73,1%).")
fig.savefig(BASE / "imagens" / "02_visao_executiva.png", facecolor=BG)
plt.close(fig)

# ================================================================ PÁGINA 3
fig = nova_pagina()
header(fig, "DASHBOARD GERENCIAL   /   STORYTELLING",
       "O que os números contam — e o que fazer agora",
       "Página de apresentação ao cliente: conclusões à esquerda, recomendações à direita.")

desc = df.groupby("Discount Band").agg(v=("Sales", "sum"), l=("Profit", "sum"))
margem_high = desc.loc["High", "l"] / desc.loc["High", "v"] * 100
margem_low = desc.loc["Low", "l"] / desc.loc["Low", "v"] * 100
eua = df[df["Country"] == "United States of America"]
sb = df[df["Segment"] == "Small Business"]
ganho_eua = eua["Sales"].sum() * margem - eua["Profit"].sum()
ganho_sb = sb["Sales"].sum() * margem - sb["Profit"].sum()

historias = [
    ("1", "Government sustenta o resultado",
     f"US$ {mi(seg_vendas['Government'])} mi em vendas (44,2% do total) e "
     f"US$ {mi(seg_lucro['Government'], 2)} mi de lucro — "
     f"{pct(gov_share_lucro_pos*100)} de todo o lucro positivo. "
     "É a força do negócio e, ao mesmo tempo, o maior risco de concentração."),
    ("2", "Enterprise vende muito e perde dinheiro",
     f"US$ {mi(seg_vendas['Enterprise'])} mi em vendas e prejuízo de "
     f"US$ {mi(abs(seg_lucro['Enterprise']), 2)} mi (margem de −3,1%), "
     "negativo nos cinco países — pior nos EUA (−4,0%). "
     "Volume sem margem não é crescimento."),
    ("3", "Desconto alto corrói a margem",
     f"Registros com desconto High têm margem de {pct(margem_high)}, contra "
     f"{pct(margem_low)} nos de desconto Low. Os EUA lideram em vendas "
     f"(US$ {mi(eua['Sales'].sum())} mi), mas têm a menor margem entre os países (12,0%); "
     "Alemanha (15,7%) e França (15,5%) são as mais rentáveis."),
]
for i, (num, titulo, corpo) in enumerate(historias):
    y = 0.620 - i * 0.205
    card(fig, 0.035, y, 0.470, 0.185)
    circ = Ellipse((0.072, y + 0.140), 0.025, 0.045, facecolor=TEAL,
                   edgecolor="none", transform=fig.transFigure, zorder=3)
    fig.patches.append(circ)
    texto(fig, 0.072, y + 0.140, num, 16, "white", bold=True,
          ha="center", va="center")
    texto(fig, 0.108, y + 0.162, titulo, 18.5, NAVY, bold=True)
    # quebra manual simples em ~58 caracteres
    linhas, atual = [], ""
    for palavra in corpo.split():
        if len(atual) + len(palavra) + 1 > 58:
            linhas.append(atual)
            atual = palavra
        else:
            atual = f"{atual} {palavra}".strip()
    linhas.append(atual)
    texto(fig, 0.058, y + 0.118, "\n".join(linhas), 13, GREY, spacing=1.42)

texto(fig, 0.535, 0.838, "Recomendações acionáveis", 19, TEAL_D, bold=True)
recomendacoes = [
    ("Travar o desconto do Enterprise",
     "Aprovação prévia para desconto High e revisão de preço/custo. "
     "Meta: margem ≥ 0% no próximo trimestre (hoje −3,1%)."),
    ("Proteger o Government, reduzir a dependência",
     "Replicar as práticas de França e Alemanha (margem de 22–23% no segmento) "
     "e desenvolver os demais segmentos para diluir a concentração de 65%."),
    ("Testar a expansão de Channel Partners e Midmarket",
     "Margens de 73,1% e 27,7%, mas só US$ 4,2 mi de vendas somadas. "
     "Piloto controlado para validar se a margem se mantém em escala."),
    ("Corrigir preço onde há volume sem margem",
     "EUA (12,0%) e Small Business (9,8% sobre US$ 42,4 mi): revisar "
     "descontos e mix, com a matriz segmento × país como rotina mensal."),
]
for i, (titulo, corpo) in enumerate(recomendacoes):
    y = 0.648 - i * 0.155
    card(fig, 0.535, y, 0.430, 0.140, face="white", edge=LINE)
    fig.patches.append(plt.Rectangle((0.535, y), 0.008, 0.140,
                                     facecolor=GOLD, edgecolor="none",
                                     transform=fig.transFigure, zorder=2))
    texto(fig, 0.560, y + 0.122, f"{i+1}. {titulo}", 15.5, NAVY, bold=True)
    linhas, atual = [], ""
    for palavra in corpo.split():
        if len(atual) + len(palavra) + 1 > 62:
            linhas.append(atual)
            atual = palavra
        else:
            atual = f"{atual} {palavra}".strip()
    linhas.append(atual)
    texto(fig, 0.560, y + 0.088, "\n".join(linhas), 12.5, GREY, spacing=1.4)

card(fig, 0.035, 0.055, 0.930, 0.115, face=NAVY, edge="none", radius=0.014)
texto(fig, 0.058, 0.148, "Quanto vale corrigir a rota (cenários sobre a base atual, não somáveis)",
      15.5, GOLD, bold=True)
texto(fig, 0.058, 0.112,
      f"Enterprise no zero: +US$ {mi(abs(seg_lucro['Enterprise']), 2)} mi   •   "
      f"Small Business na margem média ({pct(margem*100)}): +US$ {mi(ganho_sb, 2)} mi   •   "
      f"EUA na margem média: +US$ {mi(ganho_eua, 2)} mi",
      14.5, "white", bold=True)
texto(fig, 0.058, 0.078,
      "Cenários ilustrativos calculados sobre as vendas do período — servem para priorizar, não são previsão.",
      12, "#cfe3e6")

footer(fig, "Storytelling do relatório gerencial.")
fig.savefig(BASE / "imagens" / "03_storytelling.png", facecolor=BG)
plt.close(fig)

# ---------------------------------------------------------------- conferência
print(f"registros={len(df)} periodo={df['Date'].min():%Y-%m} a {df['Date'].max():%Y-%m}")
print(f"vendas={total_vendas:,.2f} lucro={total_lucro:,.2f} margem={margem*100:.2f}%")
print(f"Government lucro={seg_lucro['Government']:,.2f} "
      f"({gov_share_lucro_pos*100:.1f}% do lucro positivo)")
print(f"Enterprise lucro={seg_lucro['Enterprise']:,.2f}")
print("\nMatriz vendas (US$ mi):")
print((mat_v / 1e6).round(2).to_string())
print("\nMatriz lucro (US$ mi):")
print((mat_l / 1e6).round(2).to_string())
print("\nMatriz margem (%):")
print(mat_m.round(1).to_string())
assert len(df) == 700
assert abs(total_vendas - 118_726_350.26) < 1
assert abs(total_lucro - 16_893_702.26) < 1
print("\nOK: 3 páginas geradas em imagens/ (1792x1008).")
