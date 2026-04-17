from agente import AgenteTemperaturaAprendizado
import time

agente = AgenteTemperaturaAprendizado(Td=25)

# ----------------------------
# CENÁRIOS DE TESTE
# ----------------------------

cenarios = {
    "Cenário 1 — Oscilaçao Td=25": [24.9, 25.1, 24.8, 25.2],
    "Cenário 2 — Calor extremo Td=25": [30, 32, 35],
    "Cenário 3 — Resfriamento gradual Td=25": [28, 27, 26, 25, 24]
}

U = 60
presenca = True

# ----------------------------
# EXECUÇÃO DOS TESTES
# ----------------------------

for nome, lista_Ta in cenarios.items():

    print("\n" + "="*50)
    print(nome)
    print("="*50)

    for Ta in lista_Ta:

        agente.perceber(Ta, U, presenca)
        resultado = agente.decidir()

        print(f"""
Ta = {Ta}
Ação = {resultado['acao']}
Ligado = {resultado['ligado']}
Erro = {resultado['erro']:.2f}
Margem = {resultado['margem_tolerancia']:.2f}
Taxa variação = {resultado['taxa_variacao']:.2f}
Função objetivo = {resultado['funcao_objetivo']:.2f}
""")

        time.sleep(0.5)

    # métricas do cenário
    medias = agente.medias_ultimas_10()

    print("\n📊 MEDIAS DO CENARIO:")
    print(medias)