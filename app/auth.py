# Evo accounts: register and log in (passwords are hashed with bcrypt)
import re
import sqlite3
from pathlib import Path
import bcrypt

DB = Path(__file__).resolve().parent.parent / "data" / "users.db"


def connect():
    DB.parent.mkdir(exist_ok=True)
    con = sqlite3.connect(DB)
    con.execute(
        """CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash BLOB NOT NULL,
            photo BLOB,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )"""
    )
    return con


def register(username, email, password, password2):
    """Returns (True, message) if the account was created, else (False, reason)."""
    username = username.strip()
    email = email.strip().lower()
    if len(username) < 3:
        return False, "Username needs at least 3 characters."
    if not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email):
        return False, "Please enter a valid email."
    if len(password) < 8:
        return False, "Password needs at least 8 characters."
    if password != password2:
        return False, "The two passwords are different."
    hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
    con = connect()
    try:
        with con:
            con.execute(
                "INSERT INTO users (username, email, password_hash) VALUES (?, ?, ?)",
                (username, email, hashed),
            )
    except sqlite3.IntegrityError:
        return False, "This username or email already exists."
    finally:
        con.close()
    return True, "Account created! You can sign in now."


def check_login(login, password):
    """Returns the user as a dict if login is correct, else None."""
    login = login.strip()
    con = connect()
    row = con.execute(
        "SELECT id, username, email, password_hash FROM users "
        "WHERE username = ? OR email = ?",
        (login, login.lower()),
    ).fetchone()
    con.close()
    if row and bcrypt.checkpw(password.encode(), row[3]):
        return {"id": row[0], "username": row[1], "email": row[2]}
    return None