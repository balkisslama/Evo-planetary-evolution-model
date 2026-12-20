# Evo home page (the first view after login)
import streamlit as st
from style import apply_style, TAG_OPEN, TAG_CLOSE
from topbar import show_topbar

apply_style("space.png")
show_topbar()

HOME_CSS = """
.home-title { margin-top: -1.5rem; line-height: 1; }
.hero-text { font-size: 1.15rem; line-height: 1.7; color: #e8eef8; margin-top: 0.8rem; }
.hero-list { font-size: 1.05rem; line-height: 1.9; color: #e8eef8; }
.hero-note { color: #9fb3c8; font-size: 0.9rem; margin-top: 0.8rem; }
.card-title { font-family: 'Orbitron', sans-serif; font-size: 1.2rem; letter-spacing: 0.1rem; margin-bottom: 0.5rem; }
.card-text { color: #c5d2e0; font-size: 0.95rem; min-height: 3.2rem; }
"""
st.markdown(TAG_OPEN + HOME_CSS + TAG_CLOSE, unsafe_allow_html=True)

# HOW MUCH TO PULL UP: make -1.5rem more negative (e.g. -3rem) to go higher

left, right = st.columns([1.1, 1], vertical_alignment="top")
with left:
    st.markdown('<div class="evo-title home-title">EVO</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="hero-text">Evo checks the conditions that let life begin on early Earth: '
        "liquid, energy, chemistry and time. It uses them to estimate how far life could get "
        "on other planets, from simple chemistry all the way to evolving life.</div>",
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="hero-list">'
        '<span class="dot-blue">●</span> Explore about 5,000 real NASA planets, scored by Evo.<br>'
        '<span class="dot-orange">●</span> Build your own planet and see what kind of life it '
        "could host and what holds it back.</div>"
        '<div class="hero-note">Based on published science. These results are estimates, '
        "not discoveries.</div>",
        unsafe_allow_html=True,
    )
# right side stays empty so the background planet shows through

st.write("")

cards = [
    ("📊 DASHBOARD", "See how Evo scored about 5,000 real NASA planets.",
     "views/dashboard.py", "Open dashboard"),
    ("🪐 BUILD A PLANET", "Choose a star, a size, water and more, then check if life could start.",
     "views/build.py", "Build a planet"),
    ("🌍 MY PLANETS", "Your saved planets, ready to compare and to evolve.",
     "views/my_planets.py", "Open my planets"),
]
cols = st.columns(3)
for col, (title, text, page, label) in zip(cols, cards):
    with col:
        st.markdown(f'<div class="glass"><div class="card-title">{title}</div>'
                    f'<div class="card-text">{text}</div></div>', unsafe_allow_html=True)
        if st.button(label, key=page, use_container_width=True):
            st.switch_page(page)