# Evo dashboard: results of the Evo engine on real NASA planets
from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st
from style import apply_style, TAG_OPEN, TAG_CLOSE
from topbar import show_topbar

apply_style("space.jpg")
show_topbar()

ROOT = Path(__file__).resolve().parent.parent.parent
PRED = ROOT / "data" / "clean" / "nasa_predictions.csv"
CLEAN = ROOT / "data" / "clean" / "nasa_planets_clean.csv"
BLUE = "#4da3ff"
ORANGE = "#ff9f43"

DASH_CSS = """
.dash-title { font-family: 'Orbitron', sans-serif; font-size: 2.4rem; font-weight: 900; margin-top: -1rem; }
.dash-intro { color: #c5d2e0; font-size: 1.05rem; line-height: 1.6; margin-bottom: 1rem; }
.glass {
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(255,255,255,0.15);
    border-radius: 18px;
    padding: 1rem 1.2rem;
    backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px);
    margin-bottom: 0.8rem;
}
.metric-num { font-family: 'Orbitron', sans-serif; font-size: 2rem; font-weight: 700; color: #ffffff; }
.metric-num.orange { color: #ff9f43; }
.metric-label { color: #e8eef8; font-size: 0.95rem; font-weight: 600; }
.metric-help { color: #9fb3c8; font-size: 0.82rem; margin-top: 0.3rem; line-height: 1.4; }
.chart-note { color: #9fb3c8; font-size: 0.9rem; line-height: 1.5; margin-top: -0.4rem; margin-bottom: 1rem; }
.need-name { color: #ff9f43; font-weight: 700; }
"""
st.markdown(TAG_OPEN + DASH_CSS + TAG_CLOSE, unsafe_allow_html=True)

# Plain-language names for the 6 needs (what can block life)
NEED_LABELS = {
    "liquid": "No liquid (too hot or too cold)",
    "energy": "Not enough energy",
    "building_blocks": "Missing building blocks",
    "self_copying": "Molecules can't copy themselves",
    "container": "No container (cells can't form)",
    "stability": "Planet not stable long enough",
}

NEEDS_EXPLAINED = [
    ("1. Liquid",
     "Life needs a liquid where chemicals can float, meet and react. On Earth that is water. "
     "Evo also allows two other liquids: ammonia and methane, which stay liquid on much colder worlds. "
     "If a planet is too hot, the liquid boils away. If it is too cold, it freezes solid. "
     "Example: a cup of water lets sugar dissolve and mix; a block of ice does not."),
    ("2. Energy",
     "Chemistry needs a push to happen: starlight, heat from inside the planet, lightning, or hot vents "
     "on the sea floor. Example: a battery powering a toy. No battery, nothing moves."),
    ("3. Building blocks",
     "The raw ingredients of life: carbon, nitrogen and phosphorus. Every living thing on Earth is made of them. "
     "Example: you can't bake bread without flour."),
    ("4. Self-copying",
     "Some molecules must be able to make copies of themselves. This is the first step toward reproduction. "
     "Example: a photocopier copying a page, and each copy can be copied again."),
    ("5. Container",
     "Life needs a tiny 'bag' (a membrane) that keeps its chemicals together and separate from the outside. "
     "This bag is what makes a cell. Too much salt, or the wrong acidity, stops these bags from forming. "
     "Example: soap bubbles, which hold air inside a thin skin."),
    ("6. Stability",
     "All of this takes a very long time (hundreds of millions of years on Earth). The star must not die too soon "
     "or blast the planet with violent flares, and the planet must not be smashed by too many asteroids. "
     "Example: a seed needs a calm season to grow, not a storm every day."),
]

STAGES_EXPLAINED = [
    ("0. No life", "At least one basic need is missing, so nothing can start."),
    ("1. Chemistry only", "Interesting chemicals form, but nothing can copy itself yet. Not alive."),
    ("2. Self-copying molecules", "Some molecules can make copies of themselves. The first spark, still not a cell."),
    ("3. Contained cells", "Those molecules get wrapped inside tiny bags (cells). This looks like the earliest life."),
    ("4. Evolving life", "Cells copy themselves, change a little each time, and the best ones survive. "
                         "This is real life that can evolve, like early Earth. Evo's definition: something that moves, "
                         "reproduces and evolves."),
]


def star_type(t):
    if pd.isna(t):
        return "Unknown"
    if t < 3900:
        return "M (red dwarf)"
    if t < 5300:
        return "K (orange)"
    if t < 6000:
        return "G (like the Sun)"
    return "F or hotter"


def to_yes_no(v):
    text = str(v).strip().lower()
    return text in ("true", "1", "1.0", "yes", "reliable")


def need_label(v):
    if pd.isna(v):
        return "Unknown"
    parts = [p.strip() for p in str(v).split(",")]
    return " + ".join(NEED_LABELS.get(p, p) for p in parts)


@st.cache_data
def load():
    df = pd.read_csv(PRED)
    if "st_teff" not in df.columns and CLEAN.exists():
        clean = pd.read_csv(CLEAN, usecols=["pl_name", "st_teff"]).drop_duplicates("pl_name")
        df = df.merge(clean, on="pl_name", how="left")
    df["star_type"] = df["st_teff"].apply(star_type) if "st_teff" in df.columns else "Unknown"
    if "reliable" in df.columns:
        df["reliable"] = df["reliable"].apply(to_yes_no)
    return df


if not PRED.exists():
    st.error("File not found: data/clean/nasa_predictions.csv. Run notebook 8 first.")
    st.stop()

df = load()
prob_cols = [c for c in df.columns if c.startswith("prob_")]
evolving_col = next((c for c in prob_cols if "evolv" in c.lower()), None)

# ---------- title + intro ----------
st.markdown('<div class="dash-title">EVO DASHBOARD</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="dash-intro">This page shows what Evo found when it checked <b>every real planet discovered so far</b> '
    "(from NASA's official list of planets outside our solar system, called exoplanets). "
    "For each planet, Evo asks one question: <b>could life get started here, and how far could it go?</b></div>",
    unsafe_allow_html=True,
)

with st.expander("📖 Start here: how to read this page (2 minutes)", expanded=True):
    st.markdown(
        """
**What did Evo do?**
Telescopes can measure a planet's size, weight, distance from its star and temperature.
They **cannot** see things like oceans, chemistry or volcanoes. So Evo makes **500 guesses** for each planet,
each one a different realistic version of the parts we can't see. Then it checks every guess against
the scientific rules for life. This "try many guesses and count the results" method is called a **Monte Carlo simulation**.

*Example:* if life could start in 50 of the 500 guesses, Evo says life is possible 10% of the time on that planet.

**What is the plausibility score?**
A number from **0 to 100** that says how strongly science supports life on that planet.
For comparison, **early Earth scores 70**. Real planets score much lower, usually because they are too hot.

**What does "reliable" mean?**
Evo learned from 11,150 made-up practice planets. Some real planets are very different from anything it practised on
(for example, giant planets much bigger than Jupiter). For those, Evo's answer is a guess outside its experience,
so we mark them **not reliable**. Tick the box to hide them.

**What are the star types?**
Stars come in different colours and sizes. **M** = small, cool red dwarfs (the most common).
**K** = orange stars, a bit smaller than the Sun. **G** = stars like our Sun. **F or hotter** = bigger, hotter stars that burn out faster.
"""
    )

c_needs, c_stages = st.columns(2)
with c_needs:
    with st.expander("🧪 The 6 things life needs (what can hold it back)"):
        st.markdown("Evo checks these 6 needs in order. **If even one is missing, life stops there.** "
                    "The weakest need decides the result, like the weakest link in a chain.")
        for name, text in NEEDS_EXPLAINED:
            st.markdown(f'<span class="need-name">{name}</span>: {text}', unsafe_allow_html=True)
with c_stages:
    with st.expander("🪜 The 5 life stages (how far life gets)"):
        st.markdown("Evo places each planet on a ladder. Each step needs the one before it.")
        for name, text in STAGES_EXPLAINED:
            st.markdown(f'<span class="need-name">{name}</span>: {text}', unsafe_allow_html=True)

# ---------- filters ----------
st.markdown("### Choose which planets to look at")
f1, f2 = st.columns([2, 1], vertical_alignment="bottom")
with f1:
    types = sorted(df["star_type"].unique())
    chosen = st.multiselect(
        "Star type", types, default=types,
        help="The kind of star the planet circles. M = small red dwarf, K = orange star, "
             "G = like our Sun, F or hotter = big hot star. Remove a type to hide those planets.",
    )
with f2:
    only_reliable = st.checkbox(
        "Only reliable planets", value=True,
        help="Hides planets that are very different from anything Evo practised on, "
             "so their results are less trustworthy.",
    )

view = df[df["star_type"].isin(chosen)]
if only_reliable and "reliable" in view.columns:
    view = view[view["reliable"]]

if view.empty:
    st.warning("No planets match these filters. Try adding star types or unticking 'Only reliable planets'.")
    st.stop()

# ---------- 4 numbers ----------
any_life = (view[[c for c in prob_cols if c != prob_cols[0]]].sum(axis=1) > 0).sum() if len(prob_cols) > 1 else 0
evolving = (view[evolving_col] > 0).sum() if evolving_col else 0
best = view["avg_plausibility"].max() if "avg_plausibility" in view.columns else 0

st.markdown("### Key numbers")
m = st.columns(4)
cards = [
    (f"{len(view):,}", "planets shown", "",
     "Real planets that match your filters above."),
    (f"{any_life:,}", "with any step toward life", "",
     "Planets where at least 1 of the 500 guesses reached stage 1 or higher (chemistry or more)."),
    (f"{evolving:,}", "with a chance of evolving life", "orange",
     "Planets where at least 1 guess reached stage 4: real life that can evolve, like early Earth."),
    (f"{best:.1f}", "best plausibility score", "",
     "The highest score here, out of 100. Early Earth scores 70 for comparison."),
]
for col, (num, label, cls, helptext) in zip(m, cards):
    col.markdown(
        f'<div class="glass"><div class="metric-num {cls}">{num}</div>'
        f'<div class="metric-label">{label}</div>'
        f'<div class="metric-help">{helptext}</div></div>',
        unsafe_allow_html=True,
    )


def style_fig(fig):
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="#e8eef8",
        showlegend=False,
        margin=dict(l=10, r=10, t=40, b=10),
        height=360,
    )
    fig.update_xaxes(gridcolor="rgba(255,255,255,0.08)")
    fig.update_yaxes(gridcolor="rgba(255,255,255,0.08)")
    return fig


# ---------- 2 charts ----------
st.markdown("### Charts")
c1, c2 = st.columns(2)
with c1:
    rows = []
    for c in prob_cols[1:]:
        name = c.replace("prob_", "").replace("_", " ").capitalize()
        rows.append({"stage": name, "planets": int((view[c] > 0).sum()), "evolving": c == evolving_col})
    stages = pd.DataFrame(rows)
    fig = px.bar(stages, x="stage", y="planets", title="How far can life get?",
                 color="evolving", color_discrete_map={True: ORANGE, False: BLUE},
                 labels={"stage": "Life stage", "planets": "Number of planets"})
    st.plotly_chart(style_fig(fig), use_container_width=True)
    st.markdown(
        '<div class="chart-note"><b>What this shows:</b> each bar is one step on the life ladder (see "The 5 life stages" above). '
        "It counts the planets where that step happened in at least 1 of the 500 guesses. "
        "The bars get shorter from left to right because each step is harder than the one before. "
        "<b>Blue</b> = early steps. <b>Orange</b> = evolving life, the final and most important step.</div>",
        unsafe_allow_html=True,
    )

with c2:
    if evolving_col:
        by_star = view.groupby("star_type")[evolving_col].apply(lambda s: int((s > 0).sum())).reset_index()
        by_star.columns = ["star_type", "planets"]
        fig = px.bar(by_star, x="star_type", y="planets", title="Evolving life, by star type",
                     color_discrete_sequence=[ORANGE],
                     labels={"star_type": "Star type", "planets": "Number of planets"})
        st.plotly_chart(style_fig(fig), use_container_width=True)
        st.markdown(
            '<div class="chart-note"><b>What this shows:</b> the planets with a chance of evolving life, grouped by the kind of star they circle. '
            "Red dwarfs (M) lead mostly because they are the most common stars and their small planets are the easiest for "
            "telescopes to find, not necessarily because they are better for life.</div>",
            unsafe_allow_html=True,
        )

# ---------- top 10 ----------
st.markdown("### Top 10 planets by plausibility")
st.markdown(
    '<div class="chart-note">The 10 real planets where Evo found the strongest scientific support for life. '
    "The last column shows the need that stopped life most often on that planet.</div>",
    unsafe_allow_html=True,
)
show = [c for c in ["pl_name", "hostname", "star_type", "distance_ly", "disc_year",
                    "avg_plausibility", "main_limiting_factor"] if c in view.columns]
top = view.sort_values("avg_plausibility", ascending=False).head(10)[show].copy()
if "main_limiting_factor" in top.columns:
    top["main_limiting_factor"] = top["main_limiting_factor"].apply(need_label)
top = top.rename(columns={
    "pl_name": "Planet", "hostname": "Star it circles", "star_type": "Star type",
    "distance_ly": "Distance (light years)", "disc_year": "Discovered in",
    "avg_plausibility": "Plausibility (0-100)", "main_limiting_factor": "What holds it back",
})
st.dataframe(
    top, hide_index=True, use_container_width=True,
    column_config={
        "Distance (light years)": st.column_config.NumberColumn(
            help="How far away the planet is. 1 light year = the distance light travels in a year, about 9.5 trillion km."),
        "Plausibility (0-100)": st.column_config.NumberColumn(
            format="%.1f", help="How strongly science supports life here. Early Earth = 70."),
        "What holds it back": st.column_config.TextColumn(
            help="The missing need that stopped life most often in the 500 guesses."),
    },
)
st.markdown(
    """
<div class="chart-note"><b>What "What holds it back" means:</b><br>
• <b>No liquid (too hot or too cold)</b>: the planet is too hot (its liquid boils away) or too cold (it freezes), so chemicals have nothing to mix in. This is the most common problem: most known planets orbit very close to their star and are far too hot.<br>
• <b>No container (cells can't form)</b>: there is liquid, but it is too salty or too acidic for the tiny bubble-like skins that hold a cell together. Without them, no cell can form.<br>
• <b>Not enough energy</b>: nothing powers the chemistry (no starlight, heat, lightning or vents).<br>
• <b>Missing building blocks</b>: not enough carbon, nitrogen or phosphorus, the ingredients every living thing is made of.<br>
• <b>Molecules can't copy themselves</b>: the chemistry exists, but nothing can make copies, so reproduction can never start.<br>
• <b>Planet not stable long enough</b>: the star dies too soon, flares too violently, or asteroids hit too often for life to have time.<br>
"A + B" means two needs failed equally often.</div>
""",
    unsafe_allow_html=True,
)