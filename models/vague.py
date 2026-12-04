from models.affichage import Affichage
from models.vue import VueInfoTour
from .character import Entity, Enemy
from .item import Item
from .player import Player
from function.generator import random_list
import random
from typing import List, Dict
import copy

def format_entities(entities: List[dict]) -> str:
    return "\n".join(
        f"{e['name']} (PV: {e['health']}/{e['max_health']})"
        for e in entities if e["health"] > 0
    )

def show_event(evenement: str, vague: object):
    Affichage.display_vue(VueInfoTour(vague.player.get_team_alive(), evenement, vague.ennemies))

COUNT_TEAM_ENEMIES = 3
class Vague:
    def __init__(self, vague: int = 1, player: Player | None = None, ennemies: List[Enemy] = [], waves: List[dict] = [], difficulties: List[dict] = [], items: Dict[str, Item] = {}):
        self.vague = vague
        self.player = player
        self.ennemies = ennemies
        self.waves = waves
        self.difficulties = difficulties
        self.items = items
        self.on_turn = None

    def get_difficulty(self) -> int:
        return min((self.vague - 1) // 30 + 1, len(self.difficulties))

    def create_enemy(self, ennemy_info: dict, difficulty: dict) -> Enemy:
        return Enemy(
            ennemy_info["name"],
            int(ennemy_info["health"] * difficulty["health_multiplier"]),
            int(ennemy_info["power_attack"] * difficulty["attack_multiplier"]),
            int(ennemy_info["power_defense"] * difficulty["defense_multiplier"]),
            [self.items[n] for n in ennemy_info.get("dropable", []) if n in self.items]
        )

    def get_difficulty_config(self) -> dict:
        lap = self.get_difficulty()
        default = {"lap": lap, "health_multiplier": 1, "attack_multiplier": 1, "defense_multiplier": 1, "item_multiplier": 1}
        return next((d for d in self.difficulties if d["lap"] == lap), default)

    def generate_monsters_next_waves(self, monsters: List[dict], wave: dict) -> List[Enemy]:
        if len(monsters) < COUNT_TEAM_ENEMIES:
            next_wave = next((w for w in self.waves if w["start_number"] > wave["end_number"]), None)
            if next_wave:
                additional_monsters = random.sample(next_wave["monsters"], COUNT_TEAM_ENEMIES - len(monsters))
                monsters = monsters + additional_monsters

        elif len(monsters) > COUNT_TEAM_ENEMIES:
            monsters = random.sample(monsters, COUNT_TEAM_ENEMIES)

        return monsters

    def pick_enemies(self) -> List[Enemy]:
        number = (self.vague - 1) % 30 + 1
        wave = next((w for w in self.waves if w["start_number"] <= number <= w["end_number"]), None)
        if wave is None:
            self.ennemies = []
            return self.ennemies

        difficulty = self.get_difficulty_config()
        monsters = copy.deepcopy(wave["monsters"])
        if len(monsters) != COUNT_TEAM_ENEMIES:
            monsters = self.generate_monsters_next_waves(monsters, wave)


        self.ennemies = [
            self.create_enemy(ennemy_info, difficulty)
            for ennemy_info in monsters
        ]

        return self.ennemies

    def restore(self, vague:int, saved_ennemies: List[dict], ennemy_docs: List[dict]):
        self.vague = vague
        templates = {doc["name"]: doc for doc in ennemy_docs}
        difficulty = self.get_difficulty_config()

        self.ennemies = []
        for saved_ennemy in saved_ennemies:
            if saved_ennemy["name"] in templates and saved_ennemy["health"] > 0:
                ennemy = self.create_enemy(templates[saved_ennemy["name"]], difficulty)
                ennemy.set_health(saved_ennemy["health"])
                self.ennemies.append(ennemy)

    def death_ennemy(self, ennemy: Enemy):
        if ennemy in self.ennemies:
            self.ennemies.remove(ennemy)

            if self.player:
                self.player.add_items(ennemy.drop_loot(multiplier=self.get_difficulty_config().get("item_multiplier", 1.0)))

    def get_ennemies_death(self) -> List[Enemy]:
        return [ennemy for ennemy in self.ennemies if not ennemy.is_alive()]

    def add_score(self, score: int):
        if self.player:
            self.player.score += score

        self.vague += 1

    def describe_attack(self, attacker: Entity, target: Entity, damage: int) -> str:
        if target.is_death():
            return f"{target.name} a été vaincu par {attacker.name} !"

        return f"{attacker.name} inflige {damage} degats a {target.name}"

    def save_event(self, message: str) -> dict:
        return {
            "message": message,
            "team": [Character.to_dict() for Character in self.player.characters],
            "enemies": [Enemy.to_dict() for Enemy in self.ennemies],
        }

    def play_vague_round(self, allies_choose, monster_choose):
        monster_choose.target = allies_choose

        while allies_choose.is_alive() and monster_choose.is_alive():
            for character in self.player.get_team_alive():
                if not monster_choose.is_alive():
                    break

                event = character.play_turn(self)
                if event:
                    show_event(event, self)

                if character.target and not character.target.is_alive():
                    self.death_ennemy(character.target)

            if monster_choose.is_alive():
                event = monster_choose.play_turn()
                if event:
                    show_event(event, self)

        return allies_choose.is_alive()

    def play_vague(self):
        player = self.player
        if not player:
            return False

        if not self.ennemies:
            self.pick_enemies()

        if not self.ennemies:
            return False

        while self.ennemies and player.is_team_alive():
            allies_choose = random_list(player.characters)
            monster_choose = random_list(self.ennemies)

            self.play_vague_round(allies_choose, monster_choose)
            if not monster_choose.is_alive():
                self.death_ennemy(monster_choose)

        if player.is_team_alive():
            self.add_score(1)
            return self.play_vague()