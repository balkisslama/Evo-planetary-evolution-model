# Evo planet store: saves each user's planets in data/users.db so they stay after a restart.
# A "database" here is just one file on your computer (data/users.db) that holds tables, like Excel sheets.
# This file adds one new table, "saved_planets": one row per saved planet, linked to the user who saved it.
import json
import sqlite3
from datetime import datetime
from pathlib import Path
import streamlit as st

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "data" / "users.db"


def _connect():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(DB_PATH)
    con.execute(
        """CREATE TABLE IF NOT EXISTS saved_planets (
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               username TEXT NOT NULL,
               name TEXT NOT NULL,
               planet_json TEXT NOT NULL,
               result_json TEXT NOT NULL,
               saved_at TEXT NOT NULL
           )"""
    )
    return con


def _to_plain(value):
    # numbers from numpy (used by the rule engine) can't go into JSON directly, so turn them into normal numbers
    if hasattr(value, "item"):
        return value.item()
    return str(value)


def current_username():
    """The name of the logged-in user (works whether the login stored a name or a small dict)."""
    user = st.session_state.get("user", "guest")
    if isinstance(user, dict):
        for k in ("username", "email", "name"):
            if user.get(k):
                return str(user[k])
    return str(user)


def save_planet(name, planet, result):
    with _connect() as con:
        con.execute(
            "INSERT INTO saved_planets (username, name, planet_json, result_json, saved_at) VALUES (?, ?, ?, ?, ?)",
            (current_username(), name.strip() or "Unnamed planet",
             json.dumps(planet, default=_to_plain), json.dumps(result, default=_to_plain),
             datetime.now().strftime("%Y-%m-%d %H:%M")),
        )


def list_planets():
    """All planets of the logged-in user, newest first. Each one: dict with id, name, planet, result, saved_at."""
    with _connect() as con:
        rows = con.execute(
            "SELECT id, name, planet_json, result_json, saved_at FROM saved_planets "
            "WHERE username = ? ORDER BY id DESC",
            (current_username(),),
        ).fetchall()
    return [dict(id=r[0], name=r[1], planet=json.loads(r[2]), result=json.loads(r[3]), saved_at=r[4]) for r in rows]


def count_planets():
    with _connect() as con:
        return con.execute("SELECT COUNT(*) FROM saved_planets WHERE username = ?",
                           (current_username(),)).fetchone()[0]


def delete_planet(planet_id):
    # the username check means nobody can delete another user's planet
    with _connect() as con:
        con.execute("DELETE FROM saved_planets WHERE id = ? AND username = ?", (planet_id, current_username()))
