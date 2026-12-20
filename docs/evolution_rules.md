# Evo Phase 2: how life could evolve (the evolution rules)

## What this file is

Phase 1 of Evo asks: **can life start on a planet?** (see `rules.md`).
This file covers Phase 2: **if life starts, how far can it get, and how fast?**

It explains, in plain words, every rule used by the evolution engine (`src/evo_evolution.py`), where each number comes from, and how sure we are.

**How to read it**

- **Ga** = billion years ago. **Myr** = million years. 1 billion years = 1,000 million years.
- **PAL** = "present atmospheric level": oxygen compared with today's air. 1 = today, 0.01 = 1% of today.
- **Evidence levels:** **Strong** = measured in rocks or fossils, few scientists argue. **Medium** = good evidence, but the exact date or reason is debated. **Weak** = a reasonable guess from a few studies. **Speculation** = nobody knows (for example, life in liquid ammonia). The app shows these labels.
- Links: please click each one once to check it opens (most were checked on 2026-12-20).

---

## Step 1 (plan step 71): Earth's real history

Earth is the only planet where we know life evolved, so it is our "answer key" (calibration). Evo's early-Earth snapshot from Phase 1 is Earth about **3.94 billion years ago** (the Sun was 0.6 billion years old). So in Evo, time 0 = 3.94 Ga.

| Milestone                                                                 | When (Ga)                         | Evo time (Myr after start) | Evidence | Source                                                                                                                                 |
| ------------------------------------------------------------------------- | --------------------------------- | -------------------------- | -------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| First living cells: microbe mats that built layered rocks (stromatolites) | 3.50 (reef at 3.43)               | 440                        | Strong   | [Allwood et al. 2006, Nature](https://doi.org/10.1038/nature04764)                                                                     |
| Life starts making oxygen from sunlight and water                         | about 2.95                        | 990                        | Medium   | [Planavsky et al. 2014, Nature Geoscience](https://reinhard.gatech.edu/uploads/5/4/1/0/54106417/planavsky_natgeo_2014.pdf)             |
| Great Oxidation Event: oxygen first stays in the air                      | about 2.4                         | 1,540                      | Strong   | [Lyons, Reinhard & Planavsky 2014, Nature](https://doi.org/10.1038/nature13068)                                                        |
| Complex cells (cells with a nucleus, like ours)                           | about 1.65 (clear fossils by 1.5) | 2,290                      | Medium   | [Javaux, Knoll & Walter 2001, Nature](https://www.nature.com/articles/35083562)                                                        |
| Many-celled life (red seaweed _Bangiomorpha_)                             | 1.05                              | 2,890                      | Strong   | [Gibson et al. 2018, Geology](https://authors.library.caltech.edu/83811)                                                               |
| Second oxygen rise: air gets close to today's oxygen                      | about 0.8 to 0.54                 | 3,340                      | Medium   | [Och & Shields-Zhou 2012](https://ui.adsabs.harvard.edu/abs/2012ESRv..110...26O/abstract)                                              |
| Moving animals (_Dickinsonia_)                                            | 0.558                             | 3,382                      | Strong   | [Bobrovskiy et al. 2018, Science](https://science.anu.edu.au/news-events/news/fat-558-million-years-ago-reveals-earliest-known-animal) |
| Life on land (first land plants)                                          | about 0.47                        | 3,470                      | Strong   | [Wellman et al. 2003, Nature](https://www.nature.com/articles/nature01884)                                                             |
| Today                                                                     | 0                                 | 3,940                      |          |                                                                                                                                        |

**Oxygen over time** (PAL): about 0.00001 before 2.4 Ga ([Lyons 2014](https://doi.org/10.1038/nature13068)), then about 0.001 (0.1%) for most of the "boring billion" ([Planavsky et al. 2014, Science](https://reinhard.gatech.edu/uploads/5/4/1/0/54106417/planavsky_reinhard_science_2014.pdf)), then close to today's level after the second rise.

**About the Paleobiology Database:** the plan names the [Paleobiology Database](https://paleobiodb.org) for fossil dates. Our session could not reach that website, so the dates above come from the published papers that first described each fossil. You can look any of them up there to double-check.

Saved as `docs/earth_history.csv` by notebook 10.

---

## Step 2 (plan step 72): the milestones and what unlocks them

Life does not climb the ladder on a timer. Each milestone needs the right **conditions** first (a recent study, [Mills et al. 2025, Science Advances](https://arxiv.org/abs/2408.10293), argues Earth's big steps mostly waited for the planet to be ready, especially for oxygen). Once the conditions are there, the milestone still needs some luck and time.

| #   | Milestone          | What it is (plain words)                                                                                | What it needs                                                                                                                                                                                                                                       | Evidence |
| --- | ------------------ | ------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------- |
| 1   | First living cells | Tiny single cells that copy themselves and evolve, like bacteria                                        | Phase 1 says life can start. The higher the plausibility, the faster. Asteroid hits below 5,000 times today                                                                                                                                         | Strong   |
| 2   | Oxygen-making life | Cells that use sunlight to split water and release oxygen, like pond scum (cyanobacteria)               | Liquid **water** at the surface, starlight, phosphorus                                                                                                                                                                                              | Medium   |
| 3   | First oxygen rise  | Oxygen stays in the air once rocks and volcanic gases stop "eating" it all (these are **oxygen sinks**) | Oxygen-making life, then the sinks used up                                                                                                                                                                                                          | Strong   |
| 4   | Complex cells      | Big cells with a nucleus and tiny power stations (mitochondria), born when one cell swallowed another   | A little oxygen, about 0.1% of today                                                                                                                                                                                                                | Medium   |
| 5   | Many-celled life   | Cells stuck together sharing the work, like seaweed                                                     | Complex cells, a little oxygen                                                                                                                                                                                                                      | Strong   |
| 6   | Second oxygen rise | Oxygen climbs close to today's level                                                                    | Many-celled algae, moving continents (plate tectonics), phosphorus                                                                                                                                                                                  | Medium   |
| 7   | Moving animals     | Creatures that move, eat and reproduce, like early worms                                                | Oxygen of 1% to 10% of today ([Mills et al. 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC3964089), [Sperling et al. 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3746845))                                                                      | Strong   |
| 8   | Life on land       | Life on dry ground, like moss                                                                           | Dry land, and an **ozone layer** (a gas layer made from oxygen that blocks harsh UV) ([Segura et al. 2003](https://vpl.uw.edu/publication/ozone-concentrations-and-ultraviolet-fluxes-on-earth-like-planets-around-other-stars-astrobiology-2004/)) | Strong   |

**Other rules that change the chances**

| Rule                                            | Effect in Evo                                                                                                                                                              | Evidence        | Source                                                                                                        |
| ----------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- | ------------------------------------------------------------------------------------------------------------- |
| Red dwarf star (below 3,900 K)                  | Photosynthesis about half as productive                                                                                                                                    | Medium          | [Lehmer et al. 2018](https://ui.adsabs.harvard.edu/abs/2018ApJ...859..171L)                                   |
| Low phosphorus                                  | Photosynthesis and second oxygen rise at half speed                                                                                                                        | Medium          | [Reinhard et al. 2017, Nature](https://reinhard.gatech.edu/uploads/5/4/1/0/54106417/reinhard_nature_2017.pdf) |
| No plate tectonics                              | Photosynthesis x0.7, second oxygen rise x0.3, no carbon "thermostat"                                                                                                       | Weak            | [Caldeira & Kasting 1992](https://www.nature.com/articles/360721a0)                                           |
| No large moon                                   | The tilt wanders, seasons get wild: life on land x0.8                                                                                                                      | Weak            | [Laskar et al. 1993, Nature](https://dx.doi.org/10.1038%2F361615a0)                                           |
| Strong flares and no magnetic field             | Life on land x0.5                                                                                                                                                          | Weak            | Evo's guess                                                                                                   |
| Tidally locked (one side always faces the star) | Animals x0.8                                                                                                                                                               | Weak            | Evo's guess                                                                                                   |
| More oxygen sinks (more volcanoes)              | Longer wait for the first oxygen rise (high = about 550 Myr, like Earth)                                                                                                   | Medium          | [Lyons 2014](https://doi.org/10.1038/nature13068)                                                             |
| Ocean under ice                                 | No sunlight, so no photosynthesis and no oxygen. Complex cells only get a tiny chance                                                                                      | Weak            | [Catling et al. 2005](https://scilit.com/publications/c07ffa637132725776cc127d422d7196)                       |
| Ammonia or methane liquid                       | No oxygen-making photosynthesis (it needs water). Tiny chance for complex life. Everything is 3 times (ammonia) or 10 times (methane) slower because the liquid is so cold | **Speculation** | Evo's guess, based on [Catling 2005](https://scilit.com/publications/c07ffa637132725776cc127d422d7196)        |
| Cloud droplet life (gas giants)                 | No ground, so no land life. Photosynthesis x0.3 and no oxygen build-up                                                                                                     | **Speculation** | Evo's guess                                                                                                   |
| Phase 1 stage 1 to 3 (life did not fully start) | Small chance to reach first cells over time: stage 3 x0.3, stage 2 x0.15, stage 1 x0.05                                                                                    | **Speculation** | Evo's guess                                                                                                   |
| Phase 1 stage 0                                 | **Nothing evolves**                                                                                                                                                        |                 |                                                                                                               |

**When the window for life closes**

- The star runs out of fuel: lifetime is about 10 billion years x (star mass)^-2.5. Example: a star twice the Sun's mass lives about 1.8 billion years.
- Stars get brighter with age ([Gough 1981](https://www.doi.org/10.1007/BF00151270)). For surface water, oceans start to boil away when the planet gets 10% more light than Earth today. For Earth this happens about 1.5 billion years from now (studies give about 1 to 1.5, [Caldeira & Kasting 1992](https://www.nature.com/articles/360721a0)).
- The liquid gets too hot for its window (same windows as Phase 1).
- Planets under 0.3 Earth masses lose their magnetic field and then their air and surface liquid, like Mars.

---

## Step 3 (plan step 73): the time-series dataset

One row = one planet at one moment, every **50 million years**. 43 columns:

| Group          | Columns                                                                                                                                                                                                                   | How Evo fills them                                                                                                                                                                                                       |
| -------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| ID and time    | planet_id, time_myr, planet_age, star_remaining_lifetime                                                                                                                                                                  | Counting                                                                                                                                                                                                                 |
| Air            | oxygen_level, co2_level, ozone_layer_strength                                                                                                                                                                             | Oxygen from the milestones. CO2 falls as the star brightens if there is plate tectonics (Earth: about 1 bar to 0.0004 bar). Ozone grows between 0.1% and 10% of today's oxygen                                           |
| Ocean          | ocean_oxygenation, ocean_redox_state, ocean_salinity, ocean_ph                                                                                                                                                            | Oxygen reaches the deep ocean after the second rise. Salt slowly drops to 35 with continents. pH rises as CO2 falls (Earth: about 7 to 8, [Halevy & Bachan 2017](https://ui.adsabs.harvard.edu/abs/2017Sci...355.1069H)) |
| Nutrients      | phosphorus, nitrogen, iron, molybdenum availability                                                                                                                                                                       | Iron is high in the ocean before oxygen and low after. Molybdenum is the reverse ([Anbar & Knoll 2002](https://www.whoi.edu/cms/files/AnbarKnoll_Science2002_34663.pdf))                                                 |
| Climate        | surface_temperature, climate_stability, glaciation_state                                                                                                                                                                  | Ice ages right after the oxygen rises, like Earth ([Hoffman et al. 1998](https://zh.mindat.org/reference.php?id=2501028))                                                                                                |
| Spin           | day_length, axial_tilt, seasonality, tidal_strength                                                                                                                                                                       | A moon slows the spin: Earth goes from about 10 hours to 24 hours, with 18.7 hours 1.4 billion years ago ([Meyers & Malinverno 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC6016783)). Without a moon the tilt wanders |
| Ground         | plate_tectonics_active, volcanic_activity, continental_weathering_rate, land_area_fraction, continent_configuration, magnetic_field_strength                                                                              | Volcanoes slowly calm down. Continents grow (Earth: 10% to 29% land)                                                                                                                                                     |
| Star and space | star_luminosity, stellar_uv_flux, stellar_flare_activity, impact_rate, large_moon_present                                                                                                                                 | Star brightens, UV and flares fade with age (red dwarfs stay active), asteroid hits drop fast                                                                                                                            |
| Life           | photosynthesis_present, endosymbiosis_occurred, mutation_rate, horizontal_gene_transfer_rate, predation_pressure, competition_level, mass_extinction_event, sexual_reproduction_present, biomass_index, current_milestone | From the milestones. Mass extinctions about 5 per 540 million years once animals exist ([Raup & Sepkoski 1982](https://ui.adsabs.harvard.edu/abs/1982Sci...215.1501R/abstract))                                          |

**Honest note:** mutation_rate, competition_level and biomass_index are simple **indexes** (scores from 0 to 1 or around 1). They show the direction of change, not real measurements.

Saved as `data/clean/evolution_timeseries.csv` (Earth + 500 simulated planets) by notebook 10.

---

## Step 4 (plan step 74): the simulation

1. Every 50 million years, each milestone whose needs are met gets a **chance** to happen. Example: if a milestone's average wait is 600 million years, it has about an 8% chance in each 50-million-year step.
2. Each milestone is made of **3 smaller lucky steps**, like needing three good dice rolls instead of one. This keeps the timing realistic instead of wild.
3. The average waits were **calibrated on Earth**: chosen so that early Earth reaches each milestone at about the real time.
4. Because of chance, we replay each planet **300 times** (a **Monte Carlo simulation**: replay something many times with chance in it, then count what happens). The **chance** of a milestone = the share of replays that reached it. Example: 71% = 213 of 300 replays.
5. The same planet always gives the same replays (a fixed "seed" made from its values), so everyone sees the same result.

---

## Step 5 (plan step 75): does Earth's run match reality?

Yes, roughly. Early Earth replayed 1,000 times over 4 billion years:

| Milestone          | Real Earth (Myr) | Evo typical (Myr) | Evo range (10% to 90% of replays) | Chance by 4 billion years |
| ------------------ | ---------------- | ----------------- | --------------------------------- | ------------------------- |
| First living cells | 440              | 400               | 200 to 800                        | 100%                      |
| Oxygen-making life | 990              | 1,000             | 600 to 1,550                      | 100%                      |
| First oxygen rise  | 1,540            | 1,600             | 1,150 to 2,200                    | 100%                      |
| Complex cells      | 2,290            | 2,300             | 1,700 to 3,100                    | 98.5%                     |
| Many-celled life   | 2,890            | 2,900             | 2,200 to 3,650                    | 90.5%                     |
| Second oxygen rise | 3,340            | 3,275             | 2,600 to 3,800                    | 75.6%                     |
| Moving animals     | 3,382            | 3,400             | 2,700 to 3,850                    | 71.4%                     |
| Life on land       | 3,470            | 3,450             | 2,750 to 3,865                    | 65.8%                     |

All 8 real dates fall inside Evo's range. Chance of moving animals before the Sun gets too bright: about 98%.

**What this does NOT prove:** the waits were tuned on Earth, so matching Earth is expected. It shows the engine works as designed, not that it predicts other planets correctly. Nobody can check that yet.

---

## Limitations

- One planet (Earth) to learn from: every other planet is an educated guess.
- Speculative paths (ammonia, methane, clouds, under-ice) are clearly labelled and use guesses, not data.
- Several columns are simple indexes, not real measurements.
- Evo predicts **milestones and conditions**, not exact creatures. The creature traits for the images come later (plan step 77).
