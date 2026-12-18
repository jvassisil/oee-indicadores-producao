def tabela_pareto(df):
    """
    Soma o tempo parado por motivo e calcula % e % acumulado.
    df é o DataFrame do Pandas que contém os dados de produção carregados anteriormente pelo arquivo carregar_dados.py
    """
    total_por_motivo = df.groupby("motivo_parada")["parada_min"].sum() #agrupa os registros que possuem o mesmo valor em determinada coluna depois de agrupar os dados, selecionamos somente a coluna parada_min, por ultimo soma os valores de cada grupo.
    total_por_motivo = total_por_motivo.sort_values(ascending=False) # ordenando os motivos em ordem decrescente

    resultado = total_por_motivo.to_frame("tempo_parado_min")
    total = resultado["tempo_parado_min"].sum()
    resultado["percentual"] = resultado["tempo_parado_min"] / total * 100
    resultado["acumulado"] = resultado["percentual"].cumsum()

    return resultado