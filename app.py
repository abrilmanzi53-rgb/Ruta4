from flask import Flask
from database import db
from models import User, Vehiculo

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.secret_key = "clave-secreta"

db.init_app(app)

from flask import Flask, render_template, request, redirect, session
from werkzeug.security import generate_password_hash, check_password_hash

#RUTAS
@app.route("/")
def inicio():
    return render_template("inicio.html")


@app.route("/servicios")
def servicios():
    return render_template("servicios.html")


@app.route("/contacto", methods=["GET", "POST"])
def contacto():
    return render_template("contacto.html")

#REGISTRO
@app.route("/registro", methods=["GET", "POST"])
def registro():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        if User.query.filter_by(email=email).first():
            return "Ese usuario ya existe"

        nuevo = User(
            email=email,
            password=generate_password_hash(password)
        )

        db.session.add(nuevo)
        db.session.commit()

        session["user_id"] = nuevo.id
        return redirect("/vehiculo")

    return render_template("user.html")

#Login
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        usuario = User.query.filter_by(email=email).first()

        if usuario and check_password_hash(usuario.password, password):
            session["user_id"] = usuario.id
            return redirect("/vehiculo")

        return "Email o contraseña incorrectos"

    return render_template("login.html")

#My Car
@app.route("/vehiculo")
def vehiculo():
    if "user_id" not in session:
        return redirect("/login")

    vehiculo = Vehiculo.query.filter_by(usuario_id=session["user_id"]).first()
    return render_template("vehiculo.html", vehiculo=vehiculo)

#Logout
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

if __name__ == '__main__':
    app.run(debug=True)