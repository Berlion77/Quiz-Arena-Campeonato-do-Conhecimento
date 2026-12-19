-- Esquema proposto; a equipa fecha o formato ate 19 Dez.
CREATE TABLE IF NOT EXISTS knowledge_areas (
    id   INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS questions (
    id         INTEGER PRIMARY KEY,
    area_id    INTEGER NOT NULL REFERENCES knowledge_areas(id),
    text       TEXT NOT NULL,
    answer     TEXT NOT NULL,
    difficulty INTEGER NOT NULL CHECK (difficulty BETWEEN 1 AND 3)
);

CREATE TABLE IF NOT EXISTS players (
    id   INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS matches (
    id           INTEGER PRIMARY KEY,
    player_id    INTEGER NOT NULL REFERENCES players(id),
    player_level TEXT,
    played_at    TEXT DEFAULT CURRENT_TIMESTAMP
);

-- Uma linha por resposta; participant = "player" ou o nome do adversario
CREATE TABLE IF NOT EXISTS answers (
    id          INTEGER PRIMARY KEY,
    match_id    INTEGER NOT NULL REFERENCES matches(id),
    participant TEXT NOT NULL,
    question_id INTEGER NOT NULL REFERENCES questions(id),
    correct     INTEGER NOT NULL CHECK (correct IN (0, 1)),
    time        REAL,
    points      INTEGER DEFAULT 0
);

CREATE TABLE IF NOT EXISTS results (
    match_id     INTEGER PRIMARY KEY REFERENCES matches(id),
    player_score INTEGER NOT NULL,
    winner       TEXT
);
