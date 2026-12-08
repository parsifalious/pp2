import psycopg2
from config import DB_CONFIG
from pathlib import Path

def query(sql,params=(),fetch=False):
    conn=psycopg2.connect(**DB_CONFIG)
    try:
        with conn:
            with conn.cursor() as cur:
                cur.execute(sql,params)
                if fetch:
                    return cur.fetchall()
    finally:
        conn.close()

def init_db():
    query(Path(__file__).with_name('schema.sql').read_text())

def save_result(username,score,level):
    query('''WITH player AS (INSERT INTO players(username) VALUES (%s)
    ON CONFLICT(username) DO UPDATE SET username=EXCLUDED.username RETURNING id)
    INSERT INTO game_sessions(player_id,score,level_reached) SELECT id,%s,%s FROM player''',(username,score,level))

def personal_best(username):
    return query('SELECT COALESCE(MAX(score),0) FROM game_sessions JOIN players ON players.id=player_id WHERE username=%s',(username,),True)[0][0]

def leaderboard():
    return query('SELECT username,score,level_reached,played_at FROM game_sessions JOIN players ON players.id=player_id ORDER BY score DESC,played_at ASC LIMIT 10',fetch=True)
