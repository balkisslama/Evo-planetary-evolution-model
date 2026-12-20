# Evo login / register page
from pathlib import Path
import streamlit as st
from auth import register, check_login
from style import TAG_OPEN, TAG_CLOSE

LOGO = Path(__file__).resolve().parent / "assets" / "logo.png"

LOGIN_CSS = """
.block-container {
    padding-top: 1.5rem !important;
    padding-bottom: 1rem !important;
}
[data-testid="stForm"] {
    background: rgba(255,255,255,0.07);
    border: 1px solid rgba(255,255,255,0.18);
    border-radius: 20px;
    padding: 1.5rem;
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    box-shadow: 0 8px 32px rgba(0,0,0,0.4);
}
.login-logo {
    font-family: 'Orbitron', sans-serif;
    font-weight: 900;
    font-size: 2.2rem;
    letter-spacing: 0.3rem;
    color: #ffffff;
}
.login-tag { color: #9fb3c8; font-size: 0.85rem; margin-top: -0.4rem; }
.login-welcome { text-align: center; font-size: 1.8rem; font-weight: 600; margin-top: 0; }
.login-sub { text-align: center; color: #c5d2e0; margin-bottom: 1rem; }
"""


def show_logo():
    if LOGO.exists():
        st.image(str(LOGO), width=260)
    else:
        st.markdown('<div class="login-logo">EVO</div>'
                    '<div class="login-tag">exploring other worlds</div>',
                    unsafe_allow_html=True)


def show_login():
    st.markdown(TAG_OPEN + LOGIN_CSS + TAG_CLOSE, unsafe_allow_html=True)

    # logo top left
    show_logo()

    left, middle, right = st.columns([1, 1.2, 1])
    with middle:
        st.markdown('<div class="login-welcome">Welcome to EVO</div>'
                    '<div class="login-sub">Sign in to explore life forms on exoplanets</div>',
                    unsafe_allow_html=True)

        tab_in, tab_up = st.tabs(["Sign In", "Register"])

        with tab_in:
            with st.form("sign_in"):
                login = st.text_input("Username or Email", placeholder="👤 Username or Email")
                password = st.text_input("Password", type="password", placeholder="🔒 Password")
                ok = st.form_submit_button("Sign In", use_container_width=True)
            if ok:
                user = check_login(login, password)
                if user:
                    st.session_state["user"] = user
                    st.rerun()
                else:
                    st.error("Wrong username/email or password.")
            st.caption("Forgot password? Password reset by email comes later.")

        with tab_up:
            with st.form("register"):
                username = st.text_input("Username")
                email = st.text_input("Email")
                pw1 = st.text_input("Password (8+ characters)", type="password")
                pw2 = st.text_input("Repeat password", type="password")
                ok = st.form_submit_button("Create account", use_container_width=True)
            if ok:
                success, message = register(username, email, pw1, pw2)
                if success:
                    st.success(message)
                else:
                    st.error(message)