# MCD (Modèle Conceptuel de Données)
```mermaid
erDiagram
	save_equipments }o--|| items : references
	save_inventory }o--|| save_games : references
	save_inventory }o--|| items : references
	player_score ||--|| players : references
	player_score ||--o{ scores : references
	save_player ||--|| players : references
	save_characters_liaison }o--|| save_games : references
	save_characters_liaison ||--|| save_characters : references
	save_to_character }o--|| save_characters : references
	save_to_character }o--|| characters : references
	save_equipments }o--|| save_games : references
	vague ||--|| vague_monsters : references
	save_games ||--|| save_score : references
	scores ||--|| save_score : references
	save_games ||--|| save_player : references
	save_equipments }o--|| characters : references
	vague_monsters ||--o{ characters : references
	character_drops ||--|| characters : references
	character_drops ||--|| items : references

	difficulty {
		INTEGER id
		INTEGER lap
		REAL health_multiplier
		REAL attack_multiplier
		REAL defense_multiplier
		REAL item_multiplier
	}

	players {
		INTEGER id
		VARCHAR(255) player_name
	}

	scores {
		INTEGER id
		INTEGER player_id
		INTEGER score
	}

	characters {
		INTEGER id
		VARCHAR(255) name
		INTEGER health
		INTEGER power_attack
		INTEGER power_defense
		INTEGER is_ennemy
	}

	rarity {
		INTEGER id
		VARCHAR(255) name
		NUMERIC drop_rate
	}

	items {
		INTEGER id
		VARCHAR(255) name
		VARCHAR(20) item_type
		INTEGER power_bonus_attack
		INTEGER power_bonus_defense
		INTEGER add_health
		VARCHAR(255) name_rarity
	}

	character_drops {
		INTEGER id
		INTEGER id_character
		INTEGER id_item
	}

	vague {
		INTEGER id
		INTEGER start_number
		INTEGER end_number
	}

	vague_monsters {
		INTEGER id
		INTEGER id_character
		INTEGER id_vague
	}

	save_games {
		INTEGER id
		INTEGER wave
	}

	save_characters {
		INTEGER id
		INTEGER health
	}

	save_equipments {
		INTEGER id
		INTEGER id_save
		INTEGER id_character
		INTEGER id_item
	}

	save_inventory {
		INTEGER id
		INTEGER id_save
		INTEGER id_item
	}

	save_to_character {
		INTEGER id
		INTEGER id_save_character
		INTEGER id_character
	}

	save_characters_liaison {
		INTEGER id
		INTEGER id_save
		INTEGER id_character_save
	}

	save_player {
		INTEGER id
		INTEGER id_player
		INTEGER id_save
	}

	save_score {
		INTEGER id
		INTEGER id_score
		INTEGER id_save
	}

	player_score {
		INTEGER id
		INTEGER id_player
		INTEGER id_score
	}
```

*Symbole & Notation généré par google ai*
# Symbole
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