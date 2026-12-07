# INSTALAR UM PROGRAMA NO TERMINAL.
# pip install flask

from flask import Flask, render_template

# CRIA UMA VARIÁVEL 'app' COM AS FUNCIONALIDADES DO FLASK.
app = Flask(__name__)

# FUNÇÃO PARA CHAMAR O ARQUIVO PRINCIPAL PRINCIPAL (index.html).
@app.route('/')
def home():
    return render_template('index.html')

# O ENDEREÇO DO SITE MUDOU PARA 127.0.01:5000/sobre
@app.route('/sobre')
def sobre():
    # CARREGA A PÁGINA sobre.html
    return render_template('sobre.html')
@app.route('/servicos')
def servicos():
    return render_template('servicos.html')

# FUNÇÃO PARA EXECUTAR O ARQUIVO PYTHON (app.py).
if __name__ == '__main__':
    app.run(debug=True)