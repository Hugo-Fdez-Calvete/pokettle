from sqlalchemy import Column, Integer,String
from werkzeug.security import generate_password_hash
from app.database.db import db
class Entrenador(db.Model):
    __tablename__ = "entrenadores"
    id = Column(Integer, primary_key=True,autoincrement=True )
    nombre = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False)

    def set_password(self, plain_password):
        self.password = generate_password_hash(plain_password)
