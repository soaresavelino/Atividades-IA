# -*- coding: utf-8 -*-
import time

class AgenteTemperatura:

    def __init__(self):
        # Estado do sistema
        self.ligado = False
        
        # Memória
        self.historico = []
        
        # Aprendizado
        self.taxas_resfriamento = []
        self.taxas_aquecimento = []
        
        # Episódios
        self.temp_inicio = None
        self.tempo_inicio = None
        
        # Controle
        self.tempo_espera = 0
        
        # Parâmetros
        self.sigma = 1.0
        self.alpha = 1.0
        self.beta = 0.5
        self.k = 0.5
        
        self.tempo_global = 0

    # REGRA 2 — Percepção
    def perceber(self, Ta, Td):
        return Ta, Td, self.ligado

    # REGRA 3 — Memória
    def armazenar(self, percepcao):
        self.historico.append((self.tempo_global, percepcao))

    # REGRA 4 — Aprendizado
    def atualizar_aprendizado(self, Ta, Td):
        if self.temp_inicio is not None:
            delta_t = self.tempo_global - self.tempo_inicio
            
            if delta_t > 0:
                if self.ligado:  # resfriamento
                    r = (self.temp_inicio - Td) / delta_t
                    self.taxas_resfriamento.append(r)
                else:  # aquecimento
                    r = (Td - self.temp_inicio) / delta_t
                    self.taxas_aquecimento.append(r)
        
        self.temp_inicio = Ta
        self.tempo_inicio = self.tempo_global

    def media(self, lista):
        if len(lista) == 0:
            return None
        return sum(lista) / len(lista)

    # Decisão do agente
    def decidir(self, Ta, Td):
        
        # REGRA 1 — Espera
        if self.tempo_espera > 0:
            self.tempo_espera -= 1
            return "manter"
        
        # REGRA 5 — Função de custo
        J = self.alpha * abs(Ta - Td) + self.beta * (1 if self.ligado else 0)
        
        # REGRA 6 — Limite estatístico
        L = Td + 3 * self.sigma
        
        print("\nTemperatura:", Ta, "| Desejada:", Td)
        print("Custo J:", round(J, 2), "| Limite L:", round(L, 2))

        # REGRA 7 — Ligar sistema
        if Ta > L:
            if not self.ligado:
                self.ligado = True
                acao = "ligar"
            else:
                acao = "manter"

            # REGRA 8 — Espera no resfriamento
            r = self.media(self.taxas_resfriamento)
            if r:
                self.tempo_espera = min(3, int((Ta - Td) / r))
            else:
                self.tempo_espera = min(3, int(self.k * (Ta - Td)))

            return acao

        # REGRA 9 — Desligar sistema
        if Ta <= L and self.ligado:
            self.ligado = False
            return "desligar"

        # REGRA 10 — Espera no aquecimento
        if not self.ligado and Ta < Td:
            r = self.media(self.taxas_aquecimento)
            if r:
                self.tempo_espera = min(3, int((Td - Ta) / r))
            else:
                self.tempo_espera = min(3, int(self.k * (Td - Ta)))
            
            return "manter"

        # REGRA 11 — Manter estado
        return "manter"

    # REGRA 12 — Executar ação
    def agir(self, Ta, Td):
        percepcao = self.perceber(Ta, Td)
        
        self.armazenar(percepcao)
        self.atualizar_aprendizado(Ta, Td)
        
        acao = self.decidir(Ta, Td)
        
        print("Acao:", acao, "| Estado:", "Ligado" if self.ligado else "Desligado")
        print("Tempo de espera:", self.tempo_espera)
        
        self.tempo_global += 1
        
        return acao


# ---------------- TESTES ----------------

def testar(cenario, nome):
    agente = AgenteTemperatura()
    Td = 25
    
    print("\n=====", nome, "=====")
    
    for Ta in cenario:
        acao = agente.agir(Ta, Td)
        print("Resultado: Temp =", Ta, "->", acao)
        time.sleep(1)


# Cenários obrigatórios
testar([24.9, 25.1, 24.8, 25.2], "Cenario 1 - Oscilacao")
testar([30, 32, 35], "Cenario 2 - Calor extremo")
testar([28, 27, 26, 25, 24], "Cenario 3 - Resfriamento gradual")