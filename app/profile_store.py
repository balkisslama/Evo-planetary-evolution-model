# Evo profile photo: save and read it in the users database
from auth import connect


def get_photo(user_id):
    con = connect()
    row = con.execute("SELECT photo FROM users WHERE id = ?", (user_id,)).fetchone()
    con.close()
    return row[0] if row else None


def save_photo(user_id, data):
    con = connect()
    with con:
        con.execute("UPDATE users SET photo = ? WHERE id = ?", (data, user_id))
    con.close()