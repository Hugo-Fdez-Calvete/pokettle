import app.repositories.pokemon_repo as pokemon_repo
##Logica 

def listar_pokemons():
    return pokemon_repo.obtener_pokemons()

def obtener_pokemon_por_id(id):
    if id == 0 or id is None:
        return None
    return pokemon_repo.pokemon_por_id(id)

def obtener_pokemon_por_nombre(nombre):
    if not nombre:
        return None
    return pokemon_repo.pokemon_por_nombre(nombre)


def clasificar_por_peso(pokemon):
    if pokemon.weight < 100:
        return "Ligero"
    elif pokemon.weight <= 500:
        return "Normal"
    return "Pesado"



