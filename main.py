from src.carregar_dados import carregar
from src.indicadores import disponibilidade, desempenho, qualidade, oee
from src.pareto import tabela_pareto
from src.graficos import plot_pareto, plot_oee_por_maquina, plot_evolucao_diaria
from src.relatorio import exportar_excel


def main():
    df = carregar("data/producao.csv")

    df["tempo_operando_min"] = df["tempo_planejado_min"] - df["parada_min"]

    df["disponibilidade"] = disponibilidade(
        df["tempo_planejado_min"], df["parada_min"]
    )
    df["desempenho"] = desempenho(
        df["ciclo_ideal_min"], df["produzidas"], df["tempo_operando_min"]
    )
    df["qualidade"] = qualidade(df["boas"], df["produzidas"])
    df["oee"] = oee(df["disponibilidade"], df["desempenho"], df["qualidade"])

    colunas = ["data", "turno", "maquina",
               "disponibilidade", "desempenho", "qualidade", "oee"]
    
    print(df[colunas].head(10))
    print("OEE médio geral:", df["oee"].mean())

    indicadores = ["disponibilidade", "desempenho", "qualidade", "oee"]

    print("\nPor máquina:")
    print(df.groupby("maquina")[indicadores].mean().round(3)) #separa a tabela em 3 grupos, um por máquina (Torno, Fresa, Prensa).

    print("\nPor turno:")
    print(df.groupby("turno")[indicadores].mean().round(3))

    pareto = tabela_pareto(df)
    print("\nPareto das paradas:")
    print(pareto.round(1))

    plot_pareto(pareto)
    plot_oee_por_maquina(df)
    plot_evolucao_diaria(df)

    exportar_excel(df, pareto)
    print("\nRelatório gerado em docs/relatorio.xlsx")


if __name__ == "__main__":
    main()