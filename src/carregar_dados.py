"""
Carrega os dados gerados na pasta data no arquivo gerar_dados.py
"""
import pandas as pd #Importando a biblioteca

# Lista que cotêm as colunas que devêm exitir no arquivo producao.csv
Colunas_obrigatorias = [
    "data", "turno", "maquina", "tempo_planejado_min", "parada_min",
    "motivo_parada", "ciclo_ideal_min", "produzidas", "boas",
    "horas_trabalhadas", "horas_padrao",
]


def carregar(caminho): #CAMINHO ENDEREÇO DO ARQUIVO QUE SE QUER CARREGAR
    """Lê o CSV de produção e confere se todas as colunas existem."""

    df = pd.read_csv(caminho, parse_dates=["data"]) #lê o arquivo e transforma a coluna data em datas de verdade, e não em texto. Isso permitirá agrupar por dia depois. df é uma variavel não função

    faltando = [] #Lista vazia armazena nomes das colunas que não foram encontradas no CSV
    for coluna in Colunas_obrigatorias:
        if coluna not in df.columns: #Essa coluna obrigatória não existe no arquivo CSV?
            faltando.append(coluna)  #Adiciona o elemento faltante no final da lista faltando

    if faltando:
        raise ValueError(f"Colunas ausentes no CSV: {faltando}") #interrompe o programa com uma mensagem clara se faltar coluna.

    return df


if __name__ == "__main__":
    df = carregar("data/producao.csv")
    print(df.head())
    print(df.shape)