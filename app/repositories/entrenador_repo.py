from app.models.entrenador import Entrenador
from app.database.db import db 

def crear_entrenador(nombre: str, password_hash:str ):
    nuevo = Entrenador(nombre=nombre, password=password_hash)
    db.session.add(nuevo)
    db.session.commit()
    return nuevo 

def obtener_entrenador_por_nombre(nombre: str):
    return Entrenador.query.filter_by(nombre=nombre).first()


def obtener_todos_los_entrenadores():
    return Entrenador.query.all()