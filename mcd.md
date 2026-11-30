# MCD (Modèle Conceptuel de Données)
```mermaid
erDiagram
    PLAYERS {
        int id_player PK
        string player_name UK
    }

    SCORE {
        int id_score PK
        int player_id FK, UK
        int score_value
    }

    CHARACTERS {
        int id_character PK
        string name UK
        int health
        int power_attack
        int power_defense
        bool is_ennemy
    }

    RARITY {
        int id_rarity PK
        string rarity_name UK
        float drop_rate
    }

    ITEMS {
        int id_item PK
        string name UK
        int rarity_id FK
        enum item_type "arme, armure, consommable"
        int power_bonus_attack
        int power_bonus_defense
    }

    DIFFICULTY {
        int id_difficulty PK
        float health_multiplier
        float power_attack_multiplier
        float power_defense_multiplier
        float drop_rate_multiplier
    }

    VAGUES {
        int id_vague PK
        int start_wave
        int end_wave
    }

    VAGUE_MONSTERS {
        int id_vague_monster PK
        int vague_id FK
        int character_id FK
    }

    SAVE_GAMES {
        int id_save_game PK
        int score_id FK
        int wave
        int id_player FK, UK
    }

    SAVE_GAMES_CHARACTERS {
        int id_save_game_character PK
        int health
        int save_game_id FK
        int character_id FK
    }

    SAVE_GAMES_EQUIPMENTS {
        int save_game_character_id PK, FK
        int id_item PK, FK
    }

    SAVE_GAMES_MONSTERS {
        int id_save_game_monster PK
        int health
        int save_game_id FK
        int character_id FK
    }

    SAVE_GAMES_INVENTORY {
        int id_save_game_inventory PK
        int save_game_id FK
        int id_item FK
        int quantity
    }

    PLAYERS ||--o| SCORE : detient_un_score
    PLAYERS ||--o| SAVE_GAMES : possede_une_sauvegarde

    RARITY ||--o{ ITEMS : classe_rarete
    VAGUES ||--|{ VAGUE_MONSTERS : contient_des_monstres
    CHARACTERS ||--o{ VAGUE_MONSTERS : apparait_dans_vague

    SAVE_GAMES ||--|{ SAVE_GAMES_CHARACTERS : conserve_les_alliees
    CHARACTERS ||--o{ SAVE_GAMES_CHARACTERS : contient_un_personnage
    SAVE_GAMES_CHARACTERS ||--o{ SAVE_GAMES_EQUIPMENTS : possede_des_equipements
    ITEMS ||--o{ SAVE_GAMES_EQUIPMENTS : contient_des_equipements

    SAVE_GAMES ||--o{ SAVE_GAMES_MONSTERS : contient_des_monstres
    CHARACTERS ||--o{ SAVE_GAMES_MONSTERS : contient_un_monstre
    SAVE_GAMES ||--o{ SAVE_GAMES_INVENTORY : possede_un_inventaire
    ITEMS ||--o{ SAVE_GAMES_INVENTORY : contient_des_items

```

# Symbole
*Markdown généré par google ai*
| Syntaxe Mermaid | Côté CLIENT | Côté COMMANDE | Signification métier concrète |
| :--- | :---: | :---: | :--- |
| `CLIENT \|\|--\|\| COMMANDE` | 1 et 1 seul | 1 et 1 seul | Un client a **1 seule** commande. Une commande appartient à **1 seul** client. |
| `CLIENT \|\|--o\| COMMANDE` | 1 et 1 seul | 0 ou 1 | Un client a **0 ou 1** commande. Une commande appartient à **1 seul** client. |
| `CLIENT \|o--\|\| COMMANDE` | 0 ou 1 | 1 et 1 seul | Un client a **1 seule** commande. Une commande a **0 ou 1** client (achat invité possible). |
| `CLIENT \|o--o\| COMMANDE` | 0 ou 1 | 0 ou 1 | Un client a **0 ou 1** commande. Une commande a **0 ou 1** client. |
| `CLIENT \|\|--\|{ COMMANDE` | 1 et 1 seul | 1 ou plusieurs | Un client a **au moins 1** commande. Une commande appartient à **1 seul** client. |
| `CLIENT \|\|--o{ COMMANDE` | 1 et 1 seul | 0 ou plusieurs | Un client a **0 ou plusieurs** commandes. Une commande appartient à **1 seul** client. *(Cas classique)* |
| `CLIENT \|o--\|{ COMMANDE` | 0 ou 1 | 1 ou plusieurs | Un client a **au moins 1** commande. Une commande a **0 ou 1** client. |
| `CLIENT \|o--o{ COMMANDE` | 0 ou 1 | 0 ou plusieurs | Un client a **0 ou plusieurs** commandes. Une commande a **0 ou 1** client. |
| `CLIENT }\|--\|{ COMMANDE` | 1 ou plusieurs | 1 ou plusieurs | Un client a **1 ou plusieurs** commandes. Une commande est partagée par **1 ou plusieurs** clients. |
| `CLIENT }o--o{ COMMANDE` | 0 ou plusieurs | 0 ou plusieurs | Un client a **0 ou plusieurs** commandes. Une commande est partagée par **0 ou plusieurs** clients. |
| `CLIENT }\|--o{ COMMANDE` | 1 ou plusieurs | 0 ou plusieurs | Un client a **0 ou plusieurs** commandes. Une commande est partagée par **1 ou plusieurs** clients. |

# Notation
| Notation | Signification |
| :--- | :--- |
PK | Primary Key (Clé primaire)
FK | Foreign Key (Clé étrangère)
UK | Unique Key (Clé unique)