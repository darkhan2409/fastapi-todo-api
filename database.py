import sqlite3

DATABASE_ULR = 'todos.db'


def get_db_connection():
    connect = sqlite3.connect(DATABASE_ULR)
    connect.row_factory = sqlite3.Row
    return connect


def init_database():
    connect = get_db_connection()
    cursor = connect.cursor()

    query = '''CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT,
    status TEXT DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)
    '''

    cursor.execute(query)
    connect.commit()
    connect.close()


init_database()