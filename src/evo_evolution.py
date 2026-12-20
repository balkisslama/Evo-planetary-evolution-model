"""
Evo Phase 2: the evolution engine (plan section P, steps 72 to 74).

What it does, in plain words
----------------------------
Phase 1 (evo_rules.py) answers: "can life START on this planet?"
Phase 2 (this file) answers: "if life starts, how far can it get, and how fast?"

It moves through time in steps of 50 million years. At every step:
  1. The planet changes a little: the star gets brighter, asteroid hits get rarer,
     oxygen builds up once life learns to make it, and so on.
  2. Each milestone (first cells, oxygen-making life, complex cells, many-celled life,
     moving animals, life on land) gets a CHANCE to happen, but only if the
     conditions it needs are there. Example: moving animals need oxygen in the air.
  3. Like rolling dice, the same planet can give different stories. So we replay the
     planet's story many times (a "Monte Carlo" simulation: replay something many
     times with chance in it, then count how often each thing happens).

Earth is the calibration: early Earth, replayed many times, should reach each
milestone at roughly the time it really happened (see EARTH_HISTORY and the
sources in docs/evolution_rules.md).

Honest labels
-------------
Every rule has an evidence level: Strong (measured on Earth), Medium (good evidence
but debated), Weak (reasonable guess), Speculation (nobody knows, e.g. life in
ammonia). The app must show these labels.

Main functions
--------------
default_conditions(planet)          -> the Phase 2 conditions with sensible defaults
evolve(planet, result, years_myr)   -> everything the app needs (milestones, chances, timeline)
earth_check(runs)                   -> table: Evo's Earth vs the real Earth (plan step 75)
build_dataset(planets, years_myr)   -> the time-series dataset (plan step 73)
"""
import hashlib
import json
import math

import numpy as np
import pandas as pd

STEP_MYR = 50          # one row = 50 million years (plan step 73)
SUB_STEPS = 3          # each milestone = 3 smaller lucky steps (see MILESTONES)
MAX_MYR = 20000        # we never simulate more than 20 billion years
EARTH_START_GA = 3.94  # early Earth in Phase 1 = star age 0.6 billion years = 3.94 billion years ago

# ---------------------------------------------------------------------------
# 1. Sources (each rule points to one of these keys). Full list: docs/evolution_rules.md
# ---------------------------------------------------------------------------
SOURCES = {
    "allwood2006": ("Allwood et al. 2006, Nature: 3.43-billion-year-old stromatolite reef",
                    "https://doi.org/10.1038/nature04764"),
    "planavsky2014ng": ("Planavsky et al. 2014, Nature Geoscience: oxygen-making photosynthesis "
                        "about 0.5 billion years before the Great Oxidation Event",
                        "https://reinhard.gatech.edu/uploads/5/4/1/0/54106417/planavsky_natgeo_2014.pdf"),
    "lyons2014": ("Lyons, Reinhard & Planavsky 2014, Nature: the rise of oxygen in Earth's early "
                  "ocean and atmosphere", "https://doi.org/10.1038/nature13068"),
    "planavsky2014sci": ("Planavsky et al. 2014, Science: low oxygen (under 0.1% of today) for most "
                         "of the 'boring billion' delayed animals",
                         "https://reinhard.gatech.edu/uploads/5/4/1/0/54106417/planavsky_reinhard_science_2014.pdf"),
    "javaux2001": ("Javaux, Knoll & Walter 2001, Nature: complex cells (eukaryotes) about 1.5 "
                   "billion years ago", "https://www.nature.com/articles/35083562"),
    "gibson2018": ("Gibson et al. 2018, Geology: Bangiomorpha, a many-celled red alga, dated "
                   "to 1.05 billion years ago", "https://authors.library.caltech.edu/83811"),
    "och2012": ("Och & Shields-Zhou 2012, Earth-Science Reviews: the Neoproterozoic Oxygenation "
                "Event (second big oxygen rise)", "https://ui.adsabs.harvard.edu/abs/2012ESRv..110...26O/abstract"),
    "bobrovskiy2018": ("Bobrovskiy et al. 2018, Science: Dickinsonia, 558 million years ago, "
                       "is an animal", "https://science.anu.edu.au/news-events/news/fat-558-million-years-ago-reveals-earliest-known-animal"),
    "mills2014": ("Mills et al. 2014, PNAS: oxygen needs of the first animals (sponges)",
                  "https://pmc.ncbi.nlm.nih.gov/articles/PMC3964089"),
    "sperling2013": ("Sperling et al. 2013, PNAS: hunters (carnivores) need more oxygen",
                     "https://pmc.ncbi.nlm.nih.gov/articles/PMC3746845"),
    "wellman2003": ("Wellman, Osterloff & Mohiuddin 2003, Nature: fragments of the earliest land "
                    "plants (about 475 million years ago)", "https://www.nature.com/articles/nature01884"),
    "segura2003": ("Segura et al. 2003, Astrobiology: ozone layers and UV on Earth-like planets "
                   "around other stars", "https://vpl.uw.edu/publication/ozone-concentrations-and-ultraviolet-fluxes-on-earth-like-planets-around-other-stars-astrobiology-2004/"),
    "catling2005": ("Catling et al. 2005, Astrobiology: why complex life needs oxygen",
                    "https://scilit.com/publications/c07ffa637132725776cc127d422d7196"),
    "mills2025": ("Mills, Macdonald, Frank & Wright 2025, Science Advances: milestones wait for the "
                  "planet's conditions, not only for luck", "https://arxiv.org/abs/2408.10293"),
    "lehmer2018": ("Lehmer et al. 2018, ApJ: oxygen-making photosynthesis is less productive "
                   "around cool red (M dwarf) stars", "https://ui.adsabs.harvard.edu/abs/2018ApJ...859..171L"),
    "reinhard2017": ("Reinhard et al. 2017, Nature: phosphorus limited life for billions of years",
                     "https://reinhard.gatech.edu/uploads/5/4/1/0/54106417/reinhard_nature_2017.pdf"),
    "anbar2002": ("Anbar & Knoll 2002, Science: molybdenum and nitrogen in the Proterozoic ocean",
                  "https://www.whoi.edu/cms/files/AnbarKnoll_Science2002_34663.pdf"),
    "hoffman1998": ("Hoffman et al. 1998, Science: a Neoproterozoic Snowball Earth",
                    "https://zh.mindat.org/reference.php?id=2501028"),
    "laskar1993": ("Laskar, Joutel & Robutel 1993, Nature: the Moon keeps Earth's tilt stable",
                   "https://dx.doi.org/10.1038%2F361615a0"),
    "meyers2018": ("Meyers & Malinverno 2018, PNAS: an 18.7-hour day 1.4 billion years ago",
                   "https://pmc.ncbi.nlm.nih.gov/articles/PMC6016783"),
    "raup1982": ("Raup & Sepkoski 1982, Science: the big mass extinctions in the fossil record",
                 "https://ui.adsabs.harvard.edu/abs/1982Sci...215.1501R/abstract"),
    "gough1981": ("Gough 1981, Solar Physics: the Sun gets brighter over time",
                  "https://www.doi.org/10.1007/BF00151270"),
    "caldeira1992": ("Caldeira & Kasting 1992, Nature: the life span of the biosphere",
                     "https://www.nature.com/articles/360721a0"),
    "halevy2017": ("Halevy & Bachan 2017, Science: the history of seawater pH",
                   "https://ui.adsabs.harvard.edu/abs/2017Sci...355.1069H"),
    "evo": ("Evo's own simplifying choice (no paper): a guess, shown so you can judge it", ""),
}

# ---------------------------------------------------------------------------
# 2. Earth's real history (plan step 71). Ga = billion years ago.
#    earth_myr = million years after Evo's early-Earth snapshot (3.94 billion years ago).
# ---------------------------------------------------------------------------
EARTH_HISTORY = [
    # key, event, Ga, evidence, source
    ("first_cells", "First living cells (fossil microbe mats called stromatolites)", 3.50, "Strong", "allwood2006"),
    ("photosynthesis", "Life starts making oxygen from sunlight and water", 2.95, "Medium", "planavsky2014ng"),
    ("oxygen_rise_1", "Great Oxidation Event: oxygen first stays in the air", 2.40, "Strong", "lyons2014"),
    ("complex_cells", "Complex cells (cells with a nucleus, like ours)", 1.65, "Medium", "javaux2001"),
    ("multicellular", "Many-celled life (red algae Bangiomorpha)", 1.05, "Strong", "gibson2018"),
    ("oxygen_rise_2", "Second oxygen rise: air gets close to today's oxygen", 0.60, "Medium", "och2012"),
    ("animals", "Moving animals (Dickinsonia)", 0.558, "Strong", "bobrovskiy2018"),
    ("land_life", "Life on land (first land plants)", 0.47, "Strong", "wellman2003"),
]
EARTH_OXYGEN = [  # (Ga, oxygen in "times today's air", source)
    (3.94, 0.00001, "lyons2014"), (2.45, 0.00001, "lyons2014"), (2.35, 0.001, "planavsky2014sci"),
    (0.80, 0.001, "planavsky2014sci"), (0.55, 0.3, "och2012"), (0.40, 1.0, "lyons2014"), (0.0, 1.0, "lyons2014"),
]


def earth_history_table():
    """Earth's real milestones as a table (plan step 71)."""
    rows = []
    for key, event, ga, evidence, src in EARTH_HISTORY:
        rows.append({"key": key, "event": event, "billion_years_ago": ga,
                     "million_years_after_start": round((EARTH_START_GA - ga) * 1000),
                     "evidence": evidence, "source": SOURCES[src][0], "link": SOURCES[src][1]})
    return pd.DataFrame(rows)


# ---------------------------------------------------------------------------
# 3. The milestones and what unlocks them (plan step 72)
#    tau_myr = Earth-calibrated average waiting time once everything it needs is there.
#    Each milestone is made of SUB_STEPS smaller steps (like needing 3 lucky dice rolls in a row
#    instead of 1). That makes the timing less wild, which matches the idea that milestones
#    mostly wait for the right conditions, not only for luck (Mills et al. 2025).
# ---------------------------------------------------------------------------
MILESTONES = [
    {"key": "first_cells", "name": "First living cells", "tau_myr": 420,
     "plain": "Tiny single cells that copy themselves and evolve, like bacteria. "
              "Example: the microbe mats that built Earth's oldest stromatolite rocks.",
     "needs": "Phase 1 says life can start (the higher the plausibility, the faster). Asteroid hits not too frequent.",
     "evidence": "Strong", "source": "allwood2006"},
    {"key": "photosynthesis", "name": "Oxygen-making life", "tau_myr": 520,
     "plain": "Cells that use sunlight to split water and give off oxygen, like today's cyanobacteria "
              "(the green scum on ponds). This is how Earth's air got its oxygen.",
     "needs": "First cells, liquid WATER at the surface (not under ice), enough starlight, phosphorus.",
     "evidence": "Medium", "source": "planavsky2014ng"},
    {"key": "oxygen_rise_1", "name": "First oxygen rise", "tau_myr": None,
     "plain": "Oxygen finally stays in the air. Before that, rocks and volcanic gases 'eat' all the oxygen "
              "(these are called oxygen sinks). Not a creature: a change of the planet caused by life.",
     "needs": "Oxygen-making life, then the oxygen sinks must be used up. More volcanoes = longer wait.",
     "evidence": "Strong", "source": "lyons2014"},
    {"key": "complex_cells", "name": "Complex cells", "tau_myr": 760,
     "plain": "Bigger cells with a nucleus and power stations inside (mitochondria), like the cells "
              "of plants, animals and you. They were born when one cell swallowed another and kept it.",
     "needs": "First cells plus a little oxygen (about 0.1% of today's air) to run the power stations.",
     "evidence": "Medium", "source": "javaux2001"},
    {"key": "multicellular", "name": "Many-celled life", "tau_myr": 600,
     "plain": "Many cells stuck together that share the work, like seaweed. "
              "Example: Bangiomorpha, a red seaweed 1 billion years old.",
     "needs": "Complex cells and a little oxygen.",
     "evidence": "Strong", "source": "gibson2018"},
    {"key": "oxygen_rise_2", "name": "Second oxygen rise", "tau_myr": 420,
     "plain": "Oxygen climbs close to today's level and reaches the deep ocean. Again a change of the "
              "planet, helped by many-celled algae and by moving continents feeding the ocean.",
     "needs": "Many-celled life making oxygen, plate tectonics (moving continents), phosphorus.",
     "evidence": "Medium", "source": "och2012"},
    {"key": "animals", "name": "Moving animals", "tau_myr": 60,
     "plain": "Creatures that move, eat and reproduce, like the first worms and jellyfish-like animals. "
              "Example: Dickinsonia, a flat oval animal 558 million years old.",
     "needs": "Many-celled life plus oxygen of at least 1% to 10% of today's air.",
     "evidence": "Strong", "source": "mills2014"},
    {"key": "land_life", "name": "Life on land", "tau_myr": 150,
     "plain": "Life leaves the liquid and lives on dry ground, like the first moss-like plants.",
     "needs": "Many-celled life, dry land, and an ozone layer (made from oxygen) that blocks harsh UV.",
     "evidence": "Strong", "source": "wellman2003"},
]
KEYS = [m["key"] for m in MILESTONES]
NAMES = {m["key"]: m["name"] for m in MILESTONES}
LIFE_MILESTONES = ["first_cells", "photosynthesis", "complex_cells", "multicellular", "animals", "land_life"]

# The 43 columns of the time series (plan step 73), in the order agreed on 2026-12-08.
COLUMNS = [
    "planet_id", "time_myr", "oxygen_level", "co2_level", "ozone_layer_strength", "ocean_oxygenation",
    "ocean_redox_state", "phosphorus_availability", "nitrogen_availability", "iron_availability",
    "molybdenum_availability", "ocean_salinity", "ocean_ph", "surface_temperature", "climate_stability",
    "glaciation_state", "day_length", "axial_tilt", "seasonality", "plate_tectonics_active",
    "volcanic_activity", "continental_weathering_rate", "land_area_fraction", "continent_configuration",
    "magnetic_field_strength", "star_luminosity", "stellar_uv_flux", "stellar_flare_activity",
    "impact_rate", "large_moon_present", "tidal_strength", "photosynthesis_present",
    "endosymbiosis_occurred", "mutation_rate", "horizontal_gene_transfer_rate", "predation_pressure",
    "competition_level", "mass_extinction_event", "sexual_reproduction_present", "planet_age",
    "star_remaining_lifetime", "biomass_index", "current_milestone",
]

# Phase 2 conditions the user can set on the evolve page (not in Phase 1's 33 columns)
CONDITION_HELP = {
    "plate_tectonics": "Moving continents (yes/no). They recycle carbon and feed the ocean with "
                       "nutrients, and keep the climate steady. Earth: yes.",
    "large_moon": "A big moon (yes/no). It keeps the planet's tilt steady, so the seasons stay calm. Earth: yes.",
    "axial_tilt": "How tilted the planet is, in degrees. It makes seasons. Earth: 23.4.",
    "day_length_hours": "How long one day lasts at the start, in hours. Early Earth: about 10.",
    "oxygen_sinks": "How much the rocks and volcanic gases 'eat' oxygen (low/medium/high). "
                    "More sinks = longer wait for oxygen. Early Earth: high.",
}
EARTH_CONDITIONS = {"plate_tectonics": "yes", "large_moon": "yes", "axial_tilt": 23.4,
                    "day_length_hours": 10.0, "oxygen_sinks": "high"}

# ---------------------------------------------------------------------------
# small helpers
# ---------------------------------------------------------------------------
LEVEL = {"low": 1, "medium": 2, "high": 3}
LEVEL_NAME = {1: "low", 2: "medium", 3: "high"}
WINDOWS = {"water": (240, 375), "ammonia": (190, 240), "methane": (90, 190)}  # same as Phase 1


def fade(x, lo, hi):
    """0 below lo, 1 above hi, a straight line in between."""
    return float(np.clip((x - lo) / (hi - lo), 0.0, 1.0))


def fade_log(x, lo, hi):
    """Like fade, but on a log scale (good for oxygen, which spans 0.00001 to 1).
    Works for one number or a whole array of numbers."""
    x = np.log10(np.maximum(np.asarray(x, dtype=float), 1e-12))
    out = np.clip((x - math.log10(lo)) / (math.log10(hi) - math.log10(lo)), 0.0, 1.0)
    return float(out) if out.ndim == 0 else out


def get(planet, key, default):
    value = planet.get(key, default)
    return default if value is None or (isinstance(value, float) and math.isnan(value)) else value


def star_lifetime_gyr(star_mass):
    """How long a star shines steadily (main sequence): about 10 billion years x mass^-2.5."""
    return 10.0 * max(float(star_mass), 0.08) ** -2.5


def brightness_factor(age_gyr, life_gyr):
    """Stars slowly brighten (Gough 1981): about 0.71 x at birth, 1.0 at the Sun's age today."""
    x = age_gyr / life_gyr
    return 1.0 / (1.0 + 0.4 * (1.0 - x / 0.46))


def planet_seed(planet, conditions):
    """Same planet + same conditions = same story every time (needed for images later)."""
    text = json.dumps({k: str(v) for k, v in sorted({**planet, **conditions}.items())})
    return int(hashlib.md5(text.encode()).hexdigest()[:8], 16)


def default_conditions(planet):
    """Sensible Phase 2 defaults for any planet. The user can change them on the evolve page."""
    mass = float(get(planet, "planet_mass", 1.0))
    radius = float(get(planet, "planet_radius", 1.0))
    rocky = radius <= 1.6
    liquid = get(planet, "liquid_type", "water")
    tect = "yes" if (rocky and 0.5 <= mass <= 5 and liquid == "water"
                     and get(planet, "ocean_under_ice", "no") == "no") else "no"
    sinks = {"high": "high", "medium": "medium", "low": "low"}.get(get(planet, "volcanic_activity", "medium"), "medium")
    is_earth_like = abs(mass - 1) < 0.05 and abs(radius - 1) < 0.05
    return {"plate_tectonics": tect, "large_moon": "yes" if is_earth_like else "no",
            "axial_tilt": 23.4, "day_length_hours": 10.0 if is_earth_like else 24.0, "oxygen_sinks": sinks}


# ---------------------------------------------------------------------------
# 4. The planet's world that does not depend on luck (star, impacts, light)
# ---------------------------------------------------------------------------
def _world(planet, cond, n_steps):
    t = np.arange(n_steps) * STEP_MYR
    age0 = float(get(planet, "star_age", 0.6))
    life = star_lifetime_gyr(get(planet, "star_mass", 1.0))
    age = age0 + t / 1000.0
    b = np.array([brightness_factor(a, life) for a in age]) / brightness_factor(age0, life)
    light0 = float(get(planet, "light_received", 0.72))
    w = {
        "t": t, "age": age, "life": life,
        "lum": float(get(planet, "star_brightness", 0.72)) * b,
        "light": light0 * b,
        "uv": float(get(planet, "star_uv", 5.0)) * (age0 / np.maximum(age, 1e-3)) ** 0.8,
        "impact": np.maximum(1.0, float(get(planet, "impact_rate", 1000)) * np.exp(-t / 100.0)),
    }
    liquid = get(planet, "liquid_type", "water")
    under_ice = get(planet, "ocean_under_ice", "no") == "yes"
    surface_water = liquid == "water" and not under_ice
    tect = cond["plate_tectonics"] == "yes"
    mass = float(get(planet, "planet_mass", 1.0))
    t0 = float(get(planet, "surface_temp", 300))
    co2_0 = float(get(planet, "co2", 1.0))

    # Climate. With plate tectonics and water, CO2 falls as the star brightens, holding the
    # temperature steady (the carbon "thermostat"; calibrated so Earth goes from about 1 bar
    # to 0.0004 bar). When CO2 reaches its floor, the planet heats up (Caldeira & Kasting 1992).
    if surface_water and tect:
        co2 = np.maximum(co2_0 * (1.0 / b) ** 23.8, 0.00015)
        at_floor = co2 <= 0.00015
        b_floor = b[np.argmax(at_floor)] if at_floor.any() else b[-1]
        temp = np.where(at_floor, t0 * (b / b_floor) ** 0.25, t0)
    else:
        co2 = np.full(n_steps, co2_0)
        temp = t0 * b ** 0.25
    w["co2"], w["temp"] = co2, temp

    # Small planets lose their magnetic field and then their air and surface liquid (like Mars).
    field0 = get(planet, "magnetic_field", "yes") == "yes"
    field = np.where((mass < 0.3) & (t >= 500), 0.0, 1.0) if field0 else np.zeros(n_steps)
    w["field"] = field
    w["tect"] = np.where((mass < 0.5) & (t >= 1500), 0, 1) * (1 if tect else 0)

    # When does the liquid stop being liquid? (the "window" for life closes)
    lo, hi = WINDOWS.get(liquid, (240, 375))
    open_ = age < life                                             # star still shining steadily
    reason = np.where(open_, "", "the star ran out of fuel")
    if liquid in WINDOWS and not under_ice:
        hot = temp > hi
        reason = np.where(open_ & hot, f"too hot for liquid {liquid}", reason)
        open_ &= ~hot
    if surface_water:
        steam = w["light"] > 1.1 * max(1.0, light0)               # oceans start to boil away
        reason = np.where(open_ & steam, "the star got too bright and the oceans boil away", reason)
        open_ &= ~steam
    if mass < 0.3 and not under_ice and liquid != "cloud":
        dry = t >= (1000 if field0 else 500)
        reason = np.where(open_ & dry, "the planet was too small to keep its air and liquid", reason)
        open_ &= ~dry
    w["open"], w["reason"] = open_, reason
    return w


# ---------------------------------------------------------------------------
# 5. How strongly each milestone is "unlocked" (0 = impossible now, 1 = Earth-like)
# ---------------------------------------------------------------------------
def _factors(planet, result, cond):
    """Fixed multipliers for this planet (they do not change over time)."""
    liquid = get(planet, "liquid_type", "water")
    under_ice = get(planet, "ocean_under_ice", "no") == "yes"
    stage = int(result.get("stage", 0))
    plaus = max(float(result.get("plausibility", 0)), 5.0)
    f = {"liquid": liquid, "under_ice": under_ice}
    # Phase 1 sets how easily the first cells appear. Early Earth (stage 4, plausibility 70) = 1.
    # Stages 1-3 never reached evolving life in Phase 1: we give them a small chance (Speculation).
    f["start"] = min(plaus / 70.0, 1.2) * {4: 1.0, 3: 0.3, 2: 0.15, 1: 0.05}.get(stage, 0.0)
    # Cold liquids slow every chemical reaction (Speculation).
    f["speed"] = {"water": 1.0, "cloud": 1.0, "ammonia": 1 / 3, "methane": 1 / 10}.get(liquid, 1.0)
    # Oxygen-making photosynthesis splits WATER and needs light.
    p = {"low": 0.5, "medium": 1.0, "high": 1.2}.get(get(planet, "phosphorus_available", "medium"), 1.0)
    f["phos"] = p
    light = float(get(planet, "light_received", 0.72))
    photo = 1.0 if (liquid == "water" and not under_ice) else (0.3 if liquid == "cloud" else 0.0)
    photo *= fade(light, 0.01, 0.1)
    if float(get(planet, "star_temp", 5772)) < 3900:
        photo *= 0.5                                           # red dwarf light (Lehmer 2018)
    if cond["plate_tectonics"] != "yes":
        photo *= 0.7
    f["photo"] = photo * p
    f["oxygen_world"] = liquid == "water" and not under_ice    # oxygen can pile up in the air
    f["noe"] = (1.0 if cond["plate_tectonics"] == "yes" else 0.3) * p
    flares_bad = get(planet, "star_flares", "low") == "high" and get(planet, "magnetic_field", "yes") == "no"
    land = 1.0 - float(get(planet, "liquid_cover", 90)) / 100.0
    f["land"] = 0.0 if (under_ice or liquid == "cloud" or land < 0.02) else 1.0
    f["land"] *= (0.5 if flares_bad else 1.0) * (1.0 if cond["large_moon"] == "yes" else 0.8)
    f["animals"] = 0.8 if get(planet, "tidally_locked", "no") == "yes" else 1.0
    f["sinks_myr"] = {"low": 200, "medium": 350, "high": 550}.get(cond["oxygen_sinks"], 350)
    return f


def _oxygen_now(t, o2_start, t_goe, t_noe):
    """Oxygen (times today's air) at time t, from the times of the two oxygen rises."""
    o2 = np.full_like(t_goe, o2_start, dtype=float)
    o2 = np.where(t >= t_goe, np.maximum(o2, 0.001), o2)                       # Planavsky 2014: about 0.1%
    rise = 0.001 + 0.999 * (1 - np.exp(-(t - t_noe) / 100.0))                  # climbs to today's level
    o2 = np.where(t >= t_noe, np.maximum(o2, rise), o2)
    return o2


# ---------------------------------------------------------------------------
# 6. The simulation (plan step 74): replay the planet many times
# ---------------------------------------------------------------------------
def _simulate(planet, result, cond, n_steps, runs, rng):
    w = _world(planet, cond, n_steps)
    f = _factors(planet, result, cond)
    o2_start = float(get(planet, "oxygen", 0.00001))
    reach = {k: np.full(runs, np.inf) for k in KEYS}
    progress = {k: np.zeros(runs, dtype=int) for k in KEYS}         # sub-steps done so far
    buffer = f["sinks_myr"] * rng.lognormal(0.0, 0.3, runs)           # oxygen sinks, in Myr of production
    extinction = np.zeros((runs, n_steps), dtype=bool)
    dt = STEP_MYR

    for i in range(n_steps):
        t = w["t"][i]
        if not w["open"][i]:
            break
        o2 = _oxygen_now(t, o2_start, reach["oxygen_rise_1"], reach["oxygen_rise_2"])
        ozone = fade_log(o2, 0.001, 0.1)
        done = {k: np.isfinite(reach[k]) for k in KEYS}

        def roll(key, gate, needs):
            """Each replay rolls the dice for this milestone, if what it needs is already there."""
            tau = next(m["tau_myr"] for m in MILESTONES if m["key"] == key) / SUB_STEPS
            chance = 1.0 - np.exp(-dt * np.clip(gate, 0, None) * f["speed"] / tau)
            step_done = needs & ~done[key] & (rng.random(runs) < chance)
            progress[key][step_done] += 1
            reach[key][step_done & (progress[key] >= SUB_STEPS)] = t
        everyone = np.ones(runs, dtype=bool)
        # first cells: slowed by frequent asteroid hits (Phase 1: above 5,000 x today = too unstable)
        roll("first_cells", f["start"] * (1 - fade(w["impact"][i], 1000, 5000)), everyone)
        roll("photosynthesis", f["photo"], done["first_cells"])
        # first oxygen rise: once oxygen-making life has used up the sinks
        if f["oxygen_world"]:
            making = done["photosynthesis"] & ~done["oxygen_rise_1"]
            buffer[making] -= dt
            reach["oxygen_rise_1"][making & (buffer <= 0)] = t
        o2_gate = np.maximum(fade_log(o2, 1e-5, 1e-3), 0.05)
        if not f["oxygen_world"]:
            o2_gate = np.full(runs, 0.05)      # no oxygen chemistry: tiny chance (Speculation)
        roll("complex_cells", o2_gate, done["first_cells"])
        roll("multicellular", np.maximum(o2_gate, 0.1), done["complex_cells"])
        if f["oxygen_world"]:
            roll("oxygen_rise_2", np.full(runs, f["noe"]), done["multicellular"] & done["oxygen_rise_1"])
        animal_gate = np.maximum(fade_log(o2, 0.01, 0.1), 0.02) * f["animals"]
        roll("animals", animal_gate, done["multicellular"])
        land_gate = (ozone if f["oxygen_world"] else np.full(runs, 0.05)) * f["land"]
        roll("land_life", land_gate, done["multicellular"])
        # big mass extinctions once animals exist: about 5 in 540 million years on Earth (Raup & Sepkoski 1982)
        rate = (1 / 108.0) * (1 + math.log10(w["impact"][i]))
        extinction[:, i] = done["animals"] & (rng.random(runs) < 1 - math.exp(-dt * rate))
    return w, f, reach, extinction


def _summary(reach, years, horizon, runs):
    rows = []
    for m in MILESTONES:
        times = reach[m["key"]]
        by_t = times[times <= years]
        ever = times[np.isfinite(times)]
        earth = next((e for e in EARTH_HISTORY if e[0] == m["key"]), None)
        rows.append({
            "key": m["key"], "milestone": m["name"], "what_it_is": m["plain"], "needs": m["needs"],
            "chance_pct": round(100 * len(by_t) / runs, 1),
            "chance_before_star_dies_pct": round(100 * len(ever) / runs, 1),
            "typical_myr": float(np.median(by_t)) if len(by_t) else None,
            "early_myr": float(np.percentile(by_t, 10)) if len(by_t) >= 5 else None,
            "late_myr": float(np.percentile(by_t, 90)) if len(by_t) >= 5 else None,
            "earth_myr": round((EARTH_START_GA - earth[2]) * 1000) if earth else None,
            "evidence": m["evidence"], "source": SOURCES[m["source"]][0], "link": SOURCES[m["source"]][1],
        })
    return pd.DataFrame(rows)


def _typical_run(reach, years, runs):
    """Pick the one replay that is closest to the 'middle' story, to show as the timeline."""
    score = np.zeros(runs)
    for k in KEYS:
        t = np.where(reach[k] <= years, reach[k], years + 2000)
        score += np.abs(t - np.median(t))
    return int(np.argmin(score))


# ---------------------------------------------------------------------------
# 7. The 43-column timeline for one replay (plan step 73)
# ---------------------------------------------------------------------------
def _timeline(planet, result, cond, w, f, reach, extinction, run, years, planet_id, rng):
    n = min(int(years // STEP_MYR) + 1, len(w["t"]))   # stop when the star dies
    t_of = {k: reach[k][run] for k in KEYS}
    o2_start = float(get(planet, "oxygen", 0.00001))
    liquid, under_ice = f["liquid"], f["under_ice"]
    stage = int(result.get("stage", 0))
    tilt = float(cond["axial_tilt"])
    day = float(cond["day_length_hours"])
    moon = cond["large_moon"] == "yes"
    locked = get(planet, "tidally_locked", "no") == "yes"
    land0 = max(0.0, 1.0 - float(get(planet, "liquid_cover", 90)) / 100.0)
    salt0, ph0 = float(get(planet, "salinity", 60)), float(get(planet, "ph", 7.0))
    volc0 = LEVEL.get(get(planet, "volcanic_activity", "medium"), 2)
    flares0 = LEVEL.get(get(planet, "star_flares", "low"), 1)
    red_dwarf = float(get(planet, "star_temp", 5772)) < 3900
    nitrogen = get(planet, "nitrogen_available", "medium")
    phos0 = LEVEL.get(get(planet, "phosphorus_available", "medium"), 2)
    a_au = float(get(planet, "orbit_distance", 1.0))
    m_star = float(get(planet, "star_mass", 1.0))
    biomass, rows = 0.0, []

    for i in range(n):
        t = i * STEP_MYR
        j = i
        has = {k: t >= t_of[k] for k in KEYS}
        alive_world = bool(w["open"][j])
        o2 = float(_oxygen_now(t, o2_start, np.array([t_of["oxygen_rise_1"]]), np.array([t_of["oxygen_rise_2"]]))[0])
        ozone = fade_log(o2, 0.001, 0.1)
        tect = bool(w["tect"][j])
        co2 = float(w["co2"][j])
        # tilt: steady with a big moon, wanders without one (Laskar 1993)
        if not moon and i > 0:
            tilt = float(np.clip(tilt + rng.normal(0, 4), 0, 85))
        if locked:
            day_len = 8766 * math.sqrt(a_au ** 3 / max(m_star, 0.01))   # day = one orbit
        else:
            day_len = day + (0.35 if moon else 0.07) * t / 100.0        # Earth: about 10 h -> 24 h
        land = min(land0 + (0.19 * min(t, 3000) / 3000 if (tect and land0 > 0) else 0.0), 0.6)
        if under_ice or liquid == "cloud":
            land = 0.0
        if under_ice:
            config = "ocean under an ice shell"
        elif liquid == "cloud":
            config = "no ground (gas planet)"
        elif land <= 0.0:
            config = "no land (global ocean)"
        elif not tect:
            config = "one fixed crust"
        elif t < 1000:
            config = "small islands"
        else:
            config = "supercontinent" if ((t - 1000) % 500) < 200 else "spread-out continents"
        volc = max(1, volc0 - int(t // (2500 if tect else 1500)))
        age = float(w["age"][j])
        flare = flares0 if red_dwarf else max(1, flares0 - (1 if age > 1 else 0) - (1 if age > 3 else 0))
        stab = 1.0 * (1.0 if tect else 0.6) * (1.0 if moon else 0.8) * (0.8 if locked else 1.0)
        glac = "none"
        if liquid == "water" and not under_ice:
            if t_of["oxygen_rise_1"] <= t < t_of["oxygen_rise_1"] + 100:
                glac = "big ice age"
            if t_of["oxygen_rise_2"] - 100 <= t < t_of["oxygen_rise_2"]:
                glac = "snowball (frozen over)"
        level = sum(has[k] for k in LIFE_MILESTONES)
        target = [0.0, 0.05, 0.3, 0.4, 0.5, 0.7, 1.0][level] * (0.5 if red_dwarf else 1.0)
        ext = bool(extinction[run, j])
        biomass = biomass + 0.5 * (target - biomass)
        if ext:
            biomass *= 0.5
        if not alive_world:
            biomass *= 0.3
        latest = [NAMES[k] for k in KEYS if has[k] and k in LIFE_MILESTONES]
        if latest:
            now = latest[-1]
        else:
            now = {3: "Contained cells (not evolving yet)", 2: "Self-copying molecules",
                   1: "Chemistry only"}.get(stage, "No life")
        if not alive_world:
            now = f"Window closed: {w['reason'][j] or 'conditions lost'}"
        rows.append({
            "planet_id": planet_id, "time_myr": t,
            "oxygen_level": o2, "co2_level": co2, "ozone_layer_strength": round(ozone, 3),
            "ocean_oxygenation": 1.0 if has["oxygen_rise_2"] else (0.2 if has["oxygen_rise_1"] else 0.0),
            "ocean_redox_state": "oxygenated" if has["oxygen_rise_2"] else
                                 ("oxygen at the surface only" if has["oxygen_rise_1"] else "no oxygen (anoxic)"),
            "phosphorus_availability": LEVEL_NAME[max(1, phos0 - (0 if tect or t < 1000 else 1))],
            "nitrogen_availability": nitrogen,
            "iron_availability": "low" if has["oxygen_rise_1"] else "high",
            "molybdenum_availability": "high" if has["oxygen_rise_2"] else ("medium" if has["oxygen_rise_1"] else "low"),
            "ocean_salinity": round(salt0 - (salt0 - 35) * min(t, 4000) / 4000 if (tect and salt0 > 35) else salt0, 1),
            "ocean_ph": round(min(ph0 + 0.35 * math.log10(max(float(w["co2"][0]), 1e-9) / max(co2, 1e-9)), 9.0), 2),
            "surface_temperature": round(float(w["temp"][j]), 1),
            "climate_stability": round(stab, 2), "glaciation_state": glac,
            "day_length": round(day_len, 1), "axial_tilt": round(tilt, 1),
            "seasonality": "high" if tilt > 40 else ("medium" if tilt > 15 else "low"),
            "plate_tectonics_active": "yes" if tect else "no",
            "volcanic_activity": LEVEL_NAME[volc],
            "continental_weathering_rate": round(land * (1.0 if tect else 0.3) * fade(float(w["temp"][j]), 250, 320), 3),
            "land_area_fraction": round(land, 3), "continent_configuration": config,
            "magnetic_field_strength": float(w["field"][j]),
            "star_luminosity": round(float(w["lum"][j]), 4), "stellar_uv_flux": round(float(w["uv"][j]), 3),
            "stellar_flare_activity": LEVEL_NAME[flare], "impact_rate": round(float(w["impact"][j]), 1),
            "large_moon_present": "yes" if moon else "no",
            "tidal_strength": 0.0 if locked else round((1 + 2 * math.exp(-t / 1000)) if moon else 0.46, 2),
            "photosynthesis_present": "yes" if has["photosynthesis"] else "no",
            "endosymbiosis_occurred": "yes" if has["complex_cells"] else "no",
            "mutation_rate": round(1 + 0.1 * float(w["uv"][j]) * (1 - ozone), 2) if has["first_cells"] else 0.0,
            "horizontal_gene_transfer_rate": ("medium" if has["complex_cells"] else "high") if has["first_cells"] else "none",
            "predation_pressure": round(fade_log(o2, 0.05, 0.5), 2) if has["animals"] else 0.0,
            "competition_level": round(biomass, 3),
            "mass_extinction_event": "yes" if ext else "no",
            "sexual_reproduction_present": "yes" if has["multicellular"] else "no",
            "planet_age": round(age, 3), "star_remaining_lifetime": round(max(w["life"] - age, 0), 2),
            "biomass_index": round(biomass, 3), "current_milestone": now,
        })
    return pd.DataFrame(rows, columns=COLUMNS)


# ---------------------------------------------------------------------------
# 8. The main function the app calls
# ---------------------------------------------------------------------------
def evolve(planet, result, years_myr=4000, conditions=None, runs=300, seed=None, planet_id="my_planet"):
    """
    planet     : dict with the 33 Phase 1 columns (e.g. a saved planet)
    result     : Phase 1 result dict from predict_life (needs "stage" and "plausibility")
    years_myr  : how long to let it evolve, in MILLIONS of years (1 billion = 1000)
    conditions : Phase 2 conditions (see CONDITION_HELP). Missing ones use default_conditions().
    runs       : how many replays (300 is quick and stable enough)
    """
    cond = {**default_conditions(planet), **(conditions or {})}
    stage = int(result.get("stage", 0))
    years = float(np.clip(years_myr, STEP_MYR, MAX_MYR))
    if stage <= 0:
        return {"can_evolve": False, "conditions": cond, "years_myr": years,
                "message": "No life can start on this planet (stage 0), so there is nothing to evolve. "
                           f"The main problem is: {result.get('limiting_factor', 'unknown')}."}

    seed = planet_seed(planet, cond) if seed is None else seed
    rng = np.random.default_rng(seed)
    life = star_lifetime_gyr(get(planet, "star_mass", 1.0))
    left_myr = max((life - float(get(planet, "star_age", 0.6))) * 1000, STEP_MYR)
    horizon = min(left_myr, MAX_MYR)
    n_steps = int(horizon // STEP_MYR) + 1
    w, f, reach, extinction = _simulate(planet, result, cond, n_steps, runs, rng)

    table = _summary(reach, years, horizon, runs)
    run = _typical_run(reach, years, runs)
    timeline = _timeline(planet, result, cond, w, f, reach, extinction, run, years, planet_id, rng)
    closed = np.where(~w["open"])[0]
    window_myr = float(w["t"][closed[0]]) if len(closed) else None
    reached = [NAMES[k] for k in KEYS if reach[k][run] <= years]

    notes = []
    if stage < 4:
        notes.append("Speculation: Phase 1 said this planet stops before evolving life. Evo still gives it a "
                     "small chance to get there with time, scaled by its plausibility score.")
    if f["liquid"] in ("ammonia", "methane"):
        notes.append(f"Speculation: nobody knows how life in liquid {f['liquid']} would evolve. Oxygen-making "
                     "photosynthesis needs water, so oxygen never builds up here. Evo keeps a tiny chance for complex "
                     "life (Catling 2005 argues big creatures need oxygen) and slows everything because the liquid is "
                     "so cold.")
    if f["liquid"] == "cloud":
        notes.append("Speculation: life in cloud droplets has no ground to live on and little chance to build "
                     "an oxygen-rich air. Land life is impossible here.")
    if f["under_ice"]:
        notes.append("Under an ice shell there is no sunlight, so no oxygen-making life and no oxygen rise. "
                     "Life can live on chemical energy from vents, but complex life gets only a tiny chance (Weak).")
    if float(get(planet, "star_temp", 5772)) < 3900:
        notes.append("Red dwarf star: its reddish light makes photosynthesis about half as productive "
                     "(Lehmer et al. 2018). Medium evidence.")
    if window_myr is not None and window_myr <= years:
        notes.append(f"After about {window_myr:,.0f} million years the window for life closes: {w['reason'][closed[0]]}.")

    animals = table.set_index("key").loc["animals"]
    return {
        "can_evolve": True,
        "message": "OK",
        "conditions": cond,
        "years_myr": years,
        "horizon_myr": horizon,
        "runs": runs,
        "seed": seed,
        "milestones": table,                       # one row per milestone (chance, typical time, evidence, link)
        "chance_complex_life_pct": float(animals["chance_before_star_dies_pct"]),
        "chance_complex_life_by_time_pct": float(animals["chance_pct"]),
        "window_closes_myr": window_myr,
        "window_reason": str(w["reason"][closed[0]]) if len(closed) else "",
        "typical_story": reached,                  # milestones reached in the 'middle' replay
        "timeline": timeline,                      # the 43 columns, one row per 50 million years
        "final_state": timeline.iloc[-1].to_dict(),  # used later for the creature traits (plan step 77)
        "notes": notes,
    }


# ---------------------------------------------------------------------------
# 9. Checks and the dataset (plan steps 73 and 75)
# ---------------------------------------------------------------------------
def earth_check(early_earth, earth_result=None, runs=1000, seed=42):
    """Replays early Earth and compares Evo's typical times with the real ones (plan step 75)."""
    earth_result = earth_result or {"stage": 4, "plausibility": 70}
    out = evolve(early_earth, earth_result, years_myr=4000, conditions=EARTH_CONDITIONS, runs=runs, seed=seed)
    table = out["milestones"][["milestone", "earth_myr", "typical_myr", "early_myr", "late_myr", "chance_pct", "evidence"]]
    table = table.copy()
    table["inside_range"] = [(r.early_myr is not None and r.early_myr <= r.earth_myr <= r.late_myr)
                             if r.earth_myr is not None else None for r in table.itertuples()]
    return table, out


def build_dataset(planets, results, years_myr=4000, runs=100, ids=None):
    """
    The time-series dataset (plan step 73): one row per planet per 50 million years, 43 columns.
    planets: list of planet dicts. results: list of Phase 1 result dicts (same order).
    Planets at stage 0 are skipped (nothing evolves there).
    """
    frames = []
    for n, (p, r) in enumerate(zip(planets, results)):
        if int(r.get("stage", 0)) <= 0:
            continue
        pid = ids[n] if ids is not None else f"planet_{n}"
        out = evolve(p, r, years_myr=years_myr, runs=runs, planet_id=pid)
        frames.append(out["timeline"])
    return pd.concat(frames, ignore_index=True) if frames else pd.DataFrame(columns=COLUMNS)
