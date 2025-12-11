import json
from app.models.pokemon import Pokemon
from pathlib import Path
##aceder a datos 
ruta_json = Path(__file__).resolve().parent.parent.parent / "app/data" / "pokemons.json" 

with open(ruta_json, "r", encoding="utf-8") as f:
    POKEMONS = json.load(f)

def obtener_pokemons():
    pokemons = []
    for p in POKEMONS:
        pokemon = Pokemon(
            id=p["id"],
            name=p["name"],
            height=p["height"],
            weight=p["weight"],
            stats=p["stats"],
            sprites=p["sprites"],
            moves=p["moves"],
            types=p["types"]
        )
        pokemons.append(pokemon)
    return pokemons

def pokemon_por_id(id):
    pokemons = obtener_pokemons()
    for p in pokemons:
        if p.id == id:
            return p
       
        

def pokemon_por_nombre(name):
    pokemons = obtener_pokemons()

    for p in pokemons:
        if p.name == name:
            return p
        
