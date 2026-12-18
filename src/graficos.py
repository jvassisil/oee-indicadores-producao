import os
import matplotlib.pyplot as plt


def plot_pareto(tabela, caminho="docs/pareto.png"): # docs: pasta onde a imagem será armazenada, pareto.png: nome do arquivo da imagem, .png: extensão do arquivo, que representa um formato de imagem.

    """Desenha o gráfico de Pareto: barras de tempo e linha de % acumulado."""
    os.makedirs(os.path.dirname(caminho), exist_ok=True)

    fig, ax1 = plt.subplots(figsize=(9, 5))

    ax1.bar(tabela.index, tabela["tempo_parado_min"], color="steelblue")
    ax1.set_xlabel("Motivo da parada")
    ax1.set_ylabel("Tempo parado (min)")

    ax2 = ax1.twinx()
    ax2.plot(tabela.index, tabela["acumulado"], color="red", marker="o")
    ax2.axhline(80, color="gray", linestyle="--")
    ax2.set_ylim(0, 105)
    ax2.set_ylabel("% acumulado")

    plt.title("Pareto das paradas")
    plt.tight_layout()
    fig.savefig(caminho, dpi=150)
    plt.close(fig)

def plot_oee_por_maquina(df, caminho="docs/oee_por_maquina.png"):
    """Barras com o OEE médio de cada máquina e a meta de 85%."""
    os.makedirs(os.path.dirname(caminho), exist_ok=True)

    medias = df.groupby("maquina")["oee"].mean() * 100

    fig, ax = plt.subplots(figsize=(7, 5))
    ax.bar(medias.index, medias.values, color="steelblue")
    ax.axhline(85, color="red", linestyle="--", label="Meta classe mundial (85%)")
    ax.set_ylim(0, 100)
    ax.set_ylabel("OEE médio (%)")
    ax.set_title("OEE médio por máquina")
    ax.legend()

    for i, valor in enumerate(medias.values):
        ax.text(i, valor + 1, f"{valor:.1f}%", ha="center")

    plt.tight_layout()
    fig.savefig(caminho, dpi=150)
    plt.close(fig)


def plot_evolucao_diaria(df, caminho="docs/oee_diario.png"):
    """Linha com o OEE médio de cada dia."""
    os.makedirs(os.path.dirname(caminho), exist_ok=True)

    diario = df.groupby("data")["oee"].mean() * 100

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(diario.index, diario.values, marker="o", color="steelblue")
    ax.axhline(85, color="red", linestyle="--", label="Meta (85%)")
    ax.set_ylabel("OEE médio (%)")
    ax.set_title("Evolução diária do OEE")
    ax.legend()
    fig.autofmt_xdate()

    plt.tight_layout()
    fig.savefig(caminho, dpi=150)
    plt.close(fig)