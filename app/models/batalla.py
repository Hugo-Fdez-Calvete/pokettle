import random
import math
from app.services import pokemon_service

class Batalla:

    def _get_stat(self, pokemon_obj, stat_name):
        for stat in pokemon_obj.stats:
            if stat.get('name') == stat_name:
                return stat.get('value', 0)
        return 0
    def _get_move(self, pokemon_obj):
        ataques_con_power = [m for m in pokemon_obj.moves if m.get('power') is not None]
        return random.sample(ataques_con_power, 4)
    def __init__(self, mi_pokemon, rival_pokemon):
        self.jugador = mi_pokemon
        self.rival = rival_pokemon
        self.datos_pokemon_jugador = mi_pokemon.__dict__
        self.datos_pokemon_rival = rival_pokemon.__dict__
        self.vida_jugador = self._get_stat(mi_pokemon, "hp")
        self.max_vida_jugador = self.vida_jugador
        self.vida_rival = self._get_stat(rival_pokemon, "hp")
        self.max_vida_rival = self.vida_rival
        self.ataques_jugador = self._get_move(mi_pokemon)
        self.ataques_rival = self._get_move(rival_pokemon)
        self.turno = 0
        self.log = []
        self.ganador = None
    def calcular_dano(self, atacante, defensor, ataque):
        atk = self._get_stat(atacante, "attack")
        deff = self._get_stat(defensor, "defense")
        power = ataque.get("power", 0)
        if deff == 0:
            deff = 1
        dano = (power * (atk / deff)) / 10 + 2
        return max(1, int(dano))
    def aplicar_ataque(self, atacante, defensor, vida_defensor_actual, ataque):
        accuracy = ataque.get("accuracy", 100)
        if random.randint(1, 100) > accuracy:
            self.log.append(f"{atacante.name.capitalize()} usó {ataque['name'].capitalize()} y falló")
            return vida_defensor_actual
        dano = self.calcular_dano(atacante, defensor, ataque)
        vida_defensor_nueva = max(0, vida_defensor_actual - dano)
        self.log.append(
            f"{atacante.name.capitalize()} usó {ataque['name'].capitalize()}."
        )
        self.log.append(
            f"{defensor.name.capitalize()} perdió {dano} PS."
        )
        return vida_defensor_nueva
    def simular_turno(self, nombre_ataque_jugador):
        if self.ganador:
            return
        self.turno += 1
        self.log.append(f"Turno {self.turno}")
        ataque_jugador = next(
            (a for a in self.ataques_jugador if a["name"] == nombre_ataque_jugador),None)
        if not ataque_jugador:
            self.log.append("Ese ataque no existe.")
            return
        ataque_rival = random.choice(self.ataques_rival)
        vel_jugador = self._get_stat(self.jugador, "speed")
        vel_rival = self._get_stat(self.rival, "speed")
        if vel_jugador >= vel_rival:
            orden = [("jugador", ataque_jugador), ("rival", ataque_rival)]
        else:
            orden = [("rival", ataque_rival), ("jugador", ataque_jugador)]
        for turno_quien, ataque in orden:
            if self.ganador:
                break
            if turno_quien == "jugador" and self.vida_jugador > 0:
                self.vida_rival = self.aplicar_ataque(
                    self.jugador, self.rival, self.vida_rival, ataque
                )
                if self.vida_rival == 0:
                    self.ganador = self.jugador.name
                    self.log.append(f"Tu {self.jugador.name.capitalize()} ha ganado la batalla")
            
            elif turno_quien == "rival" and self.vida_rival > 0:
                self.vida_jugador = self.aplicar_ataque(
                    self.rival, self.jugador, self.vida_jugador, ataque
                )
                if self.vida_jugador == 0:
                    self.ganador = self.rival.name
                    self.log.append(f"{self.rival.name.capitalize()} rival ha ganado la batalla")