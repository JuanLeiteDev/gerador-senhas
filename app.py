from flask import Flask, render_template, request

import string
import secrets
import json

app = Flask(__name__)

@app.route("/")
def home():
    historico = carregar_historico()
    return render_template("index.html", historico=historico)

@app.route("/enviar", methods=["POST"])
def enviar():

    tamanho = request.form.get("len")

    if(not tamanho or not tamanho.isdigit()):
        return render_template("index.html", historico=carregar_historico())

    tamanho = int(tamanho)

    if(tamanho < 6 or tamanho > 64):
        return render_template("index.html", historico=carregar_historico())
    
    maiusculas = (1 if request.form.get("maiusc") == "on" else 0)
    minusculas = (1 if request.form.get("minusc") == "on" else 0) 
    numeros = (1 if request.form.get("num") == "on" else 0) 
    simbolos = (1 if request.form.get("simb") == "on" else 0)

    senha = obter_senha(tamanho, maiusculas, minusculas, numeros, simbolos)
    if not senha: return render_template("index.html", historico=carregar_historico())

    forca = calcular_forca(tamanho, maiusculas, minusculas, numeros, simbolos)

    nova_senha = {
        "senha": str(senha),
        "tamanho": str(len(senha)),
        "forca": str(forca)
    }
    historico = carregar_historico()
    historico.insert(0, nova_senha)
    salvar_historico(historico[:5])

    return render_template("index.html", senha=senha, forca=forca, historico=historico)

def carregar_historico():
    try:
        with open("historico.json", "r", encoding="UTF-8") as file:
            return json.load(file)
    except Exception:
        return []
    
def salvar_historico(historico):
    with open("historico.json", "w", encoding="UTF-8") as file:
        json.dump(historico, file, indent=4, ensure_ascii=False)

def calcular_forca(tamanho, maiusculas, minusculas, numeros, simbolos) -> str:
    pontos = 0
    if tamanho >= 20: pontos += 2
    elif tamanho >= 8: pontos += 1
    if maiusculas: pontos += 1
    if minusculas: pontos += 1
    if numeros: pontos += 1
    if simbolos: pontos += 1

    if pontos <= 2: return "Fraca"
    if pontos <= 4: return "Média"
    return "Forte"

def obter_senha(tamanho, maiusculas, minusculas, numeros, simbolos) -> str | None: 
    caracteres = ""
    if(maiusculas): caracteres += string.ascii_uppercase
    if(minusculas): caracteres += string.ascii_lowercase
    if(numeros): caracteres += string.digits
    if(simbolos): caracteres += "!@#$%&*?"

    if(not caracteres):
        return None

    senha = ""
    for i in range(0, tamanho):
        senha += secrets.choice(caracteres)

    return senha


if __name__ == "__main__":
    app.run()