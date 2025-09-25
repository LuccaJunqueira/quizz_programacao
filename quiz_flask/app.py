from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# Perguntas simples para teste
quizzes = [
    {
        "pergunta": "Quanto é 2 + 2?",
        "opcoes": ["3", "4", "5"],
        "correta": "4"
    },
    {
        "pergunta": "Qual comando exibe algo na tela em Python?",
        "opcoes": ["echo", "print", "show"],
        "correta": "print"
    },
    {
        "pergunta":"Qual palavra-chave define uma função em Python?",
        "opcoes": ["func", "def", "function"],
        "correta": "def"
    },
    {
        "pergunta": "Qual símbolo é usado para comentários em Python?",
        "opcoes": ["//", "#", "/* */"],
        "correta": "#"
    }
]

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/quiz/<int:n>", methods=["GET", "POST"])
def quiz(n):
    if n >= len(quizzes):
        return redirect("/final")

    pergunta = quizzes[n]

    if request.method == "POST":
        resposta_usuario = request.form.get("resposta")
        correta = resposta_usuario == pergunta["correta"]
        return render_template("result.html", correta=correta, numero=n)

    return render_template("quiz.html", pergunta=pergunta, numero=n)

@app.route("/final")
def final():
    return render_template("final.html")

if __name__ == "__main__":
    app.run(debug=True)
