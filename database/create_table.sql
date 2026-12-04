CREATE TABLE IF NOT EXISTS "difficulty" (
	"id" INTEGER NOT NULL,
	"lap" INTEGER,
	"health_multiplier" REAL NOT NULL,
	"attack_multiplier" REAL NOT NULL,
	"defense_multiplier" REAL NOT NULL,
	"item_multiplier" REAL NOT NULL,
	PRIMARY KEY("id")
);

CREATE TABLE IF NOT EXISTS "players" (
	"id" INTEGER NOT NULL,
	"player_name" VARCHAR NOT NULL,
	PRIMARY KEY("id")
);

CREATE TABLE IF NOT EXISTS "scores" (
	"id" INTEGER NOT NULL,
	"player_id" INTEGER NOT NULL UNIQUE,
	"score" INTEGER NOT NULL,
	PRIMARY KEY("id"),
	FOREIGN KEY ("id") REFERENCES "save_score"("id_score")
	ON UPDATE NO ACTION ON DELETE NO ACTION
);

CREATE TABLE IF NOT EXISTS "characters" (
	"id" INTEGER NOT NULL,
	"name" VARCHAR NOT NULL UNIQUE,
	"health" INTEGER NOT NULL,
	"power_attack" INTEGER NOT NULL,
	"power_defense" INTEGER NOT NULL,
	"is_ennemy" INTEGER NOT NULL,
	PRIMARY KEY("id")
);

CREATE TABLE IF NOT EXISTS "rarity" (
	"id" INTEGER NOT NULL,
	"name" VARCHAR NOT NULL,
	"drop_rate" NUMERIC NOT NULL,
	PRIMARY KEY("id")
);

CREATE TABLE IF NOT EXISTS "items" (
	"id" INTEGER NOT NULL,
	"name" VARCHAR NOT NULL UNIQUE,
	"item_type" VARCHAR NOT NULL CHECK(item_type IN ('arme', 'armure', 'accessoire', 'consommable')),
	"power_bonus_attack" INTEGER,
	"power_bonus_defense" INTEGER,
	"add_health" INTEGER,
	"name_rarity" VARCHAR NOT NULL,
	PRIMARY KEY("id")
);

CREATE TABLE IF NOT EXISTS "character_drops" (
	"id" INTEGER NOT NULL,
	"id_character" INTEGER NOT NULL,
	"id_item" INTEGER NOT NULL,
	PRIMARY KEY("id"),
	FOREIGN KEY ("id_character") REFERENCES "characters"("id")
	ON UPDATE NO ACTION ON DELETE NO ACTION,
	FOREIGN KEY ("id_item") REFERENCES "items"("id")
	ON UPDATE NO ACTION ON DELETE NO ACTION
);

CREATE TABLE IF NOT EXISTS "vague" (
	"id" INTEGER NOT NULL,
	"start_number" INTEGER NOT NULL,
	"end_number" INTEGER NOT NULL,
	PRIMARY KEY("id"),
	FOREIGN KEY ("id") REFERENCES "vague_monsters"("id_vague")
	ON UPDATE NO ACTION ON DELETE NO ACTION
);

CREATE TABLE IF NOT EXISTS "vague_monsters" (
	"id" INTEGER NOT NULL,
	"id_character" INTEGER NOT NULL,
	"id_vague" INTEGER NOT NULL,
	PRIMARY KEY("id"),
	FOREIGN KEY ("id_character") REFERENCES "characters"("id")
	ON UPDATE NO ACTION ON DELETE NO ACTION
);

CREATE TABLE IF NOT EXISTS "save_games" (
	"id" INTEGER NOT NULL,
	"wave" INTEGER,
	PRIMARY KEY("id"),
	FOREIGN KEY ("id") REFERENCES "save_score"("id_save")
	ON UPDATE NO ACTION ON DELETE NO ACTION,
	FOREIGN KEY ("id") REFERENCES "save_player"("id_save")
	ON UPDATE NO ACTION ON DELETE NO ACTION
);

CREATE TABLE IF NOT EXISTS "save_characters" (
	"id" INTEGER NOT NULL,
	"health" INTEGER NOT NULL,
	PRIMARY KEY("id")
);

CREATE TABLE IF NOT EXISTS "save_equipments" (
	"id" INTEGER NOT NULL,
	"id_save" INTEGER NOT NULL,
	"id_character" INTEGER,
	"id_item" INTEGER NOT NULL,
	PRIMARY KEY("id"),
	FOREIGN KEY ("id_item") REFERENCES "items"("id")
	ON UPDATE NO ACTION ON DELETE NO ACTION,
	FOREIGN KEY ("id_save") REFERENCES "save_games"("id")
	ON UPDATE NO ACTION ON DELETE NO ACTION,
	FOREIGN KEY ("id_character") REFERENCES "characters"("id")
	ON UPDATE NO ACTION ON DELETE NO ACTION
);

CREATE TABLE IF NOT EXISTS "save_inventory" (
	"id" INTEGER NOT NULL,
	"id_save" INTEGER,
	"id_item" INTEGER,
	PRIMARY KEY("id"),
	FOREIGN KEY ("id_save") REFERENCES "save_games"("id")
	ON UPDATE NO ACTION ON DELETE NO ACTION,
	FOREIGN KEY ("id_item") REFERENCES "items"("id")
	ON UPDATE NO ACTION ON DELETE NO ACTION
);

CREATE TABLE IF NOT EXISTS "save_to_character" (
	"id" INTEGER NOT NULL,
	"id_save_character" INTEGER NOT NULL,
	"id_character" INTEGER NOT NULL,
	PRIMARY KEY("id"),
	FOREIGN KEY ("id_save_character") REFERENCES "save_characters"("id")
	ON UPDATE NO ACTION ON DELETE NO ACTION,
	FOREIGN KEY ("id_character") REFERENCES "characters"("id")
	ON UPDATE NO ACTION ON DELETE NO ACTION
);

CREATE TABLE IF NOT EXISTS "save_characters_liaison" (
	"id" INTEGER NOT NULL,
	"id_save" INTEGER,
	"id_character_save" INTEGER,
	PRIMARY KEY("id"),
	FOREIGN KEY ("id_save") REFERENCES "save_games"("id")
	ON UPDATE NO ACTION ON DELETE NO ACTION,
	FOREIGN KEY ("id_character_save") REFERENCES "save_characters"("id")
	ON UPDATE NO ACTION ON DELETE NO ACTION
);

CREATE TABLE IF NOT EXISTS "save_player" (
	"id" INTEGER NOT NULL,
	"id_player" INTEGER,
	"id_save" INTEGER,
	PRIMARY KEY("id"),
	FOREIGN KEY ("id_player") REFERENCES "players"("id")
	ON UPDATE NO ACTION ON DELETE NO ACTION
);

CREATE TABLE IF NOT EXISTS "save_score" (
	"id" INTEGER NOT NULL,
	"id_score" INTEGER NOT NULL,
	"id_save" INTEGER NOT NULL,
	PRIMARY KEY("id")
);

CREATE TABLE IF NOT EXISTS "player_score" (
	"id" INTEGER NOT NULL,
	"id_player" INTEGER NOT NULL,
	"id_score" INTEGER NOT NULL,
	PRIMARY KEY("id"),
	FOREIGN KEY ("id_player") REFERENCES "players"("id")
	ON UPDATE NO ACTION ON DELETE NO ACTION,
	FOREIGN KEY ("id_score") REFERENCES "scores"("id")
	ON UPDATE NO ACTION ON DELETE NO ACTION
);
