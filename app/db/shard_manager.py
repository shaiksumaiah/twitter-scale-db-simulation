import sqlite3
from pathlib import Path

SHARD_COUNT = 3
DB_FOLDER = Path(__file__).resolve().parent

def init_shards():
    for i in range(1, SHARD_COUNT + 1):
        db_path = DB_FOLDER / f"shard_{i}.db"
        conn = sqlite3.connect(db_path)
        conn.execute('''
            CREATE TABLE IF NOT EXISTS tweets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                content TEXT
            )
        ''')
        conn.commit()
        conn.close()

def get_shard_for_user(user_id: int):
    shard_index = (user_id % SHARD_COUNT) + 1
    return DB_FOLDER / f"shard_{shard_index}.db"

def get_connection(user_id: int):
    db_path = get_shard_for_user(user_id)
    return sqlite3.connect(db_path)

# Initialize shards
init_shards()
