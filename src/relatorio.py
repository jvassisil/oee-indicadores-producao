import os
import pandas as pd


def exportar_excel(df, pareto, caminho="docs/relatorio.xlsx"):
    """Grava um Excel com os dados detalhados, resumos e o Pareto."""
    os.makedirs(os.path.dirname(caminho), exist_ok=True)

    indicadores = ["disponibilidade", "desempenho", "qualidade", "oee"]
    por_maquina = df.groupby("maquina")[indicadores].mean()
    por_turno = df.groupby("turno")[indicadores].mean()

    with pd.ExcelWriter(caminho) as escritor:
        df.to_excel(escritor, sheet_name="Dados", index=False)
        por_maquina.to_excel(escritor, sheet_name="Por maquina")
        por_turno.to_excel(escritor, sheet_name="Por turno")
        pareto.to_excel(escritor, sheet_name="Pareto")