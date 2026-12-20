# Build a planet: the user designs a planet, Evo's rule engine judges it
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

BUILD_CSS = """
.build-title { font-family: 'Orbitron', sans-serif; font-size: 2.4rem; font-weight: 900; margin-top: -1rem; }
.build-intro { color: #c5d2e0; font-size: 1.05rem; line-height: 1.6; margin-bottom: 1rem; }
.derived { color: #c5d2e0; font-size: 0.92rem; line-height: 1.6; }
"""
st.markdown(TAG_OPEN + BUILD_CSS + RESULT_CSS + TAG_CLOSE, unsafe_allow_html=True)

# ---------- plain-language text ----------
STARS = {
    "M (red dwarf)": dict(star_temp=3300, star_brightness=0.02, star_mass=0.3,
        help="Small, cool, red star. The most common kind in the galaxy. Very long life, but can throw violent flares."),
    "K (orange)": dict(star_temp=4500, star_brightness=0.3, star_mass=0.75,
        help="A bit smaller and cooler than the Sun. Lives longer than the Sun and is calmer than red dwarfs."),
    "G (like the Sun)": dict(star_temp=5778, star_brightness=1.0, star_mass=1.0,
        help="A star like our Sun. The only kind we know for sure can host life."),
    "F or hotter": dict(star_temp=6500, star_brightness=2.5, star_mass=1.3,
        help="Bigger, hotter, brighter star. Burns out faster, so life has less time."),
}


def mass_from_radius(r):
    # rough rule from real planets: small planets are rocky (dense), big ones are puffy gas
    return r ** 3.7 if r <= 1.5 else 4.5 * (r / 1.5) ** 1.6


# ---------- title + guide ----------
t_left, t_right = st.columns([3, 1], vertical_alignment="center")
with t_left:
    st.markdown('<div class="build-title">BUILD A PLANET</div>', unsafe_allow_html=True)
with t_right:
    if st.button("⚙️ Go to advanced panel", use_container_width=True, key="go_advanced",
                 help="Change all 33 properties of a planet, not only these 6. For curious users."):
        st.switch_page("views/advanced.py")

st.markdown(
    '<div class="build-intro">Design your own planet with 6 simple choices. Evo then checks it against the '
    "<b>6 things life needs</b> (liquid, energy, building blocks, self-copying, container and stability) and tells you "
    "<b>how far life could get</b> there.</div>",
    unsafe_allow_html=True,
)
with st.expander("📖 How this works (read me first)"):
    st.markdown(
        """
**What happens when you press the button?**
Evo uses its **rule engine**: a list of rules taken from real science papers (you can read them on the
*Science behind the project* page). Each rule checks one need for life and gives it a score from 0 (missing) to 1 (perfect).
The **weakest** need decides the result, like the weakest link in a chain.

**What about everything I don't choose?**
A real planet has 33 properties (chemistry, volcanoes, salt, magnetic field and more). Here you choose the 6 most important ones.
All the others are copied from **early Earth, about 4 billion years ago**, the only planet where we know life started.
To change all 33, use the **Go to advanced panel** button at the top right.

**What does K mean?**
Kelvin is the temperature unit scientists use. To get °C, subtract 273. Example: 288 K = 15 °C, Earth's average today.
"""
    )

# ---------- the 6 inputs ----------
left, right = st.columns([1, 1], gap="large")
with left:
    st.markdown("### Your planet")
    star_name = st.selectbox("1. Star type", list(STARS), index=2,
                             help="The kind of star your planet circles. " + " | ".join(
                                 f"{k}: {v['help']}" for k, v in STARS.items()))
    star = STARS[star_name]
    st.caption(star["help"])

    comfy = star["star_brightness"] ** 0.5  # distance where the planet gets the same light as Earth
    distance = st.slider("2. Distance from the star (AU)", 0.01, 10.0, float(round(comfy, 2)), 0.01,
                         key=f"dist_{star_name}",
                         help="1 AU = Earth's distance from the Sun (150 million km). Closer = hotter, further = colder.")
    st.caption(f"For this star, a distance of about **{comfy:.2f} AU** gives the same warmth Earth gets from the Sun.")

    radius = st.slider("3. Planet size (times Earth)", 0.3, 15.0, 1.0, 0.1,
                       help="1 = same size as Earth. Above about 1.6, planets are usually covered in thick gas "
                            "(no solid ground). Above 4, they are gas giants like Neptune or Jupiter.")

    greenhouse = st.slider("4. Thickness of the air (warming, K)", 0, 100, 30, 5,
                           help="Air acts like a blanket: it traps heat. 0 = no air (like the Moon). "
                                "Earth's air adds about 33 K. Venus's thick air adds over 400 K.")

    liquid = st.selectbox("5. Main liquid", list(LIQUIDS), index=0,
                          help="The liquid where life's chemistry happens. Each one is only liquid in a certain temperature range.")
    st.caption(LIQUIDS[liquid])

    cover = st.slider("6. How much of the surface is covered by liquid (%)", 0, 100, 70, 5,
                      help="Earth today: about 71% ocean. More liquid = more places for chemistry to happen.")

# ---------- build the planet (the 27 other properties come from early Earth) ----------
light = star["star_brightness"] / distance ** 2          # light received, Earth = 1
temp_no_air = 255 * light ** 0.25                         # temperature with no air, Earth = 255 K
surface_temp = temp_no_air + greenhouse
mass = mass_from_radius(radius)
gravity = mass / radius ** 2

planet = dict(EARLY_EARTH)
planet.update(
    star_temp=star["star_temp"], star_brightness=star["star_brightness"], star_mass=star["star_mass"],
    orbit_distance=distance, light_received=light, planet_temp_no_air=temp_no_air,
    surface_temp=surface_temp, planet_radius=radius, planet_mass=mass, surface_gravity=gravity,
    liquid_type=liquid, liquid_cover=cover,
)

with right:
    st.markdown("### What Evo calculated from your choices")
    st.markdown(
        f'<div class="glass derived">'
        f"☀️ Light received: <b>{light:.2f}</b> times what Earth gets<br>"
        f"🌡️ Temperature without air: <b>{temp_no_air:.0f} K</b> ({temp_no_air - 273:.0f} °C)<br>"
        f"🌡️ Surface temperature with air: <b>{surface_temp:.0f} K</b> ({surface_temp - 273:.0f} °C)<br>"
        f"⚖️ Mass: <b>{mass:.1f}</b> times Earth (estimated from size)<br>"
        f"🪨 Gravity: <b>{gravity:.1f}</b> times Earth's"
        f"</div>",
        unsafe_allow_html=True,
    )
    st.caption("These are worked out with simple physics, so you don't have to guess them. "
               "Example: twice as far from the star means 4 times less light.")
    if radius > 4 and liquid not in ("cloud", "none"):
        st.warning("A planet this big is a gas giant with no solid ground, so it can't have a surface ocean. "
                   "Try 'cloud' as the liquid.")

    if st.button("🔭 Check my planet for life", type="primary", use_container_width=True):
        st.session_state["last_result"] = (planet, predict_life(planet))

    if "last_result" in st.session_state:
        p, r = st.session_state["last_result"]
        show_result(p, r, key="build")
