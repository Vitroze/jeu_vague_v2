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
    execute_query("UPDATE characters SET name = ?, health = ?, power_attack = ?, power_defense = ?, is_ennemy = ? WHERE _id = ?", 
                 (setup.get("name"), setup.get("health"), setup.get("power_attack"), setup.get("power_defense"), setup.get("is_ennemy"), id_object))
    print("Vous avez mise à jour le personnage !")

@is_connected
@is_validate_data_character
def save_character(setup: dict, id_object: int = None):
    if id_object:
        update_character(setup, id_object)
        return

    if is_exist_character(setup.get("name"), setup.get("is_ennemy")):
        print("Votre personnage existe déjà !")
        return

    execute_query("INSERT INTO characters (name, health, power_attack, power_defense, is_ennemy) VALUES (?, ?, ?, ?, ?)",
                 (setup.get("name"), setup.get("health"), setup.get("power_attack"), setup.get("power_defense"), setup.get("is_ennemy")))

@is_connected
def delete_character(id_object: int = None):
    if not id_object:
        print("Vous devez spécifié un id pour supprimer le personnage !")
        return

    execute_query("DELETE FROM characters WHERE _id = ?", (id_object,))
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
    all_scores = execute_query("SELECT players.player_name, scores.score FROM scores JOIN players ON players.id = scores.player_id ORDER BY scores.score DESC")
    all_scores = [{"player_name": player_name, "score": score} for player_name, score in all_scores]
    return all_scores

@is_connected
def get_playerdata_username(username: str):
    return execute_query("SELECT * FROM players WHERE player_name = ? COLLATE NOCASE", (username,))

@is_connected
def is_exist_username(username: str):
    return get_playerdata_username(username) != None

def is_best_score(scores: int, best_score: int):
    return scores > best_score

@is_connected
def get_score_by_playername(username: str):
    score_row = execute_query("SELECT scores.score FROM scores JOIN players ON players.id = scores.player_id WHERE players.player_name = ? COLLATE NOCASE", (username,))
    if not score_row:
        return None

    return score_row[0]["id"]

@is_connected
def update_score(username:str, scores:int):
    is_score = get_score_by_playername(username)
    if is_score is None:
        print(f"Le joueur {username} n'a pas de score enregistré.")
        return

    execute_query("UPDATE scores SET score = ? WHERE player_id = (SELECT id FROM players WHERE player_name = ? COLLATE NOCASE)", (scores, username))

@is_connected
def add_score(username: str, score: int):
    if is_exist_username(username):
        update_score(username, score)
        return

    execute_query("INSERT INTO scores (player_name, scores) VALUES (?, ?)", (username, score))

@is_connected
def delete_score(id_object: int):
    if not id_object:
        return

    execute_query("DELETE FROM scores WHERE _id = ?", (id_object,))

@is_connected
def get_items():
    return execute_query("SELECT * FROM items")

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
def save_item(setup: dict):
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

    execute_query("DELETE FROM items WHERE _id = ?", (id_object,))

    print("Votre item a été supprimer !")

@is_connected
def get_rarities():
    rarities = execute_query("SELECT name, drop_rate FROM rarity")
    return {name: drop_rate for name, drop_rate in rarities}

@is_connected
def get_waves():
    #return list(execute_query("SELECT * FROM vague"))
    all_waves = execute_query("SELECT vague.id, vague.start, vague.end, characters.name FROM vague LEFT JOIN vague_monsters ON vague_monsters.id_vague = vague.id LEFT JOIN characters ON characters.id = vague_monsters.id_character")
    all_waves_dict = {}
    for wave_id, start, end, monster_name in all_waves:
        if wave_id not in all_waves_dict:
            all_waves_dict[wave_id] = {"start_number": start, "end_number": end, "monsters": []}
        if monster_name:
            all_waves_dict[wave_id]["monsters"].append({"name": monster_name})

    return list(all_waves_dict.values())

@is_connected
def is_exist_wave(start_number, end_number):
    return execute_query("SELECT * FROM vague WHERE start = ? AND end = ?", (start_number, end_number)) != []

@is_connected
def save_wave(setup: dict):
    if not setup.get("start_number") or not setup.get("end_number") or not setup.get("monsters"):
        print("Les données de la vague ne sont pas valides !")
        return

    # vague : start ; end
    # vague_monsters : id_character ; id_vague
    # Faire une liaison entre la table vague et monsters. Dans la table vague on sauvegarde uniquement start et end. Dans la table vague_monsters on sauvegarde les monstres par rapport a la vague
    if is_exist_wave(setup.get("start_number"), setup.get("end_number")):
        return

    execute_query("INSERT INTO vague (start, end) VALUES (?, ?)", (setup.get("start_number"), setup.get("end_number")))
    wave_id = execute_query("SELECT last_insert_rowid()")[0]["id"]
    print(wave_id)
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
    # id, lap, health_multiplier power_attack_multiplier, power_defense_multiplier, drop_rate_multiplier
    if is_exist_difficulty(setup.get("lap")):
        execute_query("UPDATE difficulty SET health_multiplier = ?, power_attack_multiplier = ?, power_defense_multiplier = ?, drop_rate_multiplier = ? WHERE lap = ?",
                      (setup.get("health_multiplier"), setup.get("attack_multiplier"), setup.get("defense_multiplier"), setup.get("item_multiplier"), setup.get("lap")))
        print("Vous avez mise à jour la difficulté !")
        return

    print(setup)
    execute_query("INSERT INTO difficulty (lap, health_multiplier, power_attack_multiplier, power_defense_multiplier, drop_rate_multiplier) VALUES (?, ?, ?, ?, ?)",
                  (setup.get("lap"), setup.get("health_multiplier"), setup.get("attack_multiplier"), setup.get("defense_multiplier"), setup.get("item_multiplier")))
    print(f"Vous avez crée la difficulté : {setup.get("lap")}")

@is_connected
def save_game(player_name:str, scores:int, team:List[CharacterSaveDB], ennemies:List[MonsterSaveDB], items:List, vague:int):
    saved_team = []
    for character in team:
        character_row = execute_query("SELECT id FROM characters WHERE name = ? COLLATE NOCASE", (character.get("name"),))
        if not character_row:
            raise ValueError(f"Personnage introuvable : {character.get("name")}")

        equipment_ids = []
        for item in character.get("equipement", []):
            item_row = execute_query("SELECT id FROM items WHERE name = ? COLLATE NOCASE", (item,))
            if not item_row:
                raise ValueError(f"Objet introuvable : {item}")

            print(item_row)
            equipment_ids.append(item_row[0]["id"])

        saved_team.append((character, character_row[0]["id"], equipment_ids))

    saved_ennemies = []
    for monster in ennemies:
        character_row = execute_query("SELECT id FROM characters WHERE name = ? COLLATE NOCASE", (monster.get("name"),))
        if not character_row:
            raise ValueError(f"Ennemi introuvable : {monster.get("name")}")
        saved_ennemies.append((monster, character_row[0]["id"]))

    inventory_ids = []
    for item in items:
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
        player_id = execute_query("SELECT last_insert_rowid()")[0]["id"]

    score_row = execute_query("SELECT id FROM scores WHERE player_id = ?", (player_id,))
    if score_row:
        score_id = score_row[0]["id"]
        execute_query("UPDATE scores SET score = ? WHERE id = ?", (scores, score_id))
    else:
        execute_query("INSERT INTO scores (player_id, score) VALUES (?, ?)", (player_id, scores))
        score_id = execute_query("SELECT last_insert_rowid()")[0]["id"]

    execute_query("INSERT INTO save_games (wave) VALUES (?)", (vague,))
    save_id = get_last_insert_rowid()
    execute_query("INSERT INTO save_score (id_score, id_save) VALUES (?, ?)", (score_id, save_id))
    execute_query("INSERT INTO save_player (id_player, id_save) VALUES (?, ?)", (player_id, save_id))

    for character, character_id, equipment_ids in saved_team:
        execute_query("INSERT INTO save_characters (health) VALUES (?)", (character.get("health"),))
        saved_character_id = execute_query("SELECT last_insert_rowid()")[0]["id"]
        execute_query("INSERT INTO save_to_character (id_save_character, id_character) VALUES (?, ?)",
                      (saved_character_id, character_id))
        execute_query("INSERT INTO save_characters_liaison (id_save, id_character_save) VALUES (?, ?)",
                      (save_id, saved_character_id))
        for item_id in equipment_ids:
            execute_query("INSERT INTO save_equipments (id_save, id_character, id_item) VALUES (?, ?, ?)",
                          (save_id, character_id, item_id))

    for monster, character_id in saved_ennemies:
        execute_query("INSERT INTO save_characters (health) VALUES (?)", (monster.get("health"),))
        saved_character_id = execute_query("SELECT last_insert_rowid()")[0]["id"]
        execute_query("INSERT INTO save_to_character (id_save_character, id_character) VALUES (?, ?)",
                      (saved_character_id, character_id))
        execute_query("INSERT INTO save_characters_liaison (id_save, id_character_save) VALUES (?, ?)",
                      (save_id, saved_character_id))

    for item_id in inventory_ids:
        execute_query("INSERT INTO save_inventory (id_save, id_item) VALUES (?, ?)", (save_id, item_id))

@is_connected
def get_save(player_name:str):
    save_row = execute_query(
        "SELECT save_games.id, save_games.wave, players.player_name, scores.score "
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

    save_id, wave, saved_player_name, saved_score = save_row[0]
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
    for saved_character_id, health, character_id, name, is_ennemy in saved_characters:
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
                "equipement": [item_row[0] for item_row in equipment]
            })

    inventory = execute_query(
        "SELECT items.name FROM save_inventory "
        "JOIN items ON items.id = save_inventory.id_item "
        "WHERE save_inventory.id_save = ?",
        (save_id,)
    )
    return {
        "player_name": saved_player_name,
        "score": saved_score,
        "team": team,
        "ennemies": saved_ennemies,
        "items": [{"name": item_row[0]} for item_row in inventory],
        "vague": wave
    }

@is_connected
def delete_save(player_name:str):
    save_rows = execute_query(
        "SELECT save_games.id FROM save_games "
        "JOIN save_player ON save_player.id_save = save_games.id "
        "JOIN players ON players.id = save_player.id_player "
        "WHERE players.player_name = ? COLLATE NOCASE",
        (player_name,)
    )
    for save_row in save_rows:
        save_id = save_row["id"]
        saved_character_rows = execute_query(
            "SELECT id_character_save FROM save_characters_liaison WHERE id_save = ?",
            (save_id,)
        )
        for saved_character_row in saved_character_rows:
            execute_query("DELETE FROM save_to_character WHERE id_save_character = ?", (saved_character_row["id_character_save"],))

        execute_query("DELETE FROM save_equipments WHERE id_save = ?", (save_id,))
        execute_query("DELETE FROM save_inventory WHERE id_save = ?", (save_id,))
        execute_query("DELETE FROM save_characters_liaison WHERE id_save = ?", (save_id,))
        for saved_character_row in saved_character_rows:
            execute_query("DELETE FROM save_characters WHERE id = ?", (saved_character_row["id"],))
        execute_query("DELETE FROM save_player WHERE id_save = ?", (save_id,))
        execute_query("DELETE FROM save_score WHERE id_save = ?", (save_id,))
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