from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def inicio():
    return render_template("index.html")

@app.route("/proyectos")
def proyectos():
    return render_template("proyectos.html")

@app.route("/comunidades")
def comunidades():
    return render_template("comunidades.html")

@app.route("/herramientas")
def herramientas():
    return render_template("herramientas.html")


if __name__ == "__main__":
    app.run(debug=True)