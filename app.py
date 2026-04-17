from flask import Flask, render_template, request, redirect
from agente import AgenteTemperaturaAprendizado

app = Flask(__name__)

agente = AgenteTemperaturaAprendizado()


@app.route("/", methods=["GET", "POST"])
def home():

    resultado = {
        "acao": "Aguardando...",
        "ligado": agente.ligado,
        "margem_tolerancia": agente.margem_tolerancia,
        "erro": 0,
        "funcao_objetivo": 0,
        "taxa_variacao": 0,
        "historico": [],
        "medias": {
            "erro_medio": 0,
            "energia_media": 0,
            "taxa_variacao_media": 0
        }
    }

    if request.method == "POST":

        Ta = float(request.form["Ta"])
        Td = float(request.form["Td"])
        U = float(request.form["U"])
        presenca = request.form.get("Presenca") == "on"

        agente.Td = Td
        agente.perceber(Ta, U, presenca)

        resultado = agente.decidir()
        resultado["historico"] = agente.historico[-10:]
        resultado["medias"] = agente.medias_ultimas_10()

    return render_template("index.html", resultado=resultado)


@app.route("/reset")
def reset():
    global agente
    agente = AgenteTemperaturaAprendizado()
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)