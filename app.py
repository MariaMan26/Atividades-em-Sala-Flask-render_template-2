from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route("/")
def home():
    return redirect(url_for("login"))
    
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template("loginhtml.html")

    elif request.method == "POST":
        email = request.form['email']
        password = request.form['password']

        # Simulação de validação
        if email == 'teste@gmail.com' and password == 'Teste*123':
            return redirect(url_for('homepage'))
        else:
            return render_template("loginhtml.html", erro="E-mail ou senha incorretos.")

@app.route("/cadastro")
def cadastro():
    return render_template("cadastrohtml.html")

@app.route("/homepage")
def homepage():
    return render_template("homepagehtml.html")

@app.route("/pokeapi")
def pokeapi():
    return render_template("pokemonhtml.html")


if __name__ == "__main__":
    app.run()