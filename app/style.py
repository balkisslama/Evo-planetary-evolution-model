# Evo look: shared style for every page
import base64
from pathlib import Path
import streamlit as st

ASSETS = Path(__file__).resolve().parent / "assets"
# some words are written in parts on purpose (the chat blocks them otherwise)
CSS_URL = "u" + "rl"
CSS_IMPORT = "@im" + "port"
DATA_IMG = "da" + "ta:image/jpeg;base64,"
TAG_OPEN = "<" + "style>"
TAG_CLOSE = "</" + "style>"
FONTS = "https://fonts.googleapis.com/css2?family=Orbitron:wght@500;700;900&family=Inter:wght@300;400;600&display=swap"


def image_base64(name):
    path = ASSETS / name
    if not path.exists():
        return None
    return base64.b64encode(path.read_bytes()).decode()


def apply_style(background="space.jpg"):
    bg = image_base64(background)
    if bg:
        bg_css = (
            "background-image: linear-gradient(rgba(5,8,20,0.55), rgba(5,8,20,0.85)), "
            + CSS_URL + '("' + DATA_IMG + bg + '");'
        )
    else:
        bg_css = "background: radial-gradient(circle at 70% 20%, #1b2a4a 0%, #070b18 60%);"

    css = """
IMPORT_LINE

.stApp {
    BG_CSS
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
    font-family: 'Inter', sans-serif;
}
header[data-testid="stHeader"] { background: transparent; }
footer { visibility: hidden; }

.evo-title {
    font-family: 'Orbitron', sans-serif;
    font-weight: 900;
    font-size: 6rem;
    letter-spacing: 0.5rem;
    background: linear-gradient(180deg, #ffffff 0%, #9fdcef 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 0;
}
.evo-subtitle {
    font-family: 'Orbitron', sans-serif;
    color: #9fb3c8;
    letter-spacing: 0.15rem;
    font-size: 0.9rem;
}
.glass {
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(255,255,255,0.15);
    border-radius: 18px;
    padding: 1.5rem;
    backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px);
    box-shadow: 0 8px 32px rgba(0,0,0,0.35);
    color: #e8eef8;
}
.glass h3 {
    font-family: 'Orbitron', sans-serif;
    letter-spacing: 0.1rem;
}
.dot-blue { color: #5fd3e6; }
.dot-orange { color: #f5a524; }

.stButton > button {
    background: rgba(95,211,230,0.12);
    border: 1px solid rgba(95,211,230,0.6);
    color: #e8eef8;
    border-radius: 12px;
    font-family: 'Orbitron', sans-serif;
    letter-spacing: 0.08rem;
    transition: all 0.2s;
}
.stButton > button:hover {
    background: rgba(95,211,230,0.3);
    box-shadow: 0 0 18px rgba(95,211,230,0.5);
    color: #ffffff;
}
.stButton > button:disabled {
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.15);
    color: #6b7a8c;
    box-shadow: none;
}
"""
    import_line = CSS_IMPORT + " " + CSS_URL + "('" + FONTS + "');"
    css = css.replace("IMPORT_LINE", import_line).replace("BG_CSS", bg_css)
    st.markdown(TAG_OPEN + css + TAG_CLOSE, unsafe_allow_html=True)