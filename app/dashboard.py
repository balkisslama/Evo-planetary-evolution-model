# Evo dashboard: findings on real NASA planets
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
import streamlit as st

ROOT = Path(__file__).resolve().parent.parent
NEEDS = ["liquid", "energy", "building_blocks", "self_copying", "container", "stability"]
STAGES = {
    "Chemistry only": "prob_chemistry_only",
    "Self-copying molecules": "prob_self_copying_molecules",
    "Contained cells": "prob_contained_cells",
    "Evolving life": "prob_evolving_life",
}

def star_type(temp):
    if temp < 3900: return "M (red dwarf)"
    if temp < 5300: return "K (orange)"
    if temp < 6000: return "G (Sun-like)"
    if temp < 7500: return "F (white-yellow)"
    return "Other (hot)"

def root_cause(text):
    failing = str(text).split(", ")
    for need in NEEDS:
        if need in failing:
            return need
    return "unknown"

@st.cache_data
def load_data():
    res = pd.read_csv(ROOT / "data/clean/nasa_predictions.csv")
    stars = pd.read_csv(ROOT / "data/clean/nasa_planets_clean.csv")[["pl_name", "st_teff"]]
    df = res.merge(stars, on="pl_name", how="left")
    df["star_type"] = df["st_teff"].apply(star_type)
    df["root_cause"] = df["main_limiting_factor"].apply(root_cause)
    return df

def bar_chart(labels, values, highlight, title, ylabel, legend):
    colors = ["orange" if l == highlight else "steelblue" for l in labels]
    fig, ax = plt.subplots(figsize=(8, 4))
    bars = ax.bar(labels, values, color=colors)
    ax.bar_label(bars)
    ax.set_title(title)
    ax.set_ylabel(ylabel)
    ax.legend(handles=[Patch(color="steelblue", label=legend[0]),
                       Patch(color="orange", label=legend[1])])
    plt.xticks(rotation=15)
    plt.tight_layout()
    return fig

df = load_data()

# ---- Page ----
st.set_page_config(page_title="Evo: life on real planets", layout="wide")
st.title("🪐 Evo: could life start on real planets?")
st.write(
    "Evo scores real NASA planets on the six needs of life (liquid, energy, "
    "building blocks, self-copying molecules, a container, stability). "
    "Unknown chemistry was simulated 500 times per planet (Monte Carlo), so "
    "results are probabilities, not facts. Early Earth scores 70 out of 100."
)

# ---- Filters (left sidebar) ----
st.sidebar.header("Filters")
types = sorted(df["star_type"].unique())
chosen = st.sidebar.multiselect("Star type", types, default=types)
only_reliable = st.sidebar.checkbox("Only reliable planets", value=True)
st.sidebar.caption("Reliable = similar to the planets the model learned from.")

view = df[df["star_type"].isin(chosen)]
if only_reliable:
    view = view[view["reliable"] == "reliable"]

if view.empty:
    st.warning("No planets match these filters.")
    st.stop()

# ---- Key numbers ----
c1, c2, c3, c4 = st.columns(4)
c1.metric("Planets shown", f"{len(view):,}")
c2.metric("Any chance of evolving life", int((view["prob_evolving_life"] > 0).sum()))
c3.metric("Best plausibility (Earth = 70)", round(view["avg_plausibility"].max(), 1))
c4.metric("Liquid is the root cause", f"{(view['root_cause'] == 'liquid').mean():.0%}")

# ---- Top 10 ----
st.subheader("Top 10 planets by plausibility")
top = view.sort_values("avg_plausibility", ascending=False).head(10)
top = top[["pl_name", "star_type", "distance_ly", "avg_plausibility",
           "prob_evolving_life", "root_cause"]].round(2)
top.columns = ["Planet", "Star type", "Distance (light-years)",
               "Plausibility (0-100)", "Chance of evolving life", "Root cause"]
st.dataframe(top, hide_index=True, use_container_width=True)

# ---- Charts ----
left, right = st.columns(2)
with left:
    counts = [(view[col] > 0).sum() for col in STAGES.values()]
    st.pyplot(bar_chart(list(STAGES), counts, "Evolving life",
                        "Planets with any chance of each life stage",
                        "Number of planets", ["Early life stages", "Evolving life"]))
    st.caption("Each step up the ladder of life is harder to reach.")
with right:
    causes = view["root_cause"].value_counts().reindex(NEEDS, fill_value=0)
    st.pyplot(bar_chart(NEEDS, causes.values, causes.idxmax(),
                        "Root cause: which need fails first?",
                        "Number of planets", ["Other needs", "Most common root cause"]))
    st.caption("When several needs fail together, we count the first one in the chain.")

st.caption("Data: NASA Exoplanet Archive. Rules: docs/rules.md in the GitHub repo.")