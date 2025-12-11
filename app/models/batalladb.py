from sqlalchemy import Column, Integer,String,ForeignKey,DateTime,Text
from datetime import datetime
from app.services import pokemon_service
from app.database.db import db
from sqlalchemy.orm import relationship
class Batalla(db.model):
    __tablename__ = "batallas"
    id = Column(Integer, primary_key=True, autoincrement=True)
    entrenador_1_id = Column(Integer, ForeignKey("entrenadores.id"))
    entrenador_2_id = Column(Integer, ForeignKey("entrenadores.id"))
    id_pokemon_1 = Column(Integer)
    id_pokemon_2 = Column(Integer)
    fecha = Column(DateTime,default=datetime.now)
    resultado = Column(String)
    log = Column(Text)
