# Evo result card: the glass card that shows what Evo found for one planet.
# Used by "Build a planet" and by the "Advanced panel", so both pages look the same.
import streamlit as st
from style import TAG_OPEN, TAG_CLOSE
from planet_store import save_planet, count_planets

RESULT_CSS = """
.glass {
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(255,255,255,0.15);
    border-radius: 18px;
    padding: 1.2rem 1.4rem;
    backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px);
    margin-bottom: 0.8rem;
}
.res-stage { font-family: 'Orbitron', sans-serif; font-size: 1.7rem; font-weight: 800; color: #ff9f43; }
.res-label { color: #9fb3c8; font-size: 0.85rem; margin-top: 0.8rem; }
.res-value { color: #ffffff; font-size: 1.15rem; font-weight: 600; }
.res-help { color: #9fb3c8; font-size: 0.85rem; line-height: 1.45; }
"""

# ---------- plain-language text ----------
STAGES = {
    0: ("No life", "At least one basic need is missing, so nothing can start."),
    1: ("Chemistry only", "Interesting chemicals form, but nothing can copy itself yet. Not alive."),
    2: ("Self-copying molecules", "Some molecules can copy themselves. The first spark, but not a cell yet."),
    3: ("Contained cells", "Those molecules are wrapped inside tiny bags (cells). The earliest kind of life."),
    4: ("Evolving life", "Cells copy themselves, change a little each time, and the best survive. Real life, like early Earth."),
}
NEEDS = {
    "liquid": "No liquid: too hot (it boils) or too cold (it freezes), so chemicals have nothing to mix in.",
    "energy": "Not enough energy: nothing powers the chemistry (starlight, heat, lightning or hot vents).",
    "building_blocks": "Missing building blocks: not enough carbon, nitrogen or phosphorus, the ingredients of every living thing.",
    "self_copying": "Molecules can't copy themselves, so reproduction can never start.",
    "container": "No container: the liquid is too salty or acidic for the tiny bubble-like skins that make a cell.",
    "stability": "Not stable long enough: the star dies too soon, flares too much, or asteroids hit too often.",
}
NEED_LABELS = {
    "liquid": "1. Liquid (a place for chemicals to mix)",
    "energy": "2. Energy (power for the chemistry)",
    "building_blocks": "3. Building blocks (carbon, nitrogen, phosphorus)",
    "self_copying": "4. Self-copying (molecules that copy themselves)",
    "container": "5. Container (a skin that holds a cell together)",
    "stability": "6. Stability (enough calm time)",
}
LIQUIDS = {
    "water": "Water: liquid between 0 and 100 °C (273 to 373 K). The liquid of all life on Earth.",
    "ammonia": "Ammonia: liquid on colder worlds, about -80 to -35 °C (195 to 240 K).",
    "methane": "Methane: liquid on very cold worlds, about -180 to -90 °C (90 to 190 K), like the lakes on Saturn's moon Titan.",
    "cloud": "Cloud droplets: for giant gas planets with no solid ground. Life would float in water droplets high in the clouds. Very uncertain.",
    "none": "No liquid at all.",
}


def star_type(star_temp):
    """Star family from its surface temperature (K), with a plain-words description."""
    t = float(star_temp)
    if t < 3900:
        return "M (red dwarf)", "Small, cool, red star. The most common kind in the galaxy."
    if t < 5300:
        return "K (orange)", "A bit smaller and cooler than the Sun, and calmer than red dwarfs."
    if t < 6000:
        return "G (like the Sun)", "A star like our Sun."
    return "F or hotter", "Bigger, hotter, brighter star that burns out faster."


def need_text(v):
    parts = [p.strip() for p in str(v).split(",") if p.strip()]
    if parts == ["none"]:
        return "Nothing: every need is met perfectly."
    return " ".join(NEEDS.get(p, p) for p in parts) or "Nothing: every need is met perfectly."


def show_result(p, r, key, show_needs=False):
    """Draws the glass result card + the 2 buttons. key = a short word unique to the page."""
    st.markdown(TAG_OPEN + RESULT_CSS + TAG_CLOSE, unsafe_allow_html=True)
    stage = int(r.get("stage", 0))
    stage_name, stage_help = STAGES.get(stage, ("Unknown", ""))
    plaus = float(r.get("plausibility", 0))
    liquid = str(r.get("liquid", p["liquid_type"]))
    st.markdown(
        f'<div class="glass">'
        f'<div class="res-label">LIFE STAGE REACHED (0 to 4)</div>'
        f'<div class="res-stage">{stage}. {stage_name}</div>'
        f'<div class="res-help">{stage_help}</div>'
        f'<div class="res-label">PLAUSIBILITY SCORE</div>'
        f'<div class="res-value">{plaus:.0f} / 100</div>'
        f'<div class="res-help">How strongly science supports this result. Early Earth scores 70. '
        f"It is lower when the weakest need is shaky or the science behind it is less certain.</div>"
        f'<div class="res-label">LIQUID USED</div>'
        f'<div class="res-value">{LIQUIDS.get(liquid, liquid)}</div>'
        f'<div class="res-label">WHAT HOLDS LIFE BACK</div>'
        f'<div class="res-help">{need_text(r.get("limiting_factor", ""))}</div>'
        f"</div>",
        unsafe_allow_html=True,
    )

    if show_needs and "scores" in r:
        with st.expander("📏 Score for each of the 6 needs", expanded=True):
            st.caption("Each need gets a score from 0 (missing) to 1 (perfect). A need passes at 0.5. "
                       "The lowest one is the weakest link, and it decides the result. "
                       "Example: early Earth gets 0.7 for building blocks, so that is its weakest link.")
            for name, label in NEED_LABELS.items():
                score = float(r["scores"].get(name, 0))
                mark = "✅" if score >= 0.5 else "❌"
                st.progress(min(max(score, 0.0), 1.0), text=f"{mark} {label}: {score:.2f}")

    b1, b2 = st.columns(2)
    naming_key = f"{key}_naming"
    with b1:
        if st.button("➕ Add to My planets", use_container_width=True, key=f"{key}_add",
                     help="Save this planet to your own list. It stays there even after you log out or close the app."):
            st.session_state[naming_key] = True
            st.session_state.pop(f"{key}_saved", None)
    with b2:
        can_evolve = stage >= 1
        if st.button("🧬 Make it evolve", use_container_width=True, disabled=not can_evolve, key=f"{key}_evolve",
                     help="Watch life change over millions of years. Only possible if life can at least start (stage 1 or more)."):
            st.info("The evolution page is coming in step 10.")
        if not can_evolve:
            st.caption("Greyed out: no life can start here, so there is nothing to evolve.")

    # step 2 of saving: give the planet a name
    if st.session_state.get(naming_key):
        with st.form(f"{key}_name_form", clear_on_submit=True):
            st.markdown("**Give your planet a name**")
            name = st.text_input("Planet name", value=f"My planet {count_planets() + 1}", max_chars=40,
                                 help="Any name you like, for example 'Blue Marble 2' or 'Hot Rock'. "
                                      "You can save the same planet twice with different names.")
            s1, s2 = st.columns(2)
            save = s1.form_submit_button("💾 Save", use_container_width=True)
            cancel = s2.form_submit_button("Cancel", use_container_width=True)
        if save:
            save_planet(name, dict(p), r)
            st.session_state[naming_key] = False
            st.session_state[f"{key}_saved"] = name.strip() or "Unnamed planet"
            st.rerun()
        if cancel:
            st.session_state[naming_key] = False
            st.rerun()

    if st.session_state.get(f"{key}_saved"):
        st.success(f"Saved **{st.session_state[f'{key}_saved']}** to My planets! It will still be there next time you log in.")
        if st.button("🪐 Open My planets", use_container_width=True, key=f"{key}_open_mine"):
            st.switch_page("views/my_planets.py")
