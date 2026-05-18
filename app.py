from flask import Flask, render_template, request

import string
import secrets

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/enviar", methods=["POST"])
def enviar():
    senha = obter_senha()
    return render_template("index.html", senha=senha)

def obter_senha():
    tamanho = request.form.get("len")
    maiusculas = (1 if request.form.get("maiusc") == "on" else 0)
    minusculas = (1 if request.form.get("minusc") == "on" else 0) 
    numeros = (1 if request.form.get("num") == "on" else 0) 
    simbolos = (1 if request.form.get("simb") == "on" else 0) 

    if(not tamanho or not tamanho.isdigit()):
        return "Tamanho inválido"

    tamanho = int(tamanho)

    if(tamanho < 6 or tamanho > 64):
        return "O tamanho deve estar entre 6 e 64"

    caracteres = ""
    if(maiusculas): caracteres += string.ascii_uppercase
    if(minusculas): caracteres += string.ascii_lowercase
    if(numeros): caracteres += string.digits
    if(simbolos): caracteres += "!@#$%&*?"

    if(not caracteres):
        return "Selecione pelo menos um tipo de caractere"

    senha = ""
    for i in range(0, tamanho):
        senha += secrets.choice(caracteres)

    return senha


if __name__ == "__main__":
    app.run()