import sqlite3
from flask import Flask, request

app = Flask(__name__)

def get_db():
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE users (name TEXT)")
    db.execute("INSERT INTO users VALUES ('alice'), ('bob')")
    return db

@app.route("/user")
def user():
    name = request.args.get("name", "")
    query = f"SELECT name FROM users WHERE name = '{name}'"
    rows = get_db().execute(query).fetchall()
    return {"users": rows}
