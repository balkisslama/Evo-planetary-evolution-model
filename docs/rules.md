# Evo science rules

## What this file is

Evo predicts whether life could start and evolve on a planet. This file is the
"rule book" behind every prediction: the studies used, what life needs, the
numbers that decide pass or fail, and how the final answer is calculated.
Anyone can check every rule here against its source link.

## Evo's definition of life

Something that moves, reproduces and evolves. It does not have to look like
life on Earth, use water or eat anything.

## Contents

1. Key studies: the scientific evidence Evo is built on.
2. Requirements for life: the 6 things any life needs.
3. Input columns: the 33 values that describe each planet.
4. Thresholds: the values where each requirement passes or fails.
5. Possible outputs: the 5 stages of life Evo can predict, and in which liquid.
6. Plausibility score: how believable each result is, and what stops it.

## How to read this file

- Every claim has a link to its source.
- Each rule says how strong its evidence is (Strong, Medium or Weak).
- When something is Evo's own choice and not a scientific fact, it says so.

## Step 1: Key studies

### 1. Miller (1953): making life's building blocks from simple gases

- Citation: Miller, S. L. (1953). "A Production of Amino Acids Under Possible Primitive Earth Conditions." Science 117(3046), 528-529. https://doi.org/10.1126/science.117.3046.528
- Background: amino acids are small molecules that link into chains to form proteins, which do most of the work in living cells.
- What they did: sent electric sparks (standing in for lightning) through a sealed flask of simple gases and boiling water, meant to copy the early Earth's air and sea.
- What they found: amino acids formed on their own, without any living thing involved.
- Why it matters for Evo: building blocks. A planet with energy (lightning, UV light) and simple carbon and nitrogen gases can make life's raw materials.

### 2. Ricardo et al. (2004): a mineral that protects a key sugar

- Citation: Ricardo, A., Carrigan, M. A., Olcott, A. N. & Benner, S. A. (2004). "Borate Minerals Stabilize Ribose." Science 303, 196. https://doi.org/10.1126/science.1092464
- Background: ribose is the sugar in the backbone of RNA. RNA is a molecule that can store information (like DNA) and also speed up chemical reactions, so it may have been the first self-copying molecule.
- What they did: built sugars from formaldehyde (a simple molecule also found in space dust), with and without borate minerals (boron-containing minerals such as borax).
- What they found: without borate, ribose broke down into a brown tar. With borate, ribose formed and stayed intact. Summary: https://archive.news.ufl.edu/articles/2004/01/uf-study-suggests-life-on-earth-sprang-from-borax-minerals.html
- Why it matters for Evo: building blocks and stability. A planet's minerals can decide whether fragile ingredients survive long enough to be used.

### 3. Monnard et al. (2002): salty water can stop the first cell walls from forming

- Citation: Monnard, P.-A., Apel, C. L., Kanavarioti, A. & Deamer, D. W. (2002). "Influence of Ionic Inorganic Solutes on Self-Assembly and Polymerization Processes Related to Early Forms of Life." Astrobiology 2(2), 139-152. https://doi.org/10.1089/15311070260192237
- Background: a lipid is an oily, soap-like molecule. A membrane is a thin sheet of lipids that wraps around a cell. A protocell is a tiny lipid bubble that could have been the first container for life's chemistry.
- What they did: tested whether these lipid bubbles form, and whether RNA building blocks join into chains, in water with dissolved salts.
- What they found: the bubbles were broken up by low amounts of magnesium and calcium, and by high amounts of ordinary salt. RNA chain-building was also strongly slowed in salty water. The authors conclude that life "may not have begun in a marine environment".
- Why it matters for Evo: containers and self-copying molecules. Very salty liquids, or liquids rich in magnesium or calcium, lower the score.

### 4. Patel et al. (2015): one chemical recipe for several of life's parts

- Citation: Patel, B. H., Percivalle, C., Ritson, D. J., Duffy, C. D. & Sutherland, J. D. (2015). "Common origins of RNA, protein and lipid precursors in a cyanosulfidic protometabolism." Nature Chemistry 7, 301-307. https://doi.org/10.1038/nchem.2202
- What they did: started from hydrogen cyanide (a simple carbon-nitrogen molecule) and hydrogen sulfide, with UV light as the energy source and copper to help the reactions.
- What they found: the same chemistry made starting materials for RNA, proteins and lipids, so a cell's main parts "could have arisen simultaneously".
- Why it matters for Evo: building blocks and energy. UV light from the star plus simple carbon, nitrogen and sulfur chemistry is a good sign.

### 5. Russell & Hall (1997), Lane & Martin (2012): deep-sea vents as natural batteries

- Citations:
  - Russell, M. J. & Hall, A. J. (1997). "The emergence of life from iron monosulphide bubbles at a submarine hydrothermal redox and pH front." Journal of the Geological Society 154(3), 377-402. https://doi.org/10.1144/gsjgs.154.3.0377
  - Lane, N. & Martin, W. F. (2012). "The Origin of Membrane Bioenergetics." Cell 151, 1406-1416. https://doi.org/10.1016/j.cell.2012.11.050
- Background: a hydrothermal vent is a crack in the sea floor where warm, mineral-rich water flows out. A proton gradient is a difference in acidity on the two sides of a thin wall, which can power chemistry like a battery.
- What they did: these papers are theory, not lab experiments. They propose that life began inside tiny mineral pockets at vents, powered by the acidity difference across the pocket walls.
- What they found: an explanation for why almost all life today still powers itself with this same kind of "battery" across its membranes.
- Why it matters for Evo: energy and containers. A world with liquid on top of reactive rock (so vents are possible) gets a higher score.

### 6. Pasek (2008): where life's phosphorus came from

- Citation: Pasek, M. A. (2008). "Rethinking early Earth phosphorus geochemistry." PNAS 105(3), 853-858. https://doi.org/10.1073/pnas.0708205105
- Background: phosphorus is an element in the backbone of DNA and RNA, and in ATP, the molecule cells use to carry energy. On Earth most of it is locked in minerals that barely dissolve.
- What he argued: early Earth's phosphorus probably came largely in more reactive forms delivered by meteorites, which dissolve and react much more easily.
- Why it matters for Evo: building blocks. Usable phosphorus may limit Earth-like life, and meteorite impacts may help supply it.

### 7. Benner, Ricardo & Carrigan (2004): does life have to use water?

- Citation: Benner, S. A., Ricardo, A. & Carrigan, M. A. (2004). "Is there a common chemical model for life in the universe?" Current Opinion in Chemical Biology 8(6), 672-689. https://doi.org/10.1016/j.cbpa.2004.10.003
- What they did: a review asking what any kind of life, anywhere, would need.
- What they found: defining life as chemistry that can evolve, the strict needs may only be a source of energy and a temperature at which chemical bonds can form and hold. They name non-water liquids at low temperatures as possible homes for life.
- Why it matters for Evo: it supports the "any chemistry" approach. Energy and temperature are checked for every planet, while water-specific rules apply only to water worlds.

### 8. Stevenson, Lunine & Clancy (2015): a possible cell wall for life in liquid methane

- Citation: Stevenson, J., Lunine, J. & Clancy, P. (2015). "Membrane alternatives in worlds without oxygen: Creation of an azotosome." Science Advances 1(1), e1400067. https://doi.org/10.1126/sciadv.1400067
- What they did: computer simulations testing whether small nitrogen-containing molecules could form a membrane in liquid methane at about -179 °C (94 K), the conditions on Saturn's moon Titan.
- What they found: a membrane-like bubble they called an "azotosome", made of acrylonitrile (a molecule found in Titan's atmosphere), looked stable and about as flexible as Earth's cell membranes.
- Why it matters for Evo: containers in non-water liquids, so very cold methane worlds don't automatically score zero. Caution: this is a computer model only, not yet tested in a lab.

### 9. NASA's working definition of life

- Source: NASA Astrobiology, "Forming a Definition for Life." https://astrobiology.nasa.gov/news/forming-a-definition-for-life/
- Definition: "Life is a self-sustaining chemical system capable of Darwinian evolution." (Darwinian evolution means change over generations through copying with small errors and survival of the best fit.)
- Why it matters for Evo: it is close to Evo's own definition (reproduces and evolves) and backs up the "any chemistry" approach.

## Step 2: Requirements for life

Evo checks 6 requirements. Something that moves, reproduces and evolves needs all of them.
If one is missing, life cannot start, however good the others are.
Some apply to every planet, some only to water worlds, because most of the lab evidence
comes from water chemistry.

### 1. A liquid (all planets)

- What it means: a liquid lets molecules move around, meet and react. In a solid they are
  stuck, and in a gas they are too spread out.
- Options: water, ammonia, or liquid methane.
- Evidence: studies 7 (any life needs a medium where chemical bonds can form and hold)
  and 8 (a possible cell wall in liquid methane).
- Clue in our data: the planet's temperature decides which liquid could exist.

### 2. Energy (all planets)

- What it means: moving, copying and building all need energy. It can come from starlight
  (including UV light), lightning, heat from inside the planet, or chemical reactions
  at hydrothermal vents.
- Evidence: studies 1 (sparks), 4 (UV light), 5 (vents as natural batteries)
  and 7 (energy as one of the only strict needs).
- Clue in our data: how much light the planet receives from its star.

### 3. Building blocks (all planets, details depend on the liquid)

- What it means: simple ingredients that can join into bigger, useful molecules.
  On Earth: carbon, nitrogen, and phosphorus.
- Evidence: studies 1 and 4 (amino acids and RNA/lipid ingredients from simple gases),
  6 (phosphorus, possibly delivered by meteorites).
- Water worlds only: usable phosphorus is a possible limiting factor (study 6).

### 4. Something that copies itself (all planets)

- What it means: a molecule that carries information and can make copies of itself, with
  small errors. Those errors are what make evolution possible.
  On Earth, RNA is the main candidate for the first one.
- Evidence: studies 2 (protecting RNA's sugar), 4 (RNA ingredients) and 9 (NASA's
  definition: life must be capable of evolution).

### 5. A container (all planets, type depends on the liquid)

- What it means: a thin wall that keeps the copying molecules together, so a "cell" can
  keep what it makes and compete with others.
- In water: lipid membranes, which salty, magnesium- or calcium-rich water breaks apart (study 3).
- In methane: possibly "azotosomes", a membrane made from nitrogen molecules (study 8,
  computer model only).

### 6. Stability over time (all planets)

- What it means: conditions must stay suitable long enough for fragile molecules to survive
  and for many generations to pass.
- Evidence: study 2 (fragile sugars break down unless minerals protect them) and
  study 9 (evolution needs many generations).
- Clue in our data: the type of star, since it decides how long the planet's conditions stay stable.

## Step 3: Input columns

Every planet in Evo is described by the same 33 values, called input columns.
For each one, this table gives:

- Unit: what it is measured in.
- Range: the lowest and highest values Evo accepts. For columns 1 to 11, which come from NASA,
  this is the real range found in the clean NASA table (notebook 3, docs/column_ranges.csv).
  For the others, NASA has no data, so the range covers what is physically reasonable.
- Early Earth: the value about 4 billion years ago, when life is thought to have started.
  This becomes row 1 of the simulated planets (step 36).

Words used below:

- K (Kelvin): a temperature scale that starts at absolute zero. 273 K = 0 °C, 373 K = 100 °C.
- "x Earth" / "x Sun": compared to today's Earth or Sun. 1 = the same, 2 = double.
- AU: the distance from the Earth to the Sun (about 150 million km).
- Category: a value picked from a short list instead of a number.

Notes on the NASA ranges:

- NASA stores star brightness as a logarithm (a power of 10): -6.089 to 1.724.
  In plain numbers that is 0.0000008 to 53 times the Sun.
- Some extremes are unusual objects, not errors. For example, the coldest "star" (575 K)
  is a brown dwarf, an object too small to be a true star, and the largest "planets"
  (up to 77 Earth radii) are puffed-up, very hot giants.

Many early Earth values are uncertain, because rocks that old are rare.
When scientists disagree, the table gives a range and says so.

### A. The star (energy and time)

| #   | Column          | Unit                        | Range           | Early Earth                             | Source                                                         |
| --- | --------------- | --------------------------- | --------------- | --------------------------------------- | -------------------------------------------------------------- |
| 1   | star_temp       | K                           | 575 to 27,730   | about 5,800 (close to today's 5,772)    | Prša et al. 2016, https://doi.org/10.3847/0004-6256/152/2/41   |
| 2   | star_brightness | x Sun                       | 0.0000008 to 53 | 0.7 to 0.75 (the young Sun was fainter) | Gough 1981, https://doi.org/10.1007/BF00151245                 |
| 3   | star_mass       | x Sun                       | 0.015 to 2.52   | 1                                       | (it is the Sun)                                                |
| 4   | star_age        | billion years               | 0 to 13         | about 0.5 to 0.8 (Sun is 4.57 today)    | Connelly et al. 2012, https://doi.org/10.1126/science.1226919  |
| 5   | star_uv         | x Sun today                 | 0.1 to 100      | several times higher than today         | Claire et al. 2012, https://doi.org/10.1088/0004-637X/757/1/95 |
| 6   | star_flares     | category: low, medium, high | -               | high                                    | Airapetian et al. 2016, https://doi.org/10.1038/ngeo2719       |

### B. The planet

| #   | Column             | Unit          | Range          | Early Earth                                                   | Source                                                          |
| --- | ------------------ | ------------- | -------------- | ------------------------------------------------------------- | --------------------------------------------------------------- |
| 7   | planet_mass        | x Earth       | 0.015 to 8,899 | 1                                                             | -                                                               |
| 8   | planet_radius      | x Earth       | 0.31 to 77.3   | 1                                                             | -                                                               |
| 9   | orbit_distance     | AU            | 0.004 to 7,506 | 1                                                             | -                                                               |
| 10  | light_received     | x Earth today | 0 to 636,352   | 0.7 to 0.75 (same as star_brightness, since distance is 1 AU) | Gough 1981                                                      |
| 11  | planet_temp_no_air | K             | 6 to 7,869     | about 233 (calculated: 255 x 0.7^0.25)                        | formula in notebook 1                                           |
| 12  | surface_temp       | K             | 50 to 2,000    | debated: most studies say between 273 and 350 (liquid water)  | Charnay et al. 2020, https://doi.org/10.1007/s11214-020-00711-9 |
| 13  | surface_gravity    | x Earth       | 0.1 to 10      | 1                                                             | -                                                               |
| 14  | tidally_locked     | yes / no      | -              | no                                                            | -                                                               |
| 15  | magnetic_field     | yes / no      | -              | yes, by 4.2 billion years ago                                 | Tarduno et al. 2015, https://doi.org/10.1126/science.aaa9114    |

### C. The liquid and the surface

| #   | Column           | Unit                                    | Range      | Early Earth                                    | Source                                                        |
| --- | ---------------- | --------------------------------------- | ---------- | ---------------------------------------------- | ------------------------------------------------------------- |
| 16  | liquid_type      | category: water, ammonia, methane, none | -          | water (present 4.4 billion years ago)          | Wilde et al. 2001, https://doi.org/10.1038/35051550           |
| 17  | liquid_cover     | % of surface                            | 0 to 100   | mostly ocean; how much land existed is debated | Korenaga 2021, https://doi.org/10.3390/life11111142           |
| 18  | wet_dry_cycles   | yes / no                                | -          | likely yes (volcanic islands, hot springs)     | Damer & Deamer 2020, https://doi.org/10.1089/ast.2019.2045    |
| 19  | ocean_under_ice  | yes / no                                | -          | no                                             | -                                                             |
| 20  | salinity         | grams of salt per kg of liquid          | 0 to 300   | possibly 1.5 to 2 times today's 35             | Knauth 2005, https://doi.org/10.1016/j.palaeo.2004.10.015     |
| 21  | ph               | 0 (acid) to 14 (alkaline)               | 0 to 14    | about 6.5 to 7.5 (close to neutral)            | Halevy & Bachan 2017, https://doi.org/10.1126/science.aal4151 |
| 22  | surface_pressure | bar (Earth today = 1)                   | 0 to 1,000 | uncertain; under 0.5 by 2.7 billion years ago  | Som et al. 2016, https://doi.org/10.1038/ngeo2713             |

### D. The atmosphere

| #   | Column          | Unit                                   | Range    | Early Earth                                  | Source                                                            |
| --- | --------------- | -------------------------------------- | -------- | -------------------------------------------- | ----------------------------------------------------------------- |
| 23  | atmosphere_type | category: reducing, neutral, oxidizing | -        | close to neutral (mostly CO2 and nitrogen)   | Trail et al. 2011, https://doi.org/10.1038/nature10655            |
| 24  | co2             | bar                                    | 0 to 100 | much higher than today; exact amount debated | Charnay et al. 2020                                               |
| 25  | oxygen          | x Earth today                          | 0 to 2   | almost none: under 0.00001                   | Pavlov & Kasting 2002, https://doi.org/10.1089/153110702753621321 |

### E. Energy from the planet itself

| #   | Column             | Unit                        | Range | Early Earth                              | Source                                                             |
| --- | ------------------ | --------------------------- | ----- | ---------------------------------------- | ------------------------------------------------------------------ |
| 26  | volcanic_activity  | category: low, medium, high | -     | high (the young Earth was hotter inside) | Korenaga 2013, https://doi.org/10.1146/annurev-earth-050212-124208 |
| 27  | hydrothermal_vents | yes / no                    | -     | yes                                      | Martin et al. 2008, https://doi.org/10.1038/nrmicro1991            |
| 28  | lightning          | yes / no                    | -     | yes                                      | Miller 1953 (study 1)                                              |

### F. Chemistry and stability

| #   | Column               | Unit                        | Range       | Early Earth                                                  | Source                                                                    |
| --- | -------------------- | --------------------------- | ----------- | ------------------------------------------------------------ | ------------------------------------------------------------------------- |
| 29  | carbon_available     | category: low, medium, high | -           | high (CO2 in the air, carbon from meteorites)                | Charnay et al. 2020                                                       |
| 30  | nitrogen_available   | category: low, medium, high | -           | medium (nitrogen gas, turned into usable forms by lightning) | Miller 1953 (study 1)                                                     |
| 31  | phosphorus_available | category: low, medium, high | -           | medium (from meteorite minerals)                             | Pasek & Lauretta 2005, https://doi.org/10.1089/ast.2005.5.515             |
| 32  | borate_present       | yes / no                    | -           | possibly                                                     | Ricardo et al. 2004 (study 2)                                             |
| 33  | impact_rate          | x Earth today               | 1 to 10,000 | far higher than today                                        | Bottke & Norman 2017, https://doi.org/10.1146/annurev-earth-063016-020131 |

## Step 4: Thresholds

A threshold is the value where a requirement goes from "possible" to "not possible".
Example: water boils at 373 K at Earth's air pressure, so above that, no liquid water
(at that pressure).
Each threshold has an evidence level:

- Strong: measured many times in labs or nature.
- Medium: shown in a few studies, or depends on conditions.
- Weak: a reasonable guess, scientists still debate it.

### 1. A liquid

| Rule                           | Threshold                                                            | Evidence | Source                                                                               |
| ------------------------------ | -------------------------------------------------------------------- | -------- | ------------------------------------------------------------------------------------ |
| Liquid methane possible        | 90 to 190 K                                                          | Strong   | NIST Chemistry WebBook (methane), https://webbook.nist.gov/cgi/cbook.cgi?ID=C74828   |
| Liquid ammonia possible        | 195 to 240 K at Earth pressure, higher if pressure is higher         | Strong   | NIST Chemistry WebBook (ammonia), https://webbook.nist.gov/cgi/cbook.cgi?ID=C7664417 |
| Liquid water possible          | 273 to 373 K at Earth pressure, up to 647 K under very high pressure | Strong   | NIST Chemistry WebBook (water), https://webbook.nist.gov/cgi/cbook.cgi?ID=C7732185   |
| Hottest known life reproducing | 395 K (122 °C)                                                       | Strong   | Takai et al. 2008, https://doi.org/10.1073/pnas.0712334105                           |
| Coldest known life reproducing | about 258 K (-15 °C), in salty water                                 | Medium   | Mykytczuk et al. 2013, https://doi.org/10.1038/ismej.2013.8                          |

Note: NASA's planet temperature (equilibrium temperature) ignores the greenhouse effect.
Early Earth's was about 255 K, yet it had oceans. So Evo treats these windows as
approximate, not exact.

### 2. Energy

| Rule                                                                     | Threshold                                               | Evidence | Source                                                             |
| ------------------------------------------------------------------------ | ------------------------------------------------------- | -------- | ------------------------------------------------------------------ |
| Light received keeps water stable (not lost to space, not frozen)        | about 0.35 to 1.1 x Earth's light                       | Strong   | Kopparapu et al. 2013, https://doi.org/10.1088/0004-637X/765/2/131 |
| Enough UV light for the chemistry that made RNA building blocks on Earth | Star must give enough UV; many quiet red dwarfs may not | Medium   | Rimmer et al. 2018, https://doi.org/10.1126/sciadv.aar3302         |
| Other energy (vents, internal heat)                                      | Possible without starlight, e.g. ice-covered oceans     | Medium   | Russell et al. 2014, https://doi.org/10.1089/ast.2013.1110         |

### 3. Building blocks

| Rule                                                | Threshold                                        | Evidence | Source                |
| --------------------------------------------------- | ------------------------------------------------ | -------- | --------------------- |
| Carbon and nitrogen gases + energy make amino acids | Needs carbon and nitrogen in the air or water    | Strong   | Miller 1953 (study 1) |
| Phosphorus must be available                        | Needs phosphorus minerals (e.g. from meteorites) | Medium   | Pasek 2008 (study 6)  |

### 4. Self-copying

| Rule                                   | Threshold                                             | Evidence | Source                       |
| -------------------------------------- | ----------------------------------------------------- | -------- | ---------------------------- |
| RNA-like molecules break apart in heat | Above about 373 K they fall apart quickly             | Medium   | Benner et al. 2004 (study 7) |
| Non-water liquids                      | No lab test yet of self-copying in methane or ammonia | Weak     | Benner et al. 2004 (study 7) |

### 5. Container (a wall around the cell)

| Rule                                                      | Threshold                                                          | Evidence | Source                                                         |
| --------------------------------------------------------- | ------------------------------------------------------------------ | -------- | -------------------------------------------------------------- |
| Simple cell walls (fatty acids) fall apart in salty water | Fail at seawater-level salt and with a little magnesium or calcium | Medium   | Monnard et al. 2002, https://doi.org/10.1089/15311070260192237 |
| Cell walls in liquid methane                              | Predicted by computer only, never made in a lab                    | Weak     | Stevenson et al. 2015 (study 8)                                |

### 6. Stability and time

| Rule                           | Threshold                                             | Evidence | Source                                                                                          |
| ------------------------------ | ----------------------------------------------------- | -------- | ----------------------------------------------------------------------------------------------- |
| Time for life to start         | At least about 0.5 to 1 billion years (Earth's case)  | Medium   | Dodd et al. 2017, https://doi.org/10.1038/nature21377                                           |
| Star lifetime                  | Must be longer than that; very hot stars die too soon | Strong   | standard star physics, e.g. NASA star life cycle page, https://science.nasa.gov/universe/stars/ |
| Planet keeps a surface (rocky) | Radius under about 1.6 x Earth                        | Strong   | Rogers 2015, https://doi.org/10.1088/0004-637X/801/1/41                                         |

## Step 5: Possible outputs

For each planet, Evo gives two answers:

1. The highest stage of life the planet could reach (a ladder of 5 stages).
2. Which liquid that life would use: water, ammonia or methane.

A planet can only reach a stage if it passes all the requirements of that stage
AND of every stage below it. Example: a planet with building blocks but no way
to copy them stops at stage 1.

### The 5 stages

| Stage | Name                   | What it means in plain words                                                                                                                                                 | Requirements it needs (from Step 2) |
| ----- | ---------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------- |
| 0     | No life                | Nothing can start: no liquid, no energy, or the planet is unstable.                                                                                                          | Fails liquid, energy or stability   |
| 1     | Chemistry only         | Life's raw materials can form (like in the Miller experiment), but nothing copies itself.                                                                                    | Liquid + energy + building blocks   |
| 2     | Self-copying molecules | Some molecules can make copies of themselves, like RNA did on early Earth. Not alive yet: no wall, no body.                                                                  | Stage 1 + self-copying              |
| 3     | Contained cells        | Self-copying molecules sit inside a wall (a container), forming simple first cells.                                                                                          | Stage 2 + container                 |
| 4     | Evolving life          | Cells copy themselves with small changes, the best ones spread, and they can keep changing for billions of years. This matches Evo's definition: moves, reproduces, evolves. | Stage 3 + stability (enough time)   |

### The liquid label

Each stage from 1 to 4 also says which liquid it happens in:

- Water: the only one we know works, because of life on Earth.
- Ammonia: possible in theory, no lab proof yet.
- Methane: possible in theory (studied for Saturn's moon Titan), no lab proof yet.
  Example output: "Stage 3, contained cells, in water".

### Why stages instead of yes or no

- Life on Earth did not appear in one jump. It went through steps like these,
  over hundreds of millions of years (study 7, Benner et al. 2004).
- A stage tells the reader HOW FAR a planet could go, and which requirement
  stopped it. That missing requirement is called the limiting factor (Step 6).

### What Evo cannot say

- Evo cannot say what the life looks like. Stage 4 means "evolving life is possible",
  not "there are animals".
- Life with a chemistry nobody has studied cannot be predicted. Evo only uses
  chemistry with published evidence, and says so in the app.

## Step 6: Plausibility score and limiting factor

Besides the stage (Step 5), each planet gets a plausibility score from 0 to 100.
It answers: "how believable is this result?"
100 = every requirement is comfortably met and backed by strong evidence.
0 = at least one requirement clearly fails.

### How the score is calculated, in 3 steps

Step A. Score each requirement from 0 to 1.

- 1: the planet's value is well inside the threshold (Step 4).
- 0: the value is outside the threshold.
- Between 0 and 1: the value is close to the edge. The score drops gradually
  instead of jumping, because thresholds are not perfectly sharp in nature.
  Example: water is liquid from 273 to 373 K. A planet at 300 K scores 1.
  A planet at 370 K, just below boiling, scores lower, for example 0.3.

Step B. Keep the weakest requirement.

- Life needs ALL requirements at once (Step 2). A great energy source cannot
  make up for having no liquid. So Evo does not take the average: it takes
  the LOWEST requirement score.
- Example: liquid 1, energy 0.9, building blocks 0.4. Average would be 0.77,
  which hides the problem. Evo keeps 0.4.

Step C. Multiply by how strong the evidence is.

- Each rule has an evidence level (Step 4). Evo turns it into a weight:
  Strong = 1.0, Medium = 0.8, Weak = 0.5.
- The weakest requirement's score is multiplied by the weight of the rule used,
  then by 100.
- Example: building blocks scored 0.4 with Medium evidence:
  0.4 x 0.8 x 100 = 32.
- Why: a result that rests on a guess should look less certain than one that
  rests on many lab experiments. This is also why methane and ammonia life
  will always score lower than water life: their rules are Weak.

### The limiting factor

- The limiting factor is the requirement with the lowest score in Step B.
  It is the reason the planet cannot go higher.
- The app shows it in plain words, for example:
  "Stage 1, chemistry only, in water. Limiting factor: no container
  (too salty for cell walls)."
- If two requirements tie, Evo shows both.

### Worked example: early Earth (row 1)

- Liquid: about 255 K equilibrium temperature, but oceans existed thanks to the
  greenhouse effect (Step 4 note), so 1.
- Energy, building blocks, self-copying, container, stability: all met, so 1 each.
- Weakest = 1. Evidence for water rules is Strong or Medium, so the score is
  1 x 0.8 x 100 = 80 (Medium is the lowest evidence level among Earth's rules).
- Result: Stage 4, evolving life, in water. Score 80.
- Why not 100: even for Earth, scientists still debate parts of how life began.

### Why these weights are a choice

The weights (1.0, 0.8, 0.5) are Evo's own choice, not taken from a study.
They are kept simple on purpose, and the app lets the user see them.

### Update: 3 rules added after testing on simulated planets

Testing on 10,000 simulated planets (notebook 5) showed that some columns had no effect.
These 3 rules fix that:

1. Liquid cover: a surface liquid must cover at least 10% of the planet to score fully.
   Below 10%, the liquid score fades to 0 at 0%. A planet with almost no water left
   cannot support life on its surface. The 10% line is Evo's own choice.
2. Salt with rain pools: wet-dry cycles (rain pools on land) dilute salt, so the salt
   limit rises from 40 to 100, but salt still counts. Very salty water breaks apart
   the simple bubbles that early cells used as containers (Monnard et al. 2002,
   https://doi.org/10.1089/15311070260192237).
3. Type of air: a "reducing" air (rich in hydrogen and methane) adds 0.15 to the
   building blocks score, because the Miller experiment made amino acids in that kind
   of air (Miller 1953, https://doi.org/10.1126/science.117.3046.528).
   An "oxidizing" air (with free oxygen) lowers it by 20%, because oxygen breaks
   these molecules down. The amounts (0.15 and 20%) are Evo's own choices.
