class AgenteTemperatura:
    def __init__(self):
        self.temperatura_desejada = 25
        self.estado = "desligado"


    def perceber(self, ambiente):
        return ambiente


    def decidir(self, temperatura):
        if temperatura > 26:
            return "desligar"
        elif temperatura < 24:
            return "ligar"
        else:
            return "manter"


    def agir(self, ambiente):
        percepcao = self.perceber(ambiente)
        acao = self.decidir(percepcao)


        if acao == "ligar":
            self.estado = "ligado"
        elif acao == "desligar":
            self.estado = "ligado"


        return acao, self.estado

def testar_agente(cenario, nome):
    agente = AgenteTemperatura()
    print(f"\n{nome}")


    for temp in cenario:
        acao, estado = agente.agir(temp)
        print(f"Temperatura: {temp}oC -> Acao: {acao} | Estado: {estado}")

# Testes
cenario1 = [24.9, 25.1, 24.8, 25.2]
cenario2 = [30, 32, 35]
cenario3 = [28, 27, 26, 25, 24]


testar_agente(cenario1, "Cenario 1 — Oscilacao")
testar_agente(cenario2, "Cenario 2 — Calor extremo")
testar_agente(cenario3, "Cenario 3 — Resfriamento gradual")
