import time


class AgenteTemperaturaAprendizado:

    def __init__(self, Td=22):
        self.ligado = False

        self.Ta = 25
        self.Td = Td
        self.U = 50
        self.presenca = True

        self.margem_tolerancia = 2.0
        self.t_min = 3
        self.ultima_acao = time.time()

        self.historico = []

        self.erro_acumulado = 0
        self.mudancas_estado = 0

        self.ultimo_Ta = None
        self.taxa_variacao = 0

    def perceber(self, Ta, U, presenca):
        self.Ta = Ta
        self.U = U
        self.presenca = presenca

        if self.ultimo_Ta is not None:
            self.taxa_variacao = self.Ta - self.ultimo_Ta
        else:
            self.taxa_variacao = 0

        self.ultimo_Ta = Ta

    def delta_T(self):
        return self.Ta - self.Td

    def pode_agir(self):
        return (time.time() - self.ultima_acao) >= self.t_min

    def funcao_objetivo(self):
        erro = abs(self.Ta - self.Td)
        energia = 1 if self.ligado else 0
        return erro + energia

    def aprender(self, erro, mudou_estado):

        self.erro_acumulado += abs(erro)

        if mudou_estado:
            self.mudancas_estado += 1

        if self.erro_acumulado > 10:
            self.margem_tolerancia = max(0.5, self.margem_tolerancia - 0.1)
            self.erro_acumulado = 0

        if self.mudancas_estado > 5:
            self.margem_tolerancia = min(3.0, self.margem_tolerancia + 0.2)
            self.t_min = min(10, self.t_min + 0.5)
            self.mudancas_estado = 0

    def decidir(self):

        if not self.pode_agir():
            return self._resposta("Manter")

        estado_anterior = self.ligado
        acao = "Manter"

        ε = self.margem_tolerancia

        if not self.presenca:
            self.ligado = False
            acao = "Desligar"

        else:

            if self.Ta > self.Td + ε:

                if abs(self.Ta - self.Td) <= 2:
                    acao = "Manter"
                else:
                    self.ligado = True
                    acao = "Ligar"

            elif self.Ta < self.Td - ε:
                self.ligado = False
                acao = "Desligar"

            else:
                acao = "Manter"

        if self.U > 70:
            self.ligado = True
            acao = "Ligar"

        if self.taxa_variacao > 2:
            self.ligado = True

        if self.taxa_variacao < -2:
            self.ligado = False

        erro = self.delta_T()
        mudou = (estado_anterior != self.ligado)

        self.aprender(erro, mudou)

        if acao != "Manter":
            self.ultima_acao = time.time()

        self.historico.append({
            "Ta": self.Ta,
            "Td": self.Td,
            "U": self.U,
            "Ligado": self.ligado,
            "Acao": acao,
            "MargemTolerancia": self.margem_tolerancia,
            "t_min": self.t_min,
            "taxa_variacao": self.taxa_variacao,
            "funcao_objetivo": self.funcao_objetivo()
        })

        return self._resposta(acao)

    def medias_ultimas_10(self):
        ultimos = self.historico[-10:]

        if len(ultimos) == 0:
            return {
                "erro_medio": 0,
                "energia_media": 0,
                "taxa_variacao_media": 0
            }

        erro_medio = sum(h["funcao_objetivo"] for h in ultimos) / len(ultimos)
        energia_media = sum(1 if h["Ligado"] else 0 for h in ultimos) / len(ultimos)
        taxa_media = sum(h["taxa_variacao"] for h in ultimos) / len(ultimos)

        return {
            "erro_medio": round(erro_medio, 2),
            "energia_media": round(energia_media, 2),
            "taxa_variacao_media": round(taxa_media, 2)
        }

    def _resposta(self, acao):
        return {
            "acao": acao,
            "ligado": self.ligado,
            "margem_tolerancia": self.margem_tolerancia,
            "erro": abs(self.Ta - self.Td),
            "funcao_objetivo": self.funcao_objetivo(),
            "taxa_variacao": self.taxa_variacao,
            "historico": self.historico[-10:]
        }
    
    