from database import db

class User(db.Model):
    __tablename__ = "usuario"

    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)


class Vehiculo(db.Model):
    __tablename__ = "vehiculo"

    id = db.Column(db.Integer, primary_key=True)
    patente = db.Column(db.String(20))
    estado = db.Column(db.String(200))
    usuario_id = db.Column(db.Integer, db.ForeignKey("usuario.id"))