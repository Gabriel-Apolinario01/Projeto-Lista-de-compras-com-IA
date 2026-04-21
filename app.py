from flask import Flask, request, render_template, redirect, session
import google.generativeai as genai

app = Flask(__name__)
app.secret_key = "123"

# PRECISA COLOCAR A SUA API KEY AQUI
genai.configure(api_key="API_KEY")

model = genai.GenerativeModel("gemini-pro")

lista = []

# FUNÇÃO DA IA
def gerar_lista(prompt):
    resposta = model.generate_content(
        f"Crie uma lista de compras simples para: {prompt}. Apenas itens, um por linha."
    )

    texto = resposta.text
    itens = texto.split("\n")

    return [i.strip("- ").strip() for i in itens if i.strip() != ""]


# Página de login
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        nome = request.form.get("nome", "")
        idade = request.form.get("idade", "0")

        if idade.isdigit() and int(idade) >= 18:
            session["aprovado"] = True
            session["nome"] = nome
            return redirect("/")
        else:
            return "Acesso negado (menor de idade)"

    return render_template("login.html")


# Página principal
@app.route("/", methods=["GET", "POST"])
def home():
    if not session.get("aprovado"):
        return redirect("/login")

    global lista

    if request.method == "POST":
        item = request.form.get("item", "")

        if item.strip() != "" and item.lower() != "s":
            lista.append(item)

    return render_template("index.html", lista=lista, nome=session.get("nome"))


# ROTA DA IA
@app.route("/ia", methods=["POST"])
def ia():
    global lista

    prompt = request.form.get("prompt", "")

    if prompt:
        itens = gerar_lista(prompt)
        lista.extend(itens)

    return redirect("/")


# Logout
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")


if __name__ == "__main__":
    app.run(debug=True)