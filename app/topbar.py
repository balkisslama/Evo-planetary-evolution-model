# Evo top bar: logo, science link, welcome, photo, menu
import base64
from pathlib import Path
import streamlit as st
from style import TAG_OPEN, TAG_CLOSE
from profile_store import get_photo, save_photo

LOGO = Path(__file__).resolve().parent / "assets" / "logo.png"
IMG_TAG = "<im" + "g"
DATA_PNG = "da" + "ta:image/png;base64,"

TOPBAR_CSS = """
.block-container { padding-top: 1.2rem !important; }
.welcome { text-align: right; color: #e8eef8; font-size: 1.05rem; }
.avatar {
    width: 48px; height: 48px; border-radius: 50%; object-fit: cover;
    border: 2px solid rgba(95,211,230,0.7);
}
.avatar-empty {
    width: 48px; height: 48px; border-radius: 50%;
    background: rgba(95,211,230,0.2); border: 2px solid rgba(95,211,230,0.7);
    display: flex; align-items: center; justify-content: center;
    font-weight: 700; font-size: 1.2rem; color: #ffffff;
}
hr.topline { border: none; border-top: 1px solid rgba(255,255,255,0.12); margin: 0.3rem 0 1rem 0; }
"""


def avatar_html(user):
    photo = get_photo(user["id"])
    if photo:
        b64 = base64.b64encode(photo).decode()
        return IMG_TAG + ' class="avatar" src="' + DATA_PNG + b64 + '">'
    return '<div class="avatar-empty">' + user["username"][0].upper() + "</div>"


def show_topbar():
    st.markdown(TAG_OPEN + TOPBAR_CSS + TAG_CLOSE, unsafe_allow_html=True)
    user = st.session_state["user"]

    c_logo, c_sci, c_space, c_hi, c_pic, c_menu = st.columns(
        [2.2, 2.8, 2.5, 2.2, 0.6, 0.8], vertical_alignment="center"
    )
    with c_logo:
        if LOGO.exists():
            st.image(str(LOGO), width=200)
        else:
            st.markdown('<div class="evo-subtitle">EVO</div>', unsafe_allow_html=True)
    with c_sci:
        if st.button("SCIENCE BEHIND THE PROJECT", key="go_science"):
            st.switch_page("views/science.py")
    with c_hi:
        st.markdown(f'<div class="welcome">Welcome to Evo, {user["username"]}!</div>',
                    unsafe_allow_html=True)
    with c_pic:
        st.markdown(avatar_html(user), unsafe_allow_html=True)
    with c_menu:
        with st.popover("⚙️"):
            st.write("**Profile photo**")
            up = st.file_uploader("Choose a photo", type=["png", "jpg", "jpeg"], key="photo_up")
            if up is not None and st.button("Save photo", key="save_photo"):
                save_photo(user["id"], up.getvalue())
                st.rerun()
            st.divider()
            if st.button("🏠 Home", key="menu_home"):
                st.switch_page("views/home.py")
            if st.button("Log out", key="menu_logout"):
                del st.session_state["user"]
                st.rerun()

    st.markdown('<hr class="topline">', unsafe_allow_html=True)