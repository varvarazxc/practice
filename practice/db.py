import sqlite3

def init_db():
    conn = sqlite3.connect('inspections.db')
    cur = conn.cursor()
    cur.execute('''
        CREATE TABLE IF NOT EXISTS inspections (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            object_name TEXT NOT NULL,
            inn TEXT NOT NULL,
            check_date TEXT NOT NULL,
            check_type TEXT NOT NULL,
            violation TEXT,
            status TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

if __name__ == '__main__':
    init_db()
    print('База данных создана: inspections.db')