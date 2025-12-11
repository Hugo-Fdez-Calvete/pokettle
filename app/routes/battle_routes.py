from flask import Blueprint,render_template,request,redirect,url_for, session
from functools import wraps
from app.services import pokemon_service
from app.models.batalla import Batalla
import random

batallas_bp = Blueprint("batallas_bp", __name__, template_folder="templates")

def pokemon_requerido(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        if "selected_pokemon" not in session:
            return redirect(url_for("pokemons_bp.pokemons"))
        return func(*args, **kwargs)
    return wrapper

@batallas_bp.route("/batallas/", methods=["GET", "POST"])
@pokemon_requerido
def batallas():
    trainer = session["trainer"]
    pokemon_name = session["selected_pokemon"]
    mi_pokemon = pokemon_service.obtener_pokemon_por_nombre(pokemon_name)

    if not mi_pokemon:
        return "Pokémon del entrenador no encontrado", 404
    battle_state = session.get("battle_state")

    if not battle_state:
        todos = pokemon_service.listar_pokemons()
        available_rivals = []

        for p in todos:
            if p.name.lower() != pokemon_name.lower(): 
                available_rivals.append(p)

        if len(available_rivals) == 0:
            return "No hay rivales disponibles", 500
        
        rival_pokemon = random.choice(available_rivals)
        battle = Batalla(mi_pokemon, rival_pokemon)
        state_to_save = battle.__dict__.copy()
        state_to_save['jugador_name'] = mi_pokemon.name
        state_to_save['rival_name'] = rival_pokemon.name
        state_to_save.pop('jugador')
        state_to_save.pop('rival')

        session["battle_state"] = state_to_save

    else:
        rival_name = battle_state.get("rival_name")
        if not rival_name: 
            session.pop("battle_state", None)
            return redirect(url_for("batallas_bp.batallas"))
        
        rival_pokemon = pokemon_service.obtener_pokemon_por_nombre(rival_name)
        battle = Batalla(mi_pokemon, rival_pokemon)
        battle.__dict__.update(battle_state)

        battle.jugador = mi_pokemon
        battle.rival = rival_pokemon

    if request.method == "POST":
        accion = request.form.get("accion")

        if accion == "atacar" and not battle.ganador:
            ataque_seleccionado = request.form.get("ataque")
            battle.simular_turno(ataque_seleccionado)
            state_to_save = battle.__dict__.copy()
            state_to_save['jugador_name'] = mi_pokemon.name
            state_to_save['rival_name'] = rival_pokemon.name
            state_to_save.pop('jugador')
            state_to_save.pop('rival')

            session["battle_state"] = state_to_save

        elif accion == "nueva_batalla":
            session.pop("battle_state", None)
            return redirect(url_for("batallas_bp.batallas"))
        
    return render_template(
        "batallas.html",
        trainer=trainer,
        pokemon=mi_pokemon,
        rival_pokemon=rival_pokemon,
        battle_state=battle.__dict__,
        battle_log=battle.log,
        battle_ganador=battle.ganador,
    )
