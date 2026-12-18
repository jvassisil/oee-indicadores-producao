import numpy as np #Biblioteca realizar cálculos matemáticos e operações numéricas de maneira eficiente
import pandas as pd #Biblioteca utilizada para manipular, organizar e analisar dados


np.random.seed(42) #fixa a sequência de números aleatórios, " (seed) Define uma semente para controlar a sequência de números pseudoaleatórios." Sempre que você executar esse código nas mesmas condições, obterá a mesma sequência de números. Isso acontece porque a semente 42 determina o ponto inicial da sequência. Se trocar a semente se troca a sequência de números que sera gerada.


Maquinas=["Torno","Fresa","Prensa"] #Constante Recebe dicionário
Turnos=["Manha","Tarde","Noite"] #Constante Recebe dicionário
Motivos=["Quebra", "Setup", "Falta de material", "Manutenção", "Ajuste"] #Constante Recebe dicionário
Probabilidades = [0.40, 0.25, 0.15, 0.12, 0.08]
Dias=30 #Constante


Ciclo_ideal = {"Torno": 0.5, "Fresa": 0.8, "Prensa": 0.3} # Parâmetros teóricos fixados
data_atual=pd.Timestamp.today().normalize() #Captura a data atual do sistema


linhas = [] #Definindo uma lista onde sera guardado cada linha da tabela
datas = pd.date_range(data_atual, periods=Dias) # Se DIAS = 30, teremos 30 datas consecutivas, começando no dia atual.
for data in datas: #Percorre todas as datas criadas anteriormente.
    for turno in Turnos: #Para cada data, percorre os três turnos: Manhã; Tarde; Noite.
        for maquina in Maquinas: #Para cada turno, percorre as três máquinas: Torno; Fresa; Prensa
            
            tempo_planejado = 480 #um turno de 8 horas em minutos
            parada = np.random.randint(10, 91) #um inteiro sorteado entre 10 e 90 minutos de parada
            motivo = np.random.choice(Motivos, p=Probabilidades) #sorteia um motivo da lista.
            ciclo = Ciclo_ideal[maquina] #busca no dicionário o ciclo daquela máquina.

            tempo_operando = tempo_planejado - parada
            capacidade = tempo_operando / ciclo #quantas peças a máquina faria se trabalhasse perfeitamente no tempo em que ficou operando
            produzidas = int(capacidade * np.random.uniform(0.75, 0.95)) #a máquina real produz entre 75% e 95% da capacidade ideal. É isso que dará o indicador de desempenho depois
            refugo = np.random.uniform(0.01, 0.06) #entre 1% e 6% das peças saem defeituosas, o que dará o indicador de qualidade.
            boas = int(produzidas * (1 - refugo)) #peças são números inteiros.
            horas_trabalhadas = tempo_planejado / 60
            horas_padrao = round(produzidas * ciclo / 60, 2)

            linha = {
                "data": data,
                "turno": turno,
                "maquina": maquina,
                "tempo_planejado_min": tempo_planejado,
                "parada_min": parada,
                "motivo_parada": motivo,
                "ciclo_ideal_min": ciclo,
                "produzidas": produzidas,
                "boas": boas,
                "horas_trabalhadas": horas_trabalhadas,
                "horas_padrao": horas_padrao, #as horas de trabalho que a produção "valeu" pelo tempo padrão. Se foram feitas 700 peças e cada uma deveria levar 0,5 min, valeu 350 min = 5,83 h.
            }
            linhas.append(linha) #Coloca a linha na lista

df = pd.DataFrame(linhas) # Transforma a lista de dicionários em uma tabela do pandas, onde cada chave vira o nome de uma coluna

df.to_csv("data/producao.csv", index=False) #salva a tabela em um arquivo. index=False evita gravar uma coluna extra com o número da linha.
