# Evo app: entry point (login check, then page navigation)
import streamlit as st
from style import apply_style
from login_page import show_login

st.set_page_config(page_title="Evo", page_icon="🪐", layout="wide",
                   initial_sidebar_state="collapsed")

# not logged in yet: show the login page only
if "user" not in st.session_state:
    apply_style("login.png")
    show_login()
    st.stop()

# logged in: all the pages of the app (menu hidden, we use our own buttons)
pages = [
    st.Page("views/home.py", title="Home", default=True),
    st.Page("views/science.py", title="Science"),
    st.Page("views/dashboard.py", title="Dashboard"),
    st.Page("views/build.py", title="Build a planet"),
    st.Page("views/advanced.py", title="Advanced panel"),
    st.Page("views/my_planets.py", title="My planets"),
]
st.navigation(pages, position="hidden").run()
