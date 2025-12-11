from flask import Blueprint,render_template,request,redirect,url_for,session
from app.services import pokemon_service
from app.forms.register_form import RegisterForm
from app.forms.login_form import LoginForm

from app.forms.pokemon_form import PokemonForm 
from app.services import entrenador_service
from functools import wraps


pokemons_bp = Blueprint("pokemons_bp", __name__, template_folder="templates")
def login_requerido(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        if not session.get("trainer"):
            return redirect(url_for("pokemons_bp.home"))
        return func(*args,**kwargs)
    return wrapper
    
@pokemons_bp.route("/registro", methods=["GET","POST"])
def registro():
    form = RegisterForm()
    if form.validate_on_submit():
        nombre = form.nombre.data.strip()
        password = form.password.data.strip()

        entrenador = entrenador_service.registrar_entrenador(nombre, password)
        
        if entrenador is None:
            return render_template("registro.html", form=form, error="nombre reigstrado")
        
        session["trainer"] = entrenador.nombre
        return redirect(url_for("pokemons_bp.pokemons"))

    return render_template("registro.html", form=form)

@pokemons_bp.route("/", methods=["GET","POST"])
def home():
    form = LoginForm()
    if form.validate_on_submit():
        nombre = form.nombre.data.strip()
        password = form.password.data.strip()

        entrenador = entrenador_service.autenticar_entrenador(nombre, password)

        if not entrenador:
            return render_template("index.html", form=form, error="nombre reigstrado")
        session["trainer"] = entrenador.nombre
        return redirect(url_for("pokemons_bp.pokemons"))

    return render_template("index.html", form=form)

@pokemons_bp.route("/pokemons/", methods=["GET", "POST"])
@login_requerido
def pokemons():
    trainer = session.get("trainer")  
    POKEMONS = pokemon_service.listar_pokemons()
    form = PokemonForm()

    
    if form.validate_on_submit():
        pokemon = form.pokemon.data.strip().lower()
        errores = []  
        if not pokemon_service.obtener_pokemon_por_nombre(nombre=pokemon):
            errores.append("El Pokémon seleccionado no es válido")

        if errores:
            return render_template("pokemons.html", pokemons=POKEMONS, form=form, errores=errores)

        session["selected_pokemon"] = pokemon 
        return redirect(url_for("batallas_bp.batallas"))
    
    return render_template("pokemons.html", pokemons=POKEMONS, form=form)


@pokemons_bp.route("/logout")
@login_requerido
def logout():
    session.clear()
    return redirect(url_for("pokemons_bp.home"))


@pokemons_bp.route("/pokemons/<int:id>/")
@login_requerido
def pokemon_detail(id):
    pokemon = pokemon_service.obtener_pokemon_por_id(id)
    if not pokemon:
        return "Pokémon no encontrado", 404

    categoria_peso = pokemon_service.clasificar_por_peso(pokemon)

    return render_template("pokemon_detail.html", pokemon=pokemon, categoria_peso=categoria_peso)