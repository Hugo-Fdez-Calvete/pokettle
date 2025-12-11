from werkzeug.security import generate_password_hash, check_password_hash
import app.repositories.entrenador_repo as entrenador_repo
##Logica 

def registrar_entrenador(nombre:str, password: str):
    existente = entrenador_repo.obtener_entrenador_por_nombre(nombre)

    if existente:
        return None
    
    password_hash = generate_password_hash(password)
    nuevo = entrenador_repo.crear_entrenador(nombre, password_hash)

    return nuevo


def autenticar_entrenador(nombre: str, password: str):
    entrenador = entrenador_repo.obtener_entrenador_por_nombre(nombre)

    if entrenador and check_password_hash(entrenador.password, password):
        return entrenador
    
    return None
