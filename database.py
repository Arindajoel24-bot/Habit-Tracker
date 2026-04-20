import sqlite3

def init_db():
    conn = sqlite3.connect('habits.db')
    db = conn.cursor()
    db.execute('''CREATE TABLE IF NOT EXISTS habits (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL)''')
    conn.commit()
    conn.close()


init_db()