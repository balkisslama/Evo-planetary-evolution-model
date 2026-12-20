# Advanced panel: change all 33 properties of a planet, then Evo's rule engine judges it
import math
import sys
from pathlib import Path
import streamlit as st
from style import apply_style, TAG_OPEN, TAG_CLOSE
from topbar import show_topbar
from result_card import show_result, LIQUIDS, RESULT_CSS

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "src"))
from evo_rules import predict_life, EARLY_EARTH  # the science rules from notebook 4

apply_style("space.jpg")
show_topbar()

ADV_CSS = """
.adv-title { font-family: 'Orbitron', sans-serif; font-size: 2.4rem; font-weight: 900; margin-top: -1rem; }
.adv-intro { color: #c5d2e0; font-size: 1.05rem; line-height: 1.6; margin-bottom: 1rem; }
.group-title { font-family: 'Orbitron', sans-serif; font-size: 1.05rem; letter-spacing: 0.08rem; color: #5fd3e6; }
.planet-stage {
    position: relative; height: 330px; display: flex; align-items: center; justify-content: center;
}
.orbit-ring {
    position: absolute; width: 92%; height: 34%; border-radius: 50%;
    border: 1px solid rgba(95,211,230,0.45); box-shadow: 0 0 18px rgba(95,211,230,0.25);
}
.star-dot { position: absolute; left: 4%; top: 12%; width: 46px; height: 46px; border-radius: 50%; }
.planet-ball { border-radius: 50%; position: relative; }
.planet-name { text-align: center; font-family: 'Orbitron', sans-serif; letter-spacing: 0.1rem; color: #e8eef8; }
.planet-facts { text-align: center; color: #c5d2e0; font-size: 0.92rem; line-height: 1.6; }
"""
st.markdown(TAG_OPEN + ADV_CSS + RESULT_CSS + TAG_CLOSE, unsafe_allow_html=True)

YES_NO = ["yes", "no"]
LMH = ["low", "medium", "high"]
NOT_USED = "Not used by the life check yet. It is saved with your planet."

# ---------- the 33 properties ----------
# Each one: (column name, label, kind, settings, plain-words help).
# kind "num" = type a number, "slider" = drag, "choice" = pick from a list.
# settings for numbers = (lowest, highest, step, how many decimals to show)
GROUPS = {
    "A. The star": [
        ("star_temp", "1. Star surface temperature (K)", "num", (575.0, 27730.0, 100.0, "%.0f"),
         "How hot the star's surface is. It sets the star's colour: red stars are about 3,000 K, "
         "our Sun 5,772 K, blue stars over 10,000 K."),
        ("star_brightness", "2. Star brightness (times the Sun)", "num", (0.0001, 53.0, 0.01, "%.4f"),
         "How much light the star gives off in total. 1 = our Sun today. "
         "The young Sun was fainter: about 0.72."),
        ("star_mass", "3. Star mass (times the Sun)", "num", (0.015, 2.52, 0.01, "%.3f"),
         "How heavy the star is. Heavy stars burn out fast: a star twice the Sun's mass lives "
         "about 1.8 billion years, the Sun about 10 billion. Less time means less chance for life."),
        ("star_age", "4. Star age (billion years)", "slider", (0.0, 13.0, 0.1, "%.1f"),
         "How old the star is. The Sun was about 0.6 billion years old when life began on Earth. Today it is 4.6."),
        ("star_uv", "5. Ultraviolet light (times the Sun today)", "num", (0.1, 100.0, 0.5, "%.1f"),
         "Ultraviolet (UV) is the invisible light that gives you sunburn. It can help make life's "
         "ingredients, but too much breaks them. The young Sun gave about 5 times more than today."),
        ("star_flares", "6. Star flares", "choice", LMH,
         "Flares are sudden bursts of energy and particles from the star. Red dwarfs flare a lot. "
         "They only hurt life here if the planet has no magnetic field to shield it."),
    ],
    "B. The planet": [
        ("planet_mass", "7. Planet mass (times Earth)", "num", (0.015, 8899.0, 0.1, "%.3f"),
         "How heavy the planet is. 1 = Earth. Example: Jupiter is 318."),
        ("planet_radius", "8. Planet size (times Earth)", "num", (0.31, 77.3, 0.1, "%.2f"),
         "How wide the planet is. 1 = Earth. Above about 1.6, planets are usually wrapped in thick gas. "
         "Above 4, they are gas giants with no solid ground, like Neptune (3.9) or Jupiter (11)."),
        ("orbit_distance", "9. Distance from the star (AU)", "num", (0.004, 7506.0, 0.01, "%.3f"),
         "1 AU = Earth's distance from the Sun, about 150 million km. Closer = more light and heat."),
        ("light_received", "10. Light received (times Earth today)", "num", (0.0, 636352.0, 0.01, "%.3f"),
         "How much starlight reaches the planet. Earth today = 1, early Earth = 0.72. "
         "At 0.1 or more, starlight alone gives enough energy for chemistry."),
        ("planet_temp_no_air", "11. Temperature without air (K)", "num", (6.0, 7869.0, 1.0, "%.0f"),
         "How warm the planet would be with no air at all, heated only by starlight. "
         "Earth today: 255 K (-18 °C). The air then adds the rest."),
        ("surface_temp", "12. Surface temperature (K)", "slider", (50.0, 2000.0, 1.0, "%.0f"),
         "The real temperature on the ground, with the air's warming included. Early Earth: about 300 K (27 °C). "
         "It decides whether your liquid is really liquid. To get °C, subtract 273."),
        ("surface_gravity", "13. Gravity (times Earth)", "num", (0.01, 10.0, 0.1, "%.2f"),
         "How strongly the planet pulls things down. 2 = you would feel twice as heavy. Mars: 0.38."),
        ("tidally_locked", "14. Tidally locked", "choice", YES_NO,
         "Tidally locked = one side always faces the star, like the Moon always shows Earth the same face. "
         "One half is always day, the other always night."),
        ("magnetic_field", "15. Magnetic field", "choice", YES_NO,
         "An invisible shield made by the planet's hot metal core. It blocks harmful particles from the star. "
         "Earth already had one 4.2 billion years ago. Without it, Evo lowers the stability score."),
    ],
    "C. The liquid and the surface": [
        ("liquid_type", "16. Main liquid", "choice", list(LIQUIDS),
         "The liquid where life's chemistry happens. Each liquid is only liquid in a certain temperature range."),
        ("liquid_cover", "17. Surface covered by liquid (%)", "slider", (0.0, 100.0, 1.0, "%.0f"),
         "How much of the surface is liquid. Early Earth: about 90%. Below 10%, Evo lowers the liquid score. "
         "Not used for cloud droplets or an ocean under ice."),
        ("wet_dry_cycles", "18. Wet-dry pools", "choice", YES_NO,
         "Pools on land that dry out and fill up again with rain, like hot-spring pools. "
         "Drying packs chemicals close together so they join into longer chains, and rain water is less salty."),
        ("ocean_under_ice", "19. Ocean under ice", "choice", YES_NO,
         "A liquid ocean hidden under a thick ice shell, like on Jupiter's moon Europa. "
         "The ice keeps it liquid even on a frozen planet. Only works with water."),
        ("salinity", "20. Salt (grams per kg of liquid)", "slider", (0.0, 300.0, 1.0, "%.0f"),
         "How salty the liquid is. Earth's ocean today: 35. Early Earth: about 60. "
         "Too much salt breaks the tiny skins (containers) that hold early cells together."),
        ("ph", "21. pH (0 = acid, 14 = alkaline)", "slider", (0.0, 14.0, 0.1, "%.1f"),
         "7 = neutral, like pure water. Lemon juice is about 2, soap about 10. "
         "Early cell skins hold together best between 6 and 9."),
        ("surface_pressure", "22. Air pressure (bar)", "num", (0.0, 1000.0, 0.1, "%.2f"),
         "How heavy the air is. Earth today = 1 bar. Venus = 92 bar, Mars = 0.006 bar."),
    ],
    "D. The atmosphere (the air)": [
        ("atmosphere_type", "23. Type of air", "choice", ["reducing", "neutral", "oxidizing"],
         "What the air is made of. Reducing = rich in hydrogen and methane, which helps make life's ingredients "
         "(Miller experiment, 1953). Neutral = mostly CO2 and nitrogen, like early Earth. "
         "Oxidizing = contains free oxygen, which breaks those ingredients down."),
        ("co2", "24. Carbon dioxide, CO2 (bar)", "num", (0.0, 100.0, 0.1, "%.4f"),
         "How much CO2 is in the air. CO2 is the gas that traps heat. "
         "Today Earth has only 0.0004 bar; early Earth had much more (about 1 here)."),
        ("oxygen", "25. Oxygen (times Earth today)", "num", (0.0, 2.0, 0.00001, "%.5f"),
         "Free oxygen in the air. Today = 1. Early Earth had almost none: 0.00001. "
         "Oxygen only appeared after life invented photosynthesis."),
    ],
    "E. Energy from the planet itself": [
        ("volcanic_activity", "26. Volcanoes", "choice", LMH,
         "How active the volcanoes are. They release heat and gases that can power chemistry. Young Earth: high."),
        ("hydrothermal_vents", "27. Hot vents on the sea floor", "choice", YES_NO,
         "Hot springs at the bottom of the ocean, where heated, mineral-rich water comes out. "
         "One of the top places where scientists think life could have begun."),
        ("lightning", "28. Lightning", "choice", YES_NO,
         "Lightning gives quick bursts of energy that turn simple gases into life's ingredients "
         "(shown by the Miller experiment in 1953). It adds a small bonus to the energy score."),
    ],
    "F. Chemistry and stability": [
        ("carbon_available", "29. Carbon", "choice", LMH,
         "Carbon is the backbone of every living molecule. Early Earth: high (CO2 in the air, carbon from meteorites)."),
        ("nitrogen_available", "30. Nitrogen", "choice", LMH,
         "Nitrogen is needed for DNA, RNA and proteins. Early Earth: medium."),
        ("phosphorus_available", "31. Phosphorus", "choice", LMH,
         "Phosphorus holds RNA and DNA together. Often rare. Early Earth: medium (brought by meteorites). "
         "Only counts for water-based life."),
        ("borate_present", "32. Borate", "choice", YES_NO,
         "Borate is a mineral that protects ribose, the sugar inside RNA, so it doesn't fall apart. "
         "It only matters if there are no wet-dry pools."),
        ("impact_rate", "33. Asteroid hits (times Earth today)", "num", (1.0, 10000.0, 10.0, "%.0f"),
         "How often space rocks hit the planet. Early Earth: about 1,000 times more than today. "
         "Above 5,000, Evo says the planet is too unstable."),
    ],
}
FIELDS = [f for group in GROUPS.values() for f in group]
# The properties the rule engine really uses (20 of the 33). The others are kept for later steps.
USED = {"star_mass", "star_flares", "light_received", "surface_temp", "magnetic_field", "liquid_type",
        "liquid_cover", "wet_dry_cycles", "ocean_under_ice", "salinity", "ph", "atmosphere_type",
        "volcanic_activity", "hydrothermal_vents", "lightning", "carbon_available", "nitrogen_available",
        "phosphorus_available", "borate_present", "impact_rate"}


def clean(name, kind, settings, value):
    """Makes a value safe for its input box (inside the allowed range, right type)."""
    if kind == "choice":
        return value if value in settings else settings[0]
    low, high = settings[0], settings[1]
    return float(min(max(float(value), low), high))


def load_values(values):
    """Puts a whole planet (all 33 values) into the input boxes."""
    for name, _, kind, settings, _ in FIELDS:
        st.session_state["adv_" + name] = clean(name, kind, settings, values.get(name, EARLY_EARTH[name]))


# First visit: start from early Earth. Coming back: start from your last planet.
start = st.session_state.get("adv_planet", EARLY_EARTH)
for name, _, kind, settings, _ in FIELDS:
    if "adv_" + name not in st.session_state:
        st.session_state["adv_" + name] = clean(name, kind, settings, start.get(name, EARLY_EARTH[name]))

# ---------- title + guide ----------
t_left, t_right = st.columns([3, 1], vertical_alignment="center")
with t_left:
    st.markdown('<div class="adv-title">ADVANCED PANEL</div>', unsafe_allow_html=True)
with t_right:
    if st.button("⬅️ Back to Build a planet", use_container_width=True, key="adv_back"):
        st.switch_page("views/build.py")

st.markdown(
    '<div class="adv-intro">Here you can change <b>all 33 properties</b> of a planet, grouped in 6 families '
    "(A to F). Everything starts at <b>early Earth, about 4 billion years ago</b>. Change anything you like: "
    "the result in the middle updates <b>by itself</b> every time you change a value.</div>",
    unsafe_allow_html=True,
)
with st.expander("📖 How this works (read me first)"):
    st.markdown(
        """
**What are the 33 properties?**
They are the same 33 columns Evo used everywhere in the project (simulated planets, the AI model, NASA planets).
They are grouped in 6 families: **A** the star, **B** the planet, **C** the liquid and the surface,
**D** the air, **E** the planet's own energy, **F** chemistry and stability.

**Do all 33 change the result?**
Not yet. The **life check** (Evo's rule engine, built from science papers) uses **20** of them.
The other 13 (for example star age or oxygen) are marked *"Not used by the life check yet"*.
They are still saved with your planet, so it is complete for the next steps.

**Why can I set values that don't match?**
In this panel you are the scientist, so nothing is forced. Example: you can set a far orbit **and** a hot surface.
Under 3 of the boxes, a small **physics check** tells you what simple physics would expect, so you can stay realistic.

**Units in plain words**
- **K (Kelvin):** temperature scale scientists use. °C = K - 273. Example: 300 K = 27 °C.
- **AU:** Earth's distance from the Sun, about 150 million km.
- **bar:** air pressure. 1 bar = the air pressure at sea level on Earth today.
- **times Earth / times the Sun:** 1 = the same as Earth (or the Sun), 2 = double.
"""
    )

b_reset, b_load, _ = st.columns([1, 1, 2])
with b_reset:
    st.button("🌍 Reset to early Earth", use_container_width=True, key="adv_reset",
              on_click=load_values, args=(EARLY_EARTH,),
              help="Puts all 33 values back to early Earth, about 4 billion years ago.")
with b_load:
    built = st.session_state.get("last_result")
    st.button("🪐 Load the planet I built", use_container_width=True, key="adv_load",
              disabled=built is None, on_click=load_values, args=(built[0] if built else EARLY_EARTH,),
              help="Copies the planet you checked on the 'Build a planet' page, so you can fine-tune it here. "
                   "Greyed out until you have checked a planet there.")


def show_field(name, label, kind, settings, help_text):
    key = "adv_" + name
    if kind == "choice":
        st.selectbox(label, settings, key=key, help=help_text)
    elif kind == "slider":
        low, high, step, fmt = settings
        st.slider(label, low, high, step=step, format=fmt, key=key, help=help_text)
    else:
        low, high, step, fmt = settings
        st.number_input(label, min_value=low, max_value=high, step=step, format=fmt, key=key, help=help_text)
    if name not in USED:
        st.caption("💤 " + NOT_USED)


def show_group(title, expanded):
    with st.expander(title, expanded=expanded):
        for field in GROUPS[title]:
            show_field(*field)
            v = st.session_state
            # small physics checks, so the user can keep the planet realistic
            if field[0] == "light_received":
                guess = v["adv_star_brightness"] / v["adv_orbit_distance"] ** 2
                st.caption(f"🧮 Physics check: brightness / distance² = **{guess:.3f}**")
            elif field[0] == "planet_temp_no_air":
                guess = 255 * v["adv_light_received"] ** 0.25
                st.caption(f"🧮 Physics check: 255 x light^0.25 = **{guess:.0f} K**")
            elif field[0] == "surface_temp":
                t = v["adv_surface_temp"]
                st.caption(f"That is **{t - 273:.0f} °C**.")
            elif field[0] == "surface_gravity":
                guess = v["adv_planet_mass"] / v["adv_planet_radius"] ** 2
                st.caption(f"🧮 Physics check: mass / size² = **{guess:.2f}**")
            elif field[0] == "liquid_type":
                st.caption(LIQUIDS[v["adv_liquid_type"]])


def planet_picture(p):
    """A simple drawing of the planet: its size, colour and star change with your values."""
    r = p["planet_radius"]
    size = int(min(max(150 + 55 * math.log10(r), 80), 260))
    t, liquid = p["surface_temp"], p["liquid_type"]
    if r > 4 or liquid == "cloud":
        colors, look = ("#f3dcb4", "#c08a55", "#3a2414"), "gas giant"
    elif t > 400:
        colors, look = ("#ffb070", "#c2401a", "#2a0805"), "hot, glowing surface"
    elif liquid == "water" and p["ocean_under_ice"] == "yes":
        colors, look = ("#ffffff", "#a9d6ee", "#2c4c6b"), "ice shell over an ocean"
    elif liquid == "none" or p["liquid_cover"] < 10:
        colors, look = ("#e0a878", "#8a5530", "#2a160b"), "dry, rocky"
    elif liquid == "water" and 273 <= t <= 373:
        colors, look = ("#8fe3ff", "#1f6fb2", "#071a35"), "liquid water ocean"
    elif liquid in ("methane", "ammonia"):
        colors, look = ("#f6cf86", "#b5762e", "#33200c"), "hazy, orange sky (like Titan)"
    else:
        colors, look = ("#ffffff", "#b8d4e6", "#3a5570"), "frozen"
    star_t = p["star_temp"]
    star_color = "#ff6b4a" if star_t < 3700 else "#ffb347" if star_t < 5200 else "#ffe680" if star_t < 6500 else "#cfe8ff"
    c1, c2, c3 = colors
    st.markdown(
        f'<div class="planet-stage">'
        f'<div class="orbit-ring"></div>'
        f'<div class="star-dot" style="background: radial-gradient(circle, #ffffff 0%, {star_color} 45%, transparent 72%);'
        f' box-shadow: 0 0 40px {star_color};"></div>'
        f'<div class="planet-ball" style="width:{size}px; height:{size}px;'
        f" background: radial-gradient(circle at 32% 30%, {c1} 0%, {c2} 55%, {c3} 100%);"
        f' box-shadow: 0 0 45px {c2}88, inset -18px -18px 40px rgba(0,0,0,0.55);"></div>'
        f"</div>"
        f'<div class="planet-name">YOUR PLANET</div>'
        f'<div class="planet-facts">Looks like: <b>{look}</b><br>'
        f"🌡️ {t:.0f} K ({t - 273:.0f} °C) · 📏 {r:.2f} x Earth · 💧 {liquid}, {p['liquid_cover']:.0f}%</div>",
        unsafe_allow_html=True,
    )
    st.caption("This picture is a simple drawing that changes with your values (size, heat, liquid, star colour). "
               "It is not a real photo.")


# ---------- the panel: inputs on both sides, the planet in the middle ----------
left, middle, right = st.columns([1.1, 1.2, 1.1], gap="medium")
with left:
    st.markdown('<div class="group-title">THE STAR AND THE PLANET</div>', unsafe_allow_html=True)
    show_group("A. The star", expanded=True)
    show_group("B. The planet", expanded=True)
with right:
    st.markdown('<div class="group-title">LIQUID, AIR, ENERGY, CHEMISTRY</div>', unsafe_allow_html=True)
    show_group("C. The liquid and the surface", expanded=True)
    show_group("D. The atmosphere (the air)", expanded=False)
    show_group("E. Energy from the planet itself", expanded=False)
    show_group("F. Chemistry and stability", expanded=False)

# read all 33 values from the boxes into one planet
planet = {name: st.session_state["adv_" + name] for name, *_ in FIELDS}
st.session_state["adv_planet"] = planet   # remembered if you leave the page and come back
result = predict_life(planet)

with middle:
    planet_picture(planet)
    if planet["planet_radius"] > 4 and planet["liquid_type"] not in ("cloud", "none"):
        st.warning("A planet bigger than 4 times Earth is a gas giant with no solid ground, so it can't have "
                   "a surface ocean. Try 'cloud' as the main liquid (group C).")
    if planet["ocean_under_ice"] == "yes" and planet["liquid_type"] != "water":
        st.info("An ocean under ice only works with water, so Evo ignores it for this liquid.")
    st.markdown("### What Evo found")
    st.caption("This updates by itself every time you change a value.")
    show_result(planet, result, key="adv", show_needs=True)
