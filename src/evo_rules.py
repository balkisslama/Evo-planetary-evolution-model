"""Evo rule engine: turns docs/rules.md into code. Used by notebooks 4, 5 and the app."""

LEVEL = {"low": 0.2, "medium": 0.7, "high": 1.0}

# Temperature range (K) where each liquid can exist. "cloud" = water droplets in a gas giant's air.
LIQUID_WINDOWS = {"water": (273, 373), "ammonia": (195, 240), "methane": (90, 190),
                  "cloud": (273, 373)}
WATER_BASED = ["water", "cloud"]   # liquids that use water chemistry

STAGES = {0: "No life", 1: "Chemistry only", 2: "Self-copying molecules",
          3: "Contained cells", 4: "Evolving life"}
WEIGHT = {"Strong": 1.0, "Medium": 0.8, "Weak": 0.5}
EVIDENCE = {
    "water":   {"liquid": "Strong", "energy": "Strong", "building_blocks": "Strong",
                "self_copying": "Medium", "container": "Medium", "stability": "Medium"},
    "ammonia": {"liquid": "Strong", "energy": "Strong", "building_blocks": "Medium",
                "self_copying": "Weak", "container": "Weak", "stability": "Medium"},
    "methane": {"liquid": "Strong", "energy": "Strong", "building_blocks": "Medium",
                "self_copying": "Weak", "container": "Weak", "stability": "Medium"},
    "cloud":   {"liquid": "Medium", "energy": "Strong", "building_blocks": "Medium",
                "self_copying": "Weak", "container": "Weak", "stability": "Weak"},
}
PASS = 0.5

# Early Earth, about 4 billion years ago (docs/rules.md, Step 3)
EARLY_EARTH = {
    "star_temp": 5800, "star_brightness": 0.72, "star_mass": 1.0, "star_age": 0.6,
    "star_uv": 5, "star_flares": "high",
    "planet_mass": 1.0, "planet_radius": 1.0, "orbit_distance": 1.0,
    "light_received": 0.72, "planet_temp_no_air": 233, "surface_temp": 300,
    "surface_gravity": 1.0, "tidally_locked": "no", "magnetic_field": "yes",
    "liquid_type": "water", "liquid_cover": 90, "wet_dry_cycles": "yes",
    "ocean_under_ice": "no", "salinity": 60, "ph": 7, "surface_pressure": 1,
    "atmosphere_type": "neutral", "co2": 1, "oxygen": 0.00001,
    "volcanic_activity": "high", "hydrothermal_vents": "yes", "lightning": "yes",
    "carbon_available": "high", "nitrogen_available": "medium",
    "phosphorus_available": "medium", "borate_present": "yes", "impact_rate": 1000,
}


def fade(value, low, high, margin):
    """1 inside low-high. Outside, drops gradually to 0 over 'margin'."""
    if low <= value <= high:
        return 1.0
    distance = low - value if value < low else value - high
    return max(0.0, 1 - distance / margin)


def score_requirements(p):
    """p = one planet's values. Returns the 6 requirement scores (0 to 1)."""
    liquid = p["liquid_type"]
    temp = p["surface_temp"]
    under_ice = p["ocean_under_ice"] == "yes"

    # 1. Liquid: the right temperature AND enough of it
    if liquid == "none":
        s_liquid = 0.0
    elif liquid == "water" and under_ice:
        s_liquid = 1.0
    else:
        low, high = LIQUID_WINDOWS[liquid]
        s_liquid = fade(temp, low, high, margin=15)
        if liquid != "cloud":
            # FIX 1: a surface liquid must cover enough of the planet.
            # 10% or more = full score; below that, it fades to 0 at 0% (Evo's choice)
            s_liquid *= fade(p["liquid_cover"], 10, 100, margin=10)

    # 2. Energy
    s_light = min(1.0, p["light_received"] / 0.1)
    s_inside = {"low": 0.2, "medium": 0.5, "high": 0.8}[p["volcanic_activity"]]
    if p["hydrothermal_vents"] == "yes":
        s_inside = max(s_inside, 0.8)
    s_energy = max(s_light, s_inside)
    if p["lightning"] == "yes":
        s_energy = min(1.0, s_energy + 0.1)

    # 3. Building blocks
    blocks = [LEVEL[p["carbon_available"]], LEVEL[p["nitrogen_available"]]]
    if liquid in WATER_BASED:
        blocks.append(LEVEL[p["phosphorus_available"]])
    s_blocks = min(blocks)
    # FIX 3: the air changes how easily building blocks form (Miller 1953)
    if p["atmosphere_type"] == "reducing":
        s_blocks = min(1.0, s_blocks + 0.15)   # hydrogen-rich air: more building blocks
    elif p["atmosphere_type"] == "oxidizing":
        s_blocks *= 0.8                        # free oxygen breaks them down

    # 4. Self-copying molecules
    if liquid == "none":
        s_copy = 0.0
    elif liquid in WATER_BASED:
        s_copy = 1.0 if under_ice else fade(temp, 273, 348, margin=25)
        if p["borate_present"] == "no" and p["wet_dry_cycles"] == "no":
            s_copy *= 0.8
    else:
        s_copy = 1.0

    # 5. Container
    if liquid in WATER_BASED:
        # FIX 2: salt always counts. Fresh rain pools (wet-dry cycles) only
        # raise the limit from 40 to 100, they no longer cancel salt completely
        salt_limit = 100 if (liquid == "water" and p["wet_dry_cycles"] == "yes") else 40
        s_salt = fade(p["salinity"], 0, salt_limit, margin=60)
        s_ph = fade(p["ph"], 6, 9, margin=2)
        s_container = min(s_salt, s_ph)
    elif liquid == "methane":
        s_container = LEVEL[p["nitrogen_available"]]
    elif liquid == "ammonia":
        s_container = 0.5
    else:
        s_container = 0.0

    # 6. Stability
    star_life = 10 * p["star_mass"] ** -2.5
    s_stable = min(1.0, star_life / 4)
    if p["magnetic_field"] == "no":
        s_stable *= 0.7
        if p["star_flares"] == "high":
            s_stable *= 0.7
    if p["impact_rate"] > 5000:
        s_stable *= 0.7
    if liquid == "cloud":
        s_stable *= 0.5   # droplets fall out of the mild layer, life must stay aloft

    scores = {"liquid": s_liquid, "energy": s_energy, "building_blocks": s_blocks,
              "self_copying": s_copy, "container": s_container, "stability": s_stable}
    return {name: round(s, 2) for name, s in scores.items()}


def predict_life(p):
    """Returns the stage, plausibility score and limiting factor for one planet."""
    s = score_requirements(p)
    liquid = p["liquid_type"]

    ladder = [["liquid", "energy", "building_blocks"], ["self_copying"],
              ["container"], ["stability"]]
    stage = 0
    for needs in ladder:
        if all(s[name] >= PASS for name in needs):
            stage += 1
        else:
            break

    lowest = min(s.values())
    limiting = [name for name, score in s.items() if score == lowest]

    if liquid == "none" or stage == 0:
        plausibility = 0
    else:
        weight = min(WEIGHT[EVIDENCE[liquid][name]] for name in limiting)
        plausibility = round(lowest * weight * 100)

    if lowest == 1.0:
        limiting = ["none"]

    return {"stage": stage, "life_form": STAGES[stage], "liquid": liquid,
            "plausibility": plausibility, "limiting_factor": ", ".join(limiting),
            "scores": s}