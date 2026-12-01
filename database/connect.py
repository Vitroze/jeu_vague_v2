from dotenv import load_dotenv
from function.logger import print_success, print_debug, print_error
from models.exceptions import ErrorDataBase
from time import sleep
import sqlite3
import os

load_dotenv()

SQLITE_PATH = os.getenv("SQLITE_PATH", "database.db")
__DB = None
__CURSOR = None
IS_CONNECT = False
PRINT_TITLE = "Base de donnée"

def show_no_connection():
    print_error(PRINT_TITLE, "La base de donnée n'est pas connecté")

def show_already_connection():
    print_success(PRINT_TITLE, "La base de donnée est déjà connecté")

def is_connected(fc):
    def callback(*args, **kwars):
        if not IS_CONNECT:
            show_no_connection()
            return
        return fc(*args, **kwars)
    return callback

def is_not_connected(fc):
    def callback(*args, **kwars):
        if IS_CONNECT:
            show_already_connection()
            return
        return fc(*args, **kwars)
    return callback

def check_config():
    if not SQLITE_PATH or len(SQLITE_PATH) < 3:
        print_error(PRINT_TITLE, "Renseignez le chemin du fichier de la base de donnée")
        return False
    return True

def dict_factory(cursor, row):
    fields = [column[0] for column in cursor.description]
    return {key: value for key, value in zip(fields, row)}

@is_not_connected
def connect():
    global __DB, __CURSOR

    if not check_config():
        raise ErrorDataBase("La configuration de la base de donnée est invalide")

    print_debug(PRINT_TITLE, "Tentative de connexion a la base de donnée SQLite.")

    try:
        __DB = sqlite3.connect(SQLITE_PATH)
        __DB.row_factory = dict_factory
        __CURSOR = __DB.cursor()
    except Exception:
        print_error(PRINT_TITLE, "Impossible de communiquer avec la base de donnée [TIMED-OUT]")
        raise ErrorDataBase("Impossible de communiquer avec la base de donnée")

    connect_success()

    try:
        create_tables()
    except Exception:
        print_error(PRINT_TITLE, "Impossible de crée ou de récupérer les tables")
        raise ErrorDataBase("Impossible de crée ou de récupérer les tables")

    print_success(PRINT_TITLE, "Création/Récupération des tables avec succès.")
    sleep(1)

def disconnect():
    global __DB, __CURSOR, IS_CONNECT
    if __DB:
        __DB.close()
        __DB = None
        __CURSOR = None
        IS_CONNECT = False
        print_success(PRINT_TITLE, "La base de donnée c'est bien déconnecté")
    else:
        print_error(PRINT_TITLE, "Impossible de déconnecter la base de donnée")

def connect_success():
    global IS_CONNECT
    print_success(PRINT_TITLE, "Connexion réussit !")
    IS_CONNECT = True
    print_debug(PRINT_TITLE, "Initialisation des tables...")

@is_connected
def execute_query(query: str, params: tuple = ()):
    try:
        __CURSOR.execute(query, params)
        __DB.commit()
        return __CURSOR.fetchall()
    except Exception as e:
        print_error(PRINT_TITLE, f"Erreur lors de l'exécution de la requête : {e}")
        real_query = getattr(__CURSOR, "statement", f"{query} | Params: {params}")
        raise ErrorDataBase(f"Erreur lors de l'exécution de la requête : {e} ; Query : {real_query}")

@is_connected
def execute_many(query: str, params_list: list):
    try:
        __CURSOR.executemany(query, params_list)
        __DB.commit()
    except Exception as e:
        print_error(PRINT_TITLE, f"Erreur lors de l'exécution de la requête : {e}")
        raise ErrorDataBase(f"Erreur lors de l'exécution de la requête : {e}")

@is_connected
def execute_script(script: str):
    try:
        __CURSOR.executescript(script)
        __DB.commit()
    except Exception as e:
        print_error(PRINT_TITLE, f"Erreur lors de l'exécution du script : {e}")
        raise ErrorDataBase(f"Erreur lors de l'exécution du script : {e}")

@is_connected
def create_table(name):
    execute_query(f"""
        CREATE TABLE IF NOT EXISTS {name} (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            data TEXT
        )
    """)

@is_connected
def create_tables():
    with open("database/create_table.sql", "r", encoding="utf-8") as f:
        sql_script = f.read()
    execute_script(sql_script)

@is_connected
def get_last_insert_rowid():
    return __CURSOR.lastrowid

@is_connected
def get_database():
    return __DB

@is_connected
def get_cursor():
    return __CURSOR