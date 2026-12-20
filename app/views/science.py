# Evo: "Science behind the project" page, written for complete beginners
import streamlit as st
from style import apply_style, TAG_OPEN, TAG_CLOSE
from topbar import show_topbar

apply_style("space.jpg")
show_topbar()

SCIENCE_CSS = """
[data-testid="stExpander"] {
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(255,255,255,0.15);
    border-radius: 16px;
    backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px);
    margin-bottom: 0.8rem;
}
[data-testid="stExpander"] summary p {
    font-family: 'Orbitron', sans-serif;
    font-size: 1.05rem;
    letter-spacing: 0.08rem;
}
.sci-title { font-family: 'Orbitron', sans-serif; font-size: 2.4rem; font-weight: 900; margin-top: -1rem; }
.sci-intro { font-size: 1.1rem; color: #c5d2e0; line-height: 1.7; margin-bottom: 1rem; }
"""
st.markdown(TAG_OPEN + SCIENCE_CSS + TAG_CLOSE, unsafe_allow_html=True)

st.markdown('<div class="sci-title">THE SCIENCE BEHIND EVO</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="sci-intro">No science background needed. Open the chapters in order: '
    "each one explains one idea in plain words, with an example and a link to the "
    "original source. By the end you will know what Evo does, where its data comes "
    "from, how its engine works, and what it can NOT tell you.</div>",
    unsafe_allow_html=True,
)

CHAPTERS = [
    ("1. The big question in one minute", """
**Is there life on other planets?** Nobody knows yet. We have found thousands of planets
around other stars, but we cannot visit them, and we cannot (yet) see life on them.

What we *do* know is how life started **once**: on early Earth, about 4 billion years ago.
Scientists have studied which conditions made that possible: water, energy, the right
chemicals, and enough time.

**Evo's idea:** take those conditions, turn them into clear rules, and check every known
planet against them. The answer is not "yes there is life" or "no there is not". It is:
*"how far could life get on this planet, and what is holding it back?"*

**Example:** a planet that is far too hot has no liquid water, so even the first step of
life (chemistry in a liquid) cannot happen. Evo will say "No life, held back by: liquid".
"""),

    ("2. What do we mean by \"life\"?", """
There is no perfect definition of life. NASA uses a working definition:
**"a self-sustaining chemical system capable of Darwinian evolution"**
([NASA Astrobiology](https://astrobiology.nasa.gov/research/life-detection/about/)).

In plain words, for Evo, something is alive if it can:
- **Move or act** on its own (it is not just a rock),
- **Reproduce** (make copies of itself),
- **Evolve** (the copies change a little over generations, and the best ones win).

**Darwinian evolution** means: copies are never perfect, some changes help survival,
and those spread. Over millions of years, this turns simple cells into complex creatures.

Evo does **not** look only for Earth-like life. It also considers life in other liquids
(like methane or ammonia), life in oceans hidden under ice, and even life floating in
the clouds of giant planets.
"""),

    ("3. What is an exoplanet, and where does our data come from?", """
An **exoplanet** is a planet that orbits a star other than our Sun.
The first one around a Sun-like star was found in 1995. Today more than 5,000 are confirmed.

**How are they found?** Mostly by the **transit method**: when a planet passes in front of
its star, the star gets very slightly darker for a few hours. From how much darker it gets,
we learn the planet's **size**. From how often it happens, we learn its **orbit**.
([NASA: ways to find a planet](https://science.nasa.gov/exoplanets/how-we-find-and-characterize/))

**Our data:** the [NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu/),
a free public database run by Caltech for NASA.
- We downloaded 40,432 rows (one planet can appear several times, once per study).
- We kept one best row per planet (the most complete, most recent and most precise).
- When a value was missing but could be calculated with physics (for example the
  temperature from the star's brightness and the distance), we calculated it and
  flagged it as "calculated".
- Final clean table: **4,954 planets**, 32 columns.

**What NASA can measure:** star temperature, star brightness, star mass, planet size,
planet mass, orbit distance, light received, and the planet's estimated temperature.
**What NASA can NOT measure yet:** almost everything about the surface: oceans,
air, volcanoes, chemistry. That is why Evo has to estimate those (chapter 9).
"""),

    ("4. The 6 needs of life", """
From the scientific literature, we listed 6 things life needs to start. Think of them
as the 6 ingredients of a recipe: if one is missing, there is no cake.

1. **A liquid** - chemistry needs a liquid where molecules can move and meet.
   Water is liquid between 0 and 100 C at Earth pressure. Methane and ammonia are liquid
   at much colder temperatures ([NIST Chemistry WebBook](https://webbook.nist.gov/chemistry/)).
   Life on Earth survives up to about 122 C
   ([Takai et al. 2008](https://doi.org/10.1073/pnas.0712334105)) and down to about -15 C
   ([Mykytczuk et al. 2013](https://doi.org/10.1038/ismej.2013.8)).
2. **Energy** - from starlight, from heat inside the planet (volcanoes, hot vents in the
   ocean), or from lightning. Hot vents are a leading idea for where life began
   ([Russell et al. 2014](https://doi.org/10.1089/ast.2013.1110)).
   Ultraviolet light from the star helps make the first building blocks
   ([Rimmer et al. 2018](https://doi.org/10.1126/sciadv.aar3302)).
3. **Building blocks** - mainly carbon, nitrogen, phosphorus, plus helpers like borate
   ([Benner et al. 2004](https://doi.org/10.1016/j.cbpa.2004.10.003)).
4. **Self-copying molecules** - molecules (like RNA) that can make copies of themselves.
   This needs places that are wet then dry again and again (like tide pools), which
   concentrate the molecules.
5. **A container** - a tiny bubble (a membrane) that keeps the molecules together:
   the first cell. Too much salt prevents these bubbles from forming
   ([Monnard et al. 2002](https://doi.org/10.1089/15311070260192237)).
   In very cold methane, a different kind of bubble may work
   ([Stevenson et al. 2015](https://doi.org/10.1126/sciadv.1400067)).
6. **Stability** - enough calm time: a magnetic field that protects from the star's
   storms, not too many giant impacts, a star that lives long enough.
   On Earth, the first life appears in rocks at least 3.77 billion years old
   ([Dodd et al. 2017](https://doi.org/10.1038/nature21377)).

**Habitable zone:** the band of distances around a star where a planet could keep liquid
water on its surface ([Kopparapu et al. 2013](https://doi.org/10.1088/0004-637X/765/2/131)).
"""),

    ("5. The life ladder: 5 possible results", """
Life did not appear in one jump. Evo uses a **ladder of 5 steps**. A planet climbs as
high as its conditions allow:

| Step | Name | What it means |
|---|---|---|
| 0 | No life | not even the basic chemistry can happen |
| 1 | Chemistry only | the building blocks form, but nothing copies itself |
| 2 | Self-copying molecules | molecules that copy themselves (like early RNA) |
| 3 | Contained cells | those molecules are inside tiny bubbles: the first cells |
| 4 | Evolving life | cells that reproduce and evolve: real life |

Evo also says **which liquid** life would use: water, ammonia, methane, or clouds.
"""),

    ("6. How Evo scores a planet (the rule engine)", """
The **rule engine** is a set of written rules (code) that turns a planet's values into a result.

**Step A: score each need from 0 to 1.**
1 = perfect, 0 = impossible. Between the two, the score fades gently.
*Example:* water is ideal up to about 100 C, then the score drops little by little until it
reaches 0 around 122 C (the hottest known life).

**Step B: the weakest link decides.**
The final result is set by the **lowest** of the 6 scores, like a chain that breaks at its
weakest link. This idea is called
[Liebig's law of the minimum](https://en.wikipedia.org/wiki/Liebig%27s_law_of_the_minimum).
That weakest need is the **limiting factor**: what holds the planet back.

**Step C: how sure is the science?** Each rule gets an evidence weight:
**Strong** (x1.0, well measured), **Medium** (x0.8), **Weak** (x0.5, still a hypothesis,
like life in clouds).

**Plausibility score (0 to 100)** = weakest score x evidence weight x 100.

**Check with early Earth:** with early Earth's conditions, Evo gives *Evolving life*,
score **70** (not 100, because the exact building blocks of early Earth are still debated).
Today's Mars and Venus give *No life*. All rules and sources are listed in `docs/rules.md`.
"""),

    ("7. Why we created 10,000 imaginary planets", """
**The problem:** we only know ONE planet with life (Earth). You cannot learn patterns from
one example.

**The solution:** a **synthetic dataset**, meaning planets created by the computer,
following the rules of physics:
- **Row 1 = early Earth.**
- **4,000 "branches"**: start from early Earth and change it in small steps in one
  direction: hotter, colder, wetter, drier, saltier, more volcanic, different air...
  This shows how life reacts when one thing changes.
- **6,000 random planets** covering the full range of real planets (from tiny to giant,
  from frozen to burning).
- **1,150 extra planets** for the rare results, so every life step has enough examples.
- **Consistency checks**: no ocean of liquid water at 500 C, no rocky giant planets, etc.
  The planet size comes from its mass with a published formula
  ([Chen & Kipping 2017](https://doi.org/10.3847/1538-4357/834/1/17)).

Then the rule engine scored all **11,150** planets.
"""),

    ("8. The machine learning model", """
**Machine learning** = the computer learns patterns from examples, instead of us writing
every rule by hand.

**Training** = showing it the 11,150 imaginary planets AND their answer (the life step).
It is like learning from a book of solved exercises.

We used a **random forest**: 200 "decision trees", each one a series of yes/no questions
(*"Is the surface warmer than 120 C? Is there liquid?"*). Each tree votes, and the
majority wins ([scikit-learn guide](https://scikit-learn.org/stable/modules/ensemble.html#random-forests)).

**Test:** we hid 20% of the planets during training, then asked the model.
It found the right life step **97% of the time**. When it was wrong, it was mostly
cautious (it said "No life" when the answer was a low step).

**Why use a model if we have rules?** It is very fast, so we can test thousands of
"what if" versions of each real planet (chapter 9).
"""),

    ("9. Applying Evo to real NASA planets (Monte Carlo)", """
Evo needs **33 values** per planet. NASA gives about **9**. The other **24** (oceans, air,
volcanoes, chemistry...) are unknown.

**Monte Carlo** = when you don't know a value, you try many random guesses and look at
the results as a whole. Like rolling a dice 500 times to know how often a 6 comes out.

For every real planet:
1. We keep the 9 known NASA values.
2. We create **500 versions** of it, each with random but realistic values for the 24 unknowns.
3. The model predicts a life step for each version.
4. Result: **probabilities**. Example: "in 12 of 500 versions (2.4%), evolving life was possible".

**Reliability flag:** a planet is marked **not reliable** if it is very different from
anything in our 11,150 imaginary planets (for example a giant much bigger than any we
created). Then the model is guessing outside what it learned. Result: **4,018 reliable**,
927 not reliable.
"""),

    ("10. What we found", """
- **No known planet looks like early Earth yet.** The best reliable planet,
  HD 95735 c, scores **15.6** out of 100. Early Earth scores 70.
- **The best candidates are nearby, cool planets around small red stars**
  (HD 95735 c, GJ 1151 c, GJ 667 C g, Wolf 1061 d), 14 to 27 light-years away.
- **Liquid is the main problem:** for **97%** of planets, the chain breaks first at
  "liquid". Most known planets are much too hot, mostly because the transit method finds
  planets that are close to their star more easily.
- **Each step up the ladder is harder:** 1,161 reliable planets could at least do
  chemistry, but only **87** have any chance of evolving life.
"""),

    ("11. Limitations: what Evo can NOT tell you", """
Please read this before trusting any number:
- **We only know one example of life.** All rules come from Earth. Life elsewhere could
  follow rules we cannot imagine. Evo can't predict a chemistry nobody has discovered.
- **24 of 33 values are guesses** for every real planet. A planet's score can change a lot
  once telescopes like [JWST](https://science.nasa.gov/mission/webb/) measure its air.
- **The thresholds come from studies, some of them debated.** That is why each rule has an
  evidence level (Strong, Medium, Weak).
- **The model learned from imaginary planets,** not from real living planets (we have none).
  It copies the rule engine; it cannot be "more right" than the rules.
- **Detection bias:** the planets we know are mostly the easiest ones to find (big, hot,
  close to their star). They are not a fair sample of all planets.
- **Many NASA values are calculated, not measured** (for example 84% of rocky planet masses).
- **Creature images are artistic impressions,** not scientific predictions of what aliens look like.

**In short:** Evo is a tool to explore ideas and compare planets with published science.
Its results are **estimates, not discoveries**.
"""),

    ("12. All sources", """
- NASA Exoplanet Archive: https://exoplanetarchive.ipac.caltech.edu/
- NASA definition of life: https://astrobiology.nasa.gov/research/life-detection/about/
- Benner et al. 2004, common chemistry of life: https://doi.org/10.1016/j.cbpa.2004.10.003
- Takai et al. 2008, life at 122 C: https://doi.org/10.1073/pnas.0712334105
- Mykytczuk et al. 2013, life at -15 C: https://doi.org/10.1038/ismej.2013.8
- Kopparapu et al. 2013, habitable zones: https://doi.org/10.1088/0004-637X/765/2/131
- Russell et al. 2014, hot vents and the origin of life: https://doi.org/10.1089/ast.2013.1110
- Stevenson et al. 2015, cells in methane (azotosomes): https://doi.org/10.1126/sciadv.1400067
- Monnard et al. 2002, salt blocks membranes: https://doi.org/10.1089/15311070260192237
- Rogers 2015, most planets above 1.6 Earth radii are not rocky: https://doi.org/10.1088/0004-637X/801/1/41
- Chen & Kipping 2017, planet size from mass: https://doi.org/10.3847/1538-4357/834/1/17
- Dodd et al. 2017, earliest signs of life: https://doi.org/10.1038/nature21377
- Rimmer et al. 2018, UV light and first building blocks: https://doi.org/10.1126/sciadv.aar3302
- Liebig's law of the minimum: https://en.wikipedia.org/wiki/Liebig%27s_law_of_the_minimum
- Random forests (scikit-learn): https://scikit-learn.org/stable/modules/ensemble.html#random-forests
- Full rules with thresholds: docs/rules.md in the Evo GitHub repository
"""),
]

for i, (title, body) in enumerate(CHAPTERS):
    with st.expander(title, expanded=(i == 0)):
        st.markdown(body)