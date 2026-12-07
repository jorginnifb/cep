import re

import requests
from flask import Flask, render_template, request

app = Flask(__name__)


@app.get("/")
def inicio():
    return render_template("index.html")


@app.get("/buscarcep")
def buscarcep():
    cep = request.args.get("cep", "").strip()
    endereco = None
    erro = None

    if not re.fullmatch(r"[0-9]{5}-?[0-9]{3}", cep):
        erro = "Digite os 8 números do CEP, com ou sem hífen."
    else:
        numeros = cep.replace("-", "")
        try:
            resposta = requests.get(f"https://viacep.com.br/ws/{numeros}/json/", timeout=5)
            resposta.raise_for_status()
            dados = resposta.json()
            if dados.get("erro"):
                erro = "CEP não encontrado."
            else:
                endereco = dados
        except requests.RequestException:
            erro = "Não foi possível consultar o ViaCEP. Tente novamente."

    return render_template("index.html", cep=cep, endereco=endereco, erro=erro)


if __name__ == "__main__":
    app.run()
