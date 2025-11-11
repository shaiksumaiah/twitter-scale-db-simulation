from app.db.shard_manager import get_connection, DB_FOLDER, SHARD_COUNT
import sqlite3

def create_tweet(user_id: int, content: str):
    conn = get_connection(user_id)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO tweets (user_id, content) VALUES (?, ?)", (user_id, content))
    conn.commit()
    conn.close()
    return {"status": "Tweet added successfully", "user_id": user_id}

def get_tweets_by_user(user_id: int):
    conn = get_connection(user_id)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM tweets WHERE user_id = ?", (user_id,))
    tweets = cursor.fetchall()
    conn.close()
    return [{"id": t[0], "user_id": t[1], "content": t[2]} for t in tweets]

def get_all_tweets():
    all_tweets = []
    for i in range(1, SHARD_COUNT + 1):
        db_path = DB_FOLDER / f"shard_{i}.db"
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM tweets")
        tweets = cursor.fetchall()
        all_tweets.extend([{"id": t[0], "user_id": t[1], "content": t[2]} for t in tweets])
        conn.close()
    return all_tweets
