import requests
from flask import Flask, render_template, request

app = Flask(__name__)


@app.route('/')
def inicio():
    return render_template('index.html')


@app.route('/buscarcep')
def buscarcep():
    cep = request.args.get('cep', '').strip()
    numeros = cep
    if len(cep) == 9 and cep[5] == '-':
        numeros = cep[:5] + cep[6:]

    if len(numeros) != 8 or not numeros.isascii() or not numeros.isdigit():
        return render_template('index.html', cep=cep, erro='Digite um CEP com 8 números.')

    url = f'https://viacep.com.br/ws/{numeros}/json/'
    try:
        resposta = requests.get(url, timeout=5)
        resposta.raise_for_status()
        dados = resposta.json()
    except requests.RequestException:
        return render_template('index.html', cep=cep, erro='Falha na consulta. Tente de novo.')

    if dados.get('erro'):
        return render_template('index.html', cep=cep, erro='CEP não encontrado.')

    return render_template('index.html', cep=cep, endereco=dados)


if __name__ == '__main__':
    app.run()
