def disponibilidade(tempo_planejado,paradas):
    """
    fração do tempo planejado em que a máquina realmente operou/trapalhou.
    """

    tempo_operando = tempo_planejado-paradas

    return tempo_operando / tempo_planejado

def desempenho(ciclo_ideal,total_produzido,tempo_operando):
    """Quanto da velocidade ideal a máquina atingiu enquanto operava."""

    return (ciclo_ideal*total_produzido)/tempo_operando

def qualidade(pecas_boas,total_produzido):
     """Fração das peças produzidas que saíram boas."""

     return pecas_boas/total_produzido

def oee(disp, desemp, quali):
    """
    Calcula o indice de eficiencia global
    """
    return disp*desemp*quali

if __name__ == "__main__":  # Teste diramente no arquivo
    d = disponibilidade(480, 60)
    p = desempenho(0.5, 700, 420)
    q = qualidade(679, 700)
    print("D:", d)
    print("P:", p)
    print("Q:", q)
    print("OEE:", oee(d, p, q))