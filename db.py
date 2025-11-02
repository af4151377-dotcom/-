import sqlite3

class Databeas:
    def __init__(self, db):
        self.con = sqlite3.connect(db)
        self.cur = self.con.cursor()
        self.cur.execute("""
            CREATE TABLE IF NOT EXISTS employees(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                jop TEXT,
                gender TEXT,
                age TEXT,
                mail TEXT,
                phon TEXT,
                address TEXT
            )
        """)
        self.con.commit()

    def add(self, name, jop, gender, age, mail, phon, address):
        self.cur.execute(
            "INSERT INTO employees VALUES (NULL, ?, ?, ?, ?, ?, ?, ?)",
            (name, jop, gender, age, mail, phon, address)
        )
        self.con.commit()

    def updat(self, id, name, jop, gender, age, mail, phon, address):
        self.cur.execute("""
            UPDATE employees SET
                name = ?, jop = ?, gender = ?, age = ?, mail = ?, phon = ?, address = ?
            WHERE id = ?
        """, (name, jop, gender, age, mail, phon, address, id))
        self.con.commit()

    def dell(self, id):
        self.cur.execute("DELETE FROM employees WHERE id = ?", (id,))
        self.con.commit()

    def fetch(self):
        self.cur.execute("SELECT * FROM employees")
        return self.cur.fetchall()

    def __del__(self):
        self.con.close()
