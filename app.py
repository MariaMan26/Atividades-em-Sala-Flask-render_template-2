from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route("/")
def home():
    return redirect(url_for("login"))
    
@app.route("/login")
def login():
    return render_template("loginhtml.html")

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