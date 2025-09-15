from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Perguntas simples para teste
quizzes = [
    {
        "pergunta": "Quanto é 2 + 2?",
        "opcoes": ["3", "4", "5"],
        "resposta": "4"
    },
    {
        "pergunta": "Qual comando exibe algo na tela em Python?",
        "opcoes": ["echo", "print", "show"],
        "resposta": "print"
    }
]

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/quiz/<int:n>", methods=["GET", "POST"])
def quiz(n):
    if n >= len(quizzes):
        return redirect(url_for("index"))

    pergunta = quizzes[n]

    if request.method == "POST":
        resposta_usuario = request.form.get("resposta")
        correta = resposta_usuario == pergunta["resposta"]
        return render_template("result.html", correta=correta, numero=n)

    return render_template("quiz.html", pergunta=pergunta, numero=n)

if __name__ == "__main__":
    app.run(debug=True)
