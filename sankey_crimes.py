from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from drawarrow import fig_arrow
from highlight_text import fig_text
from pySankey.sankey import sankey

RAIZ = Path(__file__).resolve().parent
ARQUIVO_FLUXOS = RAIZ / "dados" / "crimes_sankey_fluxos.csv"
ARQUIVO_SAIDA = RAIZ / "imagens" / "sankey_crimes_ponderado.png"

# Percentuais das anotacoes no grafico
PCT_RETENCAO_TRAFICO = 80.6282722513
PCT_RE_PRIMARIA_TRAFICO = 51.1538461538

COR_TRAFICO = "#A03040"
COR_RE_PRIMARIA = sns.color_palette()[0]


def preparar_fluxos(df: pd.DataFrame) -> pd.DataFrame:
    """Ordena as categorias por peso.

    O pySankey empilha pela ordem de aparição, com a primeira categoria
    na base do gráfico. A ordenação abaixo deixa os maiores fluxos no topo.
    """
    df_plot = df.rename(columns={"valor": "peso"}).copy()
    esquerda, direita = "crime_anterior_cat", "crime_atual_cat"

    ordem_esquerda = (
        df_plot.groupby(esquerda, observed=False)["peso"]
        .sum()
        .sort_values(ascending=False)
        .index.tolist()
    )
    ordem_direita = (
        df_plot.groupby(direita, observed=False)["peso"]
        .sum()
        .sort_values(ascending=False)
        .index.tolist()
    )

    df_plot[esquerda] = pd.Categorical(
        df_plot[esquerda], categories=ordem_esquerda, ordered=True
    )
    df_plot[direita] = pd.Categorical(
        df_plot[direita], categories=ordem_direita, ordered=False
    )
    # pySankey faz reset_index nas categorias e alinha o peso pelo índice.
    # Sem este reset, a espessura de uma faixa ia parar em outra categoria.
    return df_plot.sort_values(
        [esquerda, direita], ascending=[False, True]
    ).reset_index(drop=True)


def plot_sankey(df: pd.DataFrame, fontsize: int = 9):
    """Desenha o Sankey ponderado e padroniza a cor e a fonte dos rótulos."""
    cores = {
        "Tráfico de Drogas": COR_TRAFICO,
        "Ré Primária": COR_RE_PRIMARIA,
        "Sem informação": "#C0C0C0",
        "Crimes Patrimoniais": "#adb5bd",
        "Crime Contra a Pessoa": "#6c757d",
        "Organização Criminosa": "#343a40",
        "Descumprimento de Medidas Judiciais": "#7e93b3",
        "Crimes com Armas": "#3C4249",
        "Outros": "#7e93b3",
    }
    sankey(
        left=df["crime_anterior_cat"],
        right=df["crime_atual_cat"],
        leftWeight=df["peso"],
        rightWeight=df["peso"],
        colorDict=cores,
        fontsize=fontsize,
    )

    # O pySankey força family='serif'. Os rótulos das categorias ficam em Arial.
    ax = plt.gca()
    for texto in ax.texts:
        texto.set_color("#444444")
        texto.set_fontfamily("Arial")

    return plt.gcf()


def anotar(fig) -> None:
    """Título, legendas laterais, setas e fonte, nas posições do relatório."""
    fonte = "Arial"
    retencao = f"{PCT_RETENCAO_TRAFICO:.1f}".replace(".", ",")
    re_primaria = f"{PCT_RE_PRIMARIA_TRAFICO:.1f}".replace(".", ",")

    fig.text(
        -0.2,
        1.1,
        "Tráfico de Drogas é o Principal Vetor de Entrada e Reincidência Prisional",
        color="#333333",
        fontsize=18,
        fontfamily=fonte,
    )
    fig_text(
        -0.2,
        1.07,
        (
            "A análise do histórico prisional das entrevistadas revela a prevalência "
            "do <crime de tráfico>, que domina tanto\n"
            "o primeiro encarceramento quanto o retorno ao sistema"
        ),
        highlight_textprops=[{"fontweight": "bold", "color": COR_TRAFICO}],
        fontfamily=fonte,
        color="#555555",
        fontsize=12,
    )
    fig.text(
        0,
        0.9,
        "Crime da Prisão Anterior",
        fontfamily=fonte,
        color="#666666",
        fontweight="bold",
        fontsize=13,
    )
    fig.text(
        0.75,
        0.9,
        "Crime da Prisão Atual",
        fontfamily=fonte,
        color="#666666",
        fontweight="bold",
        fontsize=13,
    )
    fig.text(
        -0.2,
        0.0,
        "Fonte: NUDEM/DPEMS, Julho de 2026\nElaboração: CPES/DPGEMS",
        fontfamily=fonte,
        fontsize=10.5,
        color="#555555",
    )

    fig_arrow(
        tail_position=(0.4, 0.91),
        head_position=(0.7, 0.91),
        width=0.7,
        fill_head=False,
        color="#333333",
    )
    fig_arrow(
        head_position=(0.9, 0.25),
        tail_position=(1.15, 0.3),
        radius=-0.3,
        fill_head=False,
        width=0.8,
    )
    fig_text(
        1.155,
        0.35,
        f"Entre as mulheres que\ningressam por <Tráfico>,\n{retencao}% voltam a cometê-lo",
        color="#444444",
        highlight_textprops=[{"color": COR_TRAFICO, "fontweight": "bold"}],
        fontsize=13,
        fontfamily=fonte,
    )
    fig_arrow(
        head_position=(0.9, 0.42),
        tail_position=(1.15, 0.47),
        radius=-0.3,
        fill_head=False,
        width=0.8,
    )
    fig_text(
        1.155,
        0.52,
        f"{re_primaria}% das <Ré Primárias>,\nestão presas atualmente\npor <Tráfico>",
        color="#444444",
        highlight_textprops=[
            {"color": COR_RE_PRIMARIA, "fontweight": "bold"},
            {"color": COR_TRAFICO, "fontweight": "bold"},
        ],
        fontsize=13,
        fontfamily=fonte,
    )


def main() -> None:
    fluxos = preparar_fluxos(pd.read_csv(ARQUIVO_FLUXOS))
    fig = plot_sankey(fluxos)
    anotar(fig)

    ARQUIVO_SAIDA.parent.mkdir(exist_ok=True)
    fig.savefig(ARQUIVO_SAIDA, bbox_inches="tight", dpi=300)
    print(f"Gráfico salvo em {ARQUIVO_SAIDA}")


if __name__ == "__main__":
    main()
