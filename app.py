from flask import Flask, render_template, request

import string
import random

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

    if(not tamanho.isdigit() or int(tamanho)<=0):
        return "Tamanho inválido"

    tamanho = int(tamanho)

    caracteres = ""
    if(maiusculas): caracteres += string.ascii_uppercase
    if(minusculas): caracteres += string.ascii_lowercase
    if(numeros): caracteres += string.digits
    if(simbolos): caracteres += string.punctuation

    if(not caracteres):
        return caracteres

    senha = ""
    for i in range(0, tamanho):
        senha += random.choice(caracteres)

    return senha


if __name__ == "__main__":
    app.run(debug=True)