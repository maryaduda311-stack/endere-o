
from flask import Flask, render_template, request
import requests

app = Flask(__name__)

@app.route('/')
def inicio():
    return render_template('index.html')


@app.route('/buscarcep', methods=['POST'])
def buscarcep():
    cep = request.form.get('cep')

    url = f'https://viacep.com.br/ws/{cep}/json/'
    response = requests.get(url)
    dados = response.json()

    return render_template('index.html', dados=dados)


if __name__ == '__main__':
    app.run(debug=True)
