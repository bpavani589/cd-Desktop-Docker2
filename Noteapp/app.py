import sqlite3
from flask import Flask
app = Flask(__name__)

def q(sql, args=()):
    c = sqlite3.connect("/data/notes.db")
    c.execute("CREATE TABLE IF NOT EXISTS notes(t TEXT)")
    r = c.execute(sql, args).fetchall()
    c.commit(); c.close()
    return r

@app.route("/")
def show():
    return "<br>".join(r[0] for r in q("SELECT t FROM notes")) or "No notes"

@app.route("/add/<t>")
def add(t):
    q("INSERT INTO notes VALUES (?)", (t,))
    return "Note added successfully"

if __name__ == "__main__":
    app.run(host="0.0.0.0")