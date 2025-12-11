from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField 
from wtforms.validators import DataRequired

class PokemonForm(FlaskForm):
    pokemon = StringField("Nombre del Pokemon", validators=[
        DataRequired(message="El campo no puede estar vacio")
    ])
    enviar = SubmitField("Añadir Pokemon")
