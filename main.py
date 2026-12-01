# Afficher le menu
# Lister les différents options :
#   1. Configurer : Function
#   2. Joueur : Function (Uniquement celui-ci fonctionnera pour l'instant)
#   3. Score : Function
#   4. Quitter (Option mise par défaut)

# Boucle (Tant que l'option n'est pas valide):
#   Demander à l'utilisateur l'option qu'il souhaite choisir via son numéro d'identifiant
#   Vérifier si l'option du joueur est valide
#       - Vérifier que c'est un nombre
#       - Vérifier que ce nombre rentre dans les options
#   Si la valeur est vrai alors on casse la boucle et on exécute la fonction
#   Sinon on redemande

from function.main_menu import show_menu
from function.utils import clear
from database.connect import connect as connect_db, disconnect as disconnect_db
from database.init import initialize_database
from models.exceptions import UserQuit, ErrorDataBase
from models.game import Game

def main():
    clear()
    connect_db()
    initialize_database()

    # A temporary code that, in the event of a database reset, restores the default data for testing purposes.

    # for character in CharacterList:
    #     character["is_ennemy"] = False
    #     save_character(character)

    # for character in EnemyList:
    #     character["is_ennemy"] = True
    #     save_character(character)

    show_menu()

def finally_programm():
    game = Game.get_current_game()
    if game and game.save_game():
        print("La partie est bien sauvegardé")

    #disconnect_db()

if __name__ == "__main__":
    try:
        main()
    except (ErrorDataBase, Exception) as e:
        print(f"Une erreur est survenue : {e}")
        import traceback
        traceback.print_exc()
    except (KeyboardInterrupt, UserQuit):
        pass
    finally:
        finally_programm()