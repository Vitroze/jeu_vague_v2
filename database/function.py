from .connect import is_connected, execute_query, get_last_insert_rowid
from models.database import CharacterSaveDB, MonsterSaveDB
from typing import List

@is_connected
def is_exist_character(name, ennemy:bool=False):
    return execute_query("SELECT * FROM characters WHERE name = ? AND is_ennemy = ?", (name, ennemy)) != []


def is_validate_data_character(fc):
    def callback(*args, **kwars):
        if len(args) < 1 or not isinstance(args[0], dict):
            print("Merci de donner les données du personnage !")
            return

        character = args[0]
        if (not character.get("name")
            or not character.get("health")
            or not character.get("power_attack")
            or not character.get("power_defense")
            or character.get("is_ennemy") is None):
            print("Les données du personnage ne sont pas valides !")
            return

        return fc(*args, **kwars)
    return callback

@is_connected
@is_validate_data_character
def update_character(setup: dict, id_object: int):
    drop_item_ids = None
    if "dropable" in setup or not setup.get("is_ennemy"):
        drop_item_ids = []
        for item_name in setup.get("dropable", []):
            item_row = execute_query("SELECT id FROM items WHERE name = ? COLLATE NOCASE", (item_name,))
            if not item_row:
                raise ValueError(f"Objet de drop introuvable : {item_name}")
            drop_item_ids.append(item_row[0]["id"])

    execute_query("UPDATE characters SET name = ?, health = ?, power_attack = ?, power_defense = ?, is_ennemy = ? WHERE id = ?",
                 (setup.get("name"), setup.get("health"), setup.get("power_attack"), setup.get("power_defense"), setup.get("is_ennemy"), id_object))
    if drop_item_ids is not None:
        execute_query("DELETE FROM character_drops WHERE id_character = ?", (id_object,))
        for item_id in dict.fromkeys(drop_item_ids):
            execute_query("INSERT INTO character_drops (id_character, id_item) VALUES (?, ?)",
                          (id_object, item_id))
    print("Vous avez mise à jour le personnage !")

@is_connected
@is_validate_data_character
def save_character(setup: dict, id_object: int = None):
    if id_object is not None:
        update_character(setup, id_object)
        return

    if is_exist_character(setup.get("name"), setup.get("is_ennemy")):
        update_character(setup, execute_query("SELECT id FROM characters WHERE name = ? AND is_ennemy = ?", (setup.get("name"), setup.get("is_ennemy")))[0]["id"])
        return

    drop_item_ids = []
    if setup.get("is_ennemy"):
        for item_name in setup.get("dropable", []):
            item_row = execute_query("SELECT id FROM items WHERE name = ? COLLATE NOCASE", (item_name,))
            if not item_row:
                raise ValueError(f"Objet de drop introuvable : {item_name}")
            drop_item_ids.append(item_row[0]["id"])

    execute_query("INSERT INTO characters (name, health, power_attack, power_defense, is_ennemy) VALUES (?, ?, ?, ?, ?)",
                 (setup.get("name"), setup.get("health"), setup.get("power_attack"), setup.get("power_defense"), setup.get("is_ennemy")))
    character_id = get_last_insert_rowid()
    for item_id in dict.fromkeys(drop_item_ids):
        execute_query("INSERT INTO character_drops (id_character, id_item) VALUES (?, ?)",
                      (character_id, item_id))

@is_connected
def delete_character(id_object: int = None):
    if not id_object:
        print("Vous devez spécifié un id pour supprimer le personnage !")
        return

    execute_query("DELETE FROM character_drops WHERE id_character = ?", (id_object,))
    execute_query("DELETE FROM characters WHERE id = ?", (id_object,))
    print("Votre personnage a été supprimer !")

@is_connected
def get_ennemies_in_db():
    return list(execute_query("SELECT * FROM characters WHERE is_ennemy = ?", (True,)))

@is_connected
def get_allies_in_db():
    return list(execute_query("SELECT * FROM characters WHERE is_ennemy = ?", (False,)))

@is_connected
def get_characters():
    return list(execute_query("SELECT * FROM characters"))

@is_connected
def get_scores():
    return execute_query("SELECT scores.id, players.player_name, scores.score FROM scores JOIN players ON players.id = scores.player_id ORDER BY scores.score DESC")

@is_connected
def get_score(player_name: str):
    score_row = execute_query("SELECT scores.score FROM scores JOIN players ON players.id = scores.player_id WHERE players.player_name = ? COLLATE NOCASE", (player_name,))
    if not score_row:
        return None

    return score_row[0]["score"]

@is_connected
def get_playerdata_username(username: str):
    return execute_query("SELECT * FROM players WHERE player_name = ? COLLATE NOCASE", (username,))

@is_connected
def is_exist_username(username: str):
    return get_playerdata_username(username) != []

def is_best_score(scores: int, best_score: int):
    return scores > best_score

@is_connected
def get_score_by_playername(username: str):
    score_row = execute_query("SELECT scores.score FROM scores JOIN players ON players.id = scores.player_id WHERE players.player_name = ? COLLATE NOCASE", (username,))
    if not score_row:
        return None

    return score_row[0]["score"]

@is_connected
def update_score(username:str, scores:int):
    is_score = get_score_by_playername(username)
    if is_score is None:
        print(f"Le joueur {username} n'a pas de score enregistré.")
        return

    execute_query("UPDATE scores SET score = ? WHERE player_id = (SELECT id FROM players WHERE player_name = ? COLLATE NOCASE)", (scores, username))

@is_connected
def add_score(username: str, score: int):
    if get_score_by_playername(username) is not None:
        update_score(username, score)
        return

    player_row = get_playerdata_username(username)
    if player_row:
        player_id = player_row[0]["id"]
    else:
        execute_query("INSERT INTO players (player_name) VALUES (?)", (username,))
        player_id = get_last_insert_rowid()

    execute_query("INSERT INTO scores (player_id, score) VALUES (?, ?)", (player_id, score))

@is_connected
def delete_score(id_object: int):
    if not id_object:
        print("Vous devez spécifier un identifiant pour supprimer le score !")
        return

    execute_query("DELETE FROM scores WHERE id = ?", (id_object,))
    print("Le score a été supprimé.")

@is_connected
def get_items():
    return execute_query(
        "SELECT id, name, item_type, power_bonus_attack AS power_attack, "
        "power_bonus_defense AS power_defense, add_health, name_rarity AS rarity "
        "FROM items"
    )

def is_validate_data_item(fc):
    def callback(*args, **kwars):
        if len(args) < 1 or not isinstance(args[0], dict):
            print("Merci de donner les données de l'item !")
            return

        item = args[0]

        if not item.get("name") or item.get("name") == "":
            print("Le nom de l'item est invalide !")
            return

        if not item.get("rarity") or item.get("rarity") == "":
            print("La rareté de l'item est invalide !")
            return

        if not isinstance(item.get("effect"), dict):
            print("L'effet de l'item est invalide !")
            return

        if  not item.get("item_type") or item.get("item_type") == "":
            print("Le type de l'item est invalide !")
            return

        return fc(*args, **kwars)
    return callback

@is_connected
def is_exist_item(name):
    return execute_query("SELECT * FROM items WHERE name = ? COLLATE NOCASE", (name,)) != []

@is_connected
@is_validate_data_item
def save_item(setup: dict, id_object: int = None):
    if id_object is not None:
        execute_query("UPDATE items SET name = ?, power_bonus_attack = ?, power_bonus_defense = ?, add_health = ?, name_rarity = ?, item_type = ? WHERE id = ?",
                      (setup.get("name"),
                       setup.get("effect") and setup.get("effect").get("power_attack") or 0,
                       setup.get("effect") and setup.get("effect").get("power_defense") or 0,
                       setup.get("effect") and setup.get("effect").get("health") or 0,
                       setup.get("rarity"),
                       setup.get("item_type"),
                       id_object))
        print("Vous avez mise à jour l'item !")
        return

    if is_exist_item(setup.get("name")):
        print(setup)
        execute_query("UPDATE items SET name = ?, power_bonus_attack = ?, power_bonus_defense = ?, add_health = ?, name_rarity = ?, item_type = ? WHERE name = ? COLLATE NOCASE",
                      (setup.get("name"),
                       setup.get("effect") and setup.get("effect").get("power_attack") or 0,
                       setup.get("effect") and setup.get("effect").get("power_defense") or 0,
                       setup.get("effect") and setup.get("effect").get("health") or 0,
                       setup.get("rarity"),
                       setup.get("item_type"),
                       setup.get("name"))
                    )
        print("Vous avez mise à jour l'item !")
        return

    execute_query("INSERT INTO items (name, power_bonus_attack, power_bonus_defense, add_health, name_rarity, item_type) VALUES (?, ?, ?, ?, ?, ?)",
                  (setup.get("name"), setup.get("effect") and setup.get("effect").get("power_attack") or 0, setup.get("effect") and setup.get("effect").get("power_defense") or 0, setup.get("effect") and setup.get("effect").get("health") or 0, setup.get("rarity"), setup.get("item_type")))
    print(f"Vous avez crée l'item : {setup.get("name")}")

@is_connected
def delete_item(id_object: int = None):
    if not id_object:
        print("Vous devez spécifié un id pour supprimer l'item !")
        return

    execute_query("DELETE FROM character_drops WHERE id_item = ?", (id_object,))
    execute_query("DELETE FROM items WHERE id = ?", (id_object,))

    print("Votre item a été supprimer !")

@is_connected
def get_rarities():
    rarities = execute_query("SELECT name, drop_rate FROM rarity")
    return {rarity["name"]: rarity["drop_rate"] for rarity in rarities}

@is_connected
def get_waves():
    all_waves = execute_query(
        "SELECT vague.id, vague.start_number, vague.end_number, vague_monsters.id AS wave_monster_id, "
        "characters.id AS character_id, characters.name, characters.health, characters.power_attack, "
        "characters.power_defense, characters.is_ennemy, items.name AS drop_item_name "
        "FROM vague "
        "LEFT JOIN vague_monsters ON vague_monsters.id_vague = vague.id "
        "LEFT JOIN characters ON characters.id = vague_monsters.id_character "
        "LEFT JOIN character_drops ON character_drops.id_character = characters.id "
        "LEFT JOIN items ON items.id = character_drops.id_item"
    )
    all_waves_dict = {}
    monsters_by_wave = {}
    for wave in all_waves:
        wave_id, start_number, end_number = wave["id"], wave["start_number"], wave["end_number"]
        monster_name, monster_health, monster_power_attack, monster_power_defense, monster_is_ennemy = wave["name"], wave["health"], wave["power_attack"], wave["power_defense"], wave["is_ennemy"]

        if wave_id not in all_waves_dict:
            all_waves_dict[wave_id] = {"start_number": int(start_number), "end_number": int(end_number), "monsters": []}
        if monster_name:
            monster_key = (wave_id, wave["wave_monster_id"])
            if monster_key not in monsters_by_wave:
                monster = {
                    "name": monster_name,
                    "health": monster_health,
                    "power_attack": monster_power_attack,
                    "power_defense": monster_power_defense,
                    "is_ennemy": bool(monster_is_ennemy),
                    "dropable": []
                }
                monsters_by_wave[monster_key] = monster
                all_waves_dict[wave_id]["monsters"].append(monster)

            if wave["drop_item_name"]:
                monsters_by_wave[monster_key]["dropable"].append(wave["drop_item_name"])

    return list(all_waves_dict.values())

@is_connected
def is_exist_wave(start_number, end_number):
    return execute_query("SELECT * FROM vague WHERE start_number = ? AND end_number = ?", (start_number, end_number)) != []

@is_connected
def save_wave(setup: dict):
    if not setup.get("start_number") or not setup.get("end_number") or not setup.get("monsters"):
        print("Les données de la vague ne sont pas valides !")
        return

    if is_exist_wave(setup.get("start_number"), setup.get("end_number")):
        return

    execute_query("INSERT INTO vague (start_number, end_number) VALUES (?, ?)", (setup.get("start_number"), setup.get("end_number")))
    wave_id = get_last_insert_rowid()
    for monster in setup.get("monsters"):
        character_row = execute_query("SELECT id FROM characters WHERE name = ? COLLATE NOCASE", (monster.get("name"),))
        if not character_row:
            print(f"Le monstre {monster.get("name")} n'existe pas dans la base de donnée !")
            continue

        execute_query("INSERT INTO vague_monsters (id_character, id_vague) VALUES (?, ?)", (character_row[0]["id"], wave_id))


@is_connected
def get_difficulties():
    return list(execute_query("SELECT * FROM difficulty"))

def is_validate_data_difficulty(fc):
    def callback(*args, **kwars):
        if len(args) < 1 or not isinstance(args[0], dict):
            print("Merci de donner les données de la difficulté !")
            return

        difficulty = args[0]

        if (not difficulty.get("lap")
            or not difficulty.get("health_multiplier")
            or not difficulty.get("attack_multiplier")
            or not difficulty.get("defense_multiplier")
            or not difficulty.get("item_multiplier")):
            print("Les données de la difficulté ne sont pas valides !")
            return

        return fc(*args, **kwars)
    return callback

@is_connected
def is_exist_difficulty(lap):
    return execute_query("SELECT * FROM difficulty WHERE lap = ?", (lap,)) != []

@is_connected
@is_validate_data_difficulty
def save_difficulty(setup: dict):
    if is_exist_difficulty(setup.get("lap")):
        execute_query("UPDATE difficulty SET health_multiplier = ?, attack_multiplier = ?, defense_multiplier = ?, item_multiplier = ? WHERE lap = ?",
                      (setup.get("health_multiplier"), setup.get("attack_multiplier"), setup.get("defense_multiplier"), setup.get("item_multiplier"), setup.get("lap")))
        print("Vous avez mise à jour la difficulté !")
        return

    execute_query("INSERT INTO difficulty (lap, health_multiplier, attack_multiplier, defense_multiplier, item_multiplier) VALUES (?, ?, ?, ?, ?)",
                  (setup.get("lap"), setup.get("health_multiplier"), setup.get("attack_multiplier"), setup.get("defense_multiplier"), setup.get("item_multiplier")))
    print(f"Vous avez crée la difficulté : {setup.get("lap")}")


@is_connected
def save_game(player_name:str, score:int, team:List[CharacterSaveDB], ennemies:List[MonsterSaveDB], items:List, vague:int):
    saved_team = []
    for character in team:
        if not isinstance(character, dict):
            character = character.__dict__()

        character_row = execute_query("SELECT id FROM characters WHERE name = ? COLLATE NOCASE", (character.get("name"),))
        if not character_row:
            raise ValueError(f"Personnage introuvable : {character.get("name")}")

        equipment_ids = []
        for item in character.get("equipement", []):
            item_row = execute_query("SELECT id FROM items WHERE name = ? COLLATE NOCASE", (item,))
            if not item_row:
                raise ValueError(f"Objet introuvable : {item}")

            equipment_ids.append(item_row[0]["id"])

        saved_team.append((character, character_row[0]["id"], equipment_ids))

    saved_ennemies = []
    for monster in ennemies:
        if not isinstance(monster, dict):
            monster = monster.__dict__()

        character_row = execute_query("SELECT id FROM characters WHERE name = ? COLLATE NOCASE", (monster.get("name"),))
        if not character_row:
            raise ValueError(f"Ennemi introuvable : {monster.get("name")}")
        saved_ennemies.append((monster, character_row[0]["id"]))

    inventory_ids = []
    for item in items:
        if not isinstance(item, str):
            item = item.name

        item_row = execute_query("SELECT id FROM items WHERE name = ? COLLATE NOCASE", (item,))
        if not item_row:
            raise ValueError(f"Objet introuvable : {item}")
        inventory_ids.append(item_row[0]["id"])

    delete_save(player_name)

    player_row = execute_query("SELECT id FROM players WHERE player_name = ? COLLATE NOCASE", (player_name,))
    if player_row:
        player_id = player_row[0]["id"]
    else:
        execute_query("INSERT INTO players (player_name) VALUES (?)", (player_name,))
        player_id = get_last_insert_rowid()

    score_row = execute_query("SELECT id FROM scores WHERE player_id = ?", (player_id,))
    if score_row:
        score_id = score_row[0]["id"]
        execute_query("UPDATE scores SET score = ? WHERE id = ?", (score, score_id))
    else:
        execute_query("INSERT INTO scores (player_id, score) VALUES (?, ?)", (player_id, score))
        score_id = get_last_insert_rowid()

    execute_query("INSERT INTO save_games (wave) VALUES (?)", (vague,))
    save_id = get_last_insert_rowid()
    execute_query("INSERT INTO save_score (id_score, id_save) VALUES (?, ?)", (score_id, save_id))
    execute_query("INSERT INTO save_player (id_player, id_save) VALUES (?, ?)", (player_id, save_id))

    for character, character_id, equipment_ids in saved_team:
        execute_query("INSERT INTO save_characters (health) VALUES (?)", (character.get("health"),))
        saved_character_id = get_last_insert_rowid()
        execute_query("INSERT INTO save_to_character (id_save_character, id_character) VALUES (?, ?)",
                      (saved_character_id, character_id))
        execute_query("INSERT INTO save_characters_liaison (id_save, id_character_save) VALUES (?, ?)",
                      (save_id, saved_character_id))
        for item_id in equipment_ids:
            execute_query("INSERT INTO save_equipments (id_save, id_character, id_item) VALUES (?, ?, ?)",
                          (save_id, character_id, item_id))

    for monster, character_id in saved_ennemies:
        execute_query("INSERT INTO save_characters (health) VALUES (?)", (monster.get("health"),))
        saved_character_id = get_last_insert_rowid()
        execute_query("INSERT INTO save_to_character (id_save_character, id_character) VALUES (?, ?)",
                      (saved_character_id, character_id))
        execute_query("INSERT INTO save_characters_liaison (id_save, id_character_save) VALUES (?, ?)",
                      (save_id, saved_character_id))

    for item_id in inventory_ids:
        execute_query("INSERT INTO save_inventory (id_save, id_item) VALUES (?, ?)", (save_id, item_id))

@is_connected
def get_save(player_name:str):
    save_row = execute_query(
        "SELECT save_games.id, save_games.wave, players.player_name, COALESCE(scores.score, 0) AS score "
        "FROM save_games "
        "JOIN save_player ON save_player.id_save = save_games.id "
        "JOIN players ON players.id = save_player.id_player "
        "LEFT JOIN save_score ON save_score.id_save = save_games.id "
        "LEFT JOIN scores ON scores.id = save_score.id_score "
        "WHERE players.player_name = ? COLLATE NOCASE",
        (player_name,)
    )
    if not save_row:
        return None

    save_id, wave, saved_player_name, saved_score = save_row[0]["id"], save_row[0]["wave"], save_row[0]["player_name"], save_row[0]["score"]
    saved_characters = execute_query(
        "SELECT save_characters.id, save_characters.health, characters.id, characters.name, characters.is_ennemy "
        "FROM save_characters_liaison "
        "JOIN save_characters ON save_characters.id = save_characters_liaison.id_character_save "
        "JOIN save_to_character ON save_to_character.id_save_character = save_characters.id "
        "JOIN characters ON characters.id = save_to_character.id_character "
        "WHERE save_characters_liaison.id_save = ?",
        (save_id,)
    )

    team = []
    saved_ennemies = []
    for saved_character in saved_characters:
        character_id, name, health, is_ennemy = saved_character["id"], saved_character["name"], saved_character["health"], saved_character["is_ennemy"]
        if is_ennemy:
            saved_ennemies.append({"name": name, "health": health})
        else:
            equipment = execute_query(
                "SELECT items.name FROM save_equipments "
                "JOIN items ON items.id = save_equipments.id_item "
                "WHERE save_equipments.id_save = ? AND save_equipments.id_character = ?",
                (save_id, character_id)
            )

            team.append({
                "name": name,
                "health": health,
                "equipement": [item["name"] for item in equipment],
            })

    inventory_rows = execute_query(
        "SELECT items.name, items.power_bonus_attack AS power_attack, "
        "items.power_bonus_defense AS power_defense, items.add_health, "
        "items.name_rarity AS rarity, items.item_type "
        "FROM save_inventory "
        "JOIN items ON items.id = save_inventory.id_item "
        "WHERE save_inventory.id_save = ?",
        (save_id,)
    )

    return {
        "player_name": saved_player_name,
        "score": saved_score,
        "team": team,
        "ennemies": saved_ennemies,
        "items": inventory_rows,
        "vague": wave
    }

def is_save_exist(player_name:str):
    save_row = execute_query(
        "SELECT save_games.id "
        "FROM save_games "
        "JOIN save_player ON save_player.id_save = save_games.id "
        "JOIN players ON players.id = save_player.id_player "
        "WHERE players.player_name = ? COLLATE NOCASE",
        (player_name,)
    )
    return bool(save_row)

@is_connected
def delete_save(player_name:str):
    player_row = execute_query("SELECT id FROM players WHERE player_name = ? COLLATE NOCASE", (player_name,))
    if not player_row:
        return

    player_id = player_row[0]["id"]
    save_rows = execute_query("SELECT id_save FROM save_player WHERE id_player = ?", (player_id,))

    for row in save_rows:
        save_id = row["id_save"]

        execute_query("DELETE FROM save_inventory WHERE id_save = ?", (save_id,))
        execute_query("DELETE FROM save_equipments WHERE id_save = ?", (save_id,))

        execute_query(
            "DELETE FROM save_to_character WHERE id_save_character IN "
            "(SELECT id_character_save FROM save_characters_liaison WHERE id_save = ?)",
            (save_id,)
        )

        execute_query(
            "DELETE FROM save_characters WHERE id IN "
            "(SELECT id_character_save FROM save_characters_liaison WHERE id_save = ?)",
            (save_id,)
        )

        execute_query("DELETE FROM save_characters_liaison WHERE id_save = ?", (save_id,))

        execute_query("DELETE FROM save_score WHERE id_save = ?", (save_id,))
        execute_query("DELETE FROM save_player WHERE id_save = ?", (save_id,))
        execute_query("DELETE FROM save_games WHERE id = ?", (save_id,))

def is_validate_data_rarity(fc):
    def callback(*args, **kwars):
        if len(args) < 1 or not isinstance(args[0], dict):
            print("Merci de donner les données de la rareté !")
            return

        rarity = args[0]

        if (not rarity.get("name")
            or not rarity.get("drop_rate")):
            print("Les données de la rareté ne sont pas valides !")
            return

        return fc(*args, **kwars)
    return callback

@is_connected
@is_validate_data_rarity
def save_rarity(setup: dict, id_object: int = None):
    if id_object:
        execute_query("UPDATE rarity SET name = ?, drop_rate = ? WHERE id = ?",
                      (setup.get("name"), setup.get("drop_rate"), id_object))
        print("Vous avez mise à jour la rareté !")
        return

    execute_query("INSERT INTO rarity (name, drop_rate) VALUES (?, ?)",
                  (setup.get("name"), setup.get("drop_rate")))
    print(f"Vous avez crée la rareté : {setup.get("name")}")