# Data dictionary: NASA Planetary Systems (cleaned)

Source: NASA Exoplanet Archive, Planetary Systems table (ps).
26 of 355 columns kept.

## Who and when (identity and duplicate handling)

| Variable        | Full name                                      | Unit            | Why it is kept                                            |
| --------------- | ---------------------------------------------- | --------------- | --------------------------------------------------------- |
| pl_name         | Planet Name                                    | -               | Identifies each planet                                    |
| hostname        | Host Name                                      | -               | The star the planet orbits                                |
| default_flag    | Default Parameter Set                          | 1 = yes, 0 = no | NASA's preferred row, used to check the duplicate rule    |
| disc_year       | Discovery Year                                 | year            | Chart of discoveries over time                            |
| discoverymethod | Discovery Method                               | -               | How the planet was found (transit, radial velocity, etc.) |
| pl_pubdate      | Planetary Parameter Reference Publication Date | date            | Lets us keep the most recent study                        |

## The star (energy and radiation the planet receives)

| Variable    | Full name                     | Unit         | Why it is kept                                  |
| ----------- | ----------------------------- | ------------ | ----------------------------------------------- |
| st_spectype | Spectral Type                 | -            | Star type (G = Sun-like, M = red dwarf)         |
| st_teff     | Stellar Effective Temperature | K            | Hot or cool star                                |
| st_lum      | Stellar Luminosity            | log10(Solar) | Star brightness, used for the habitable zone    |
| st_mass     | Stellar Mass                  | Solar mass   | Star lifetime, so how long life has to appear   |
| st_rad      | Stellar Radius                | Solar radius | Star size, used to fill missing brightness      |
| st_met      | Stellar Metallicity           | dex          | Heavy elements available to build rocky planets |

## The planet

| Variable      | Full name                       | Unit         | Why it is kept                                        |
| ------------- | ------------------------------- | ------------ | ----------------------------------------------------- |
| pl_bmasse     | Planet Mass or Mass\*sin(i)     | Earth mass   | Rocky vs gas planet, gravity                          |
| pl_bmasseerr1 | Planet Mass Upper Uncertainty   | Earth mass   | Picks the most precise measurement                    |
| pl_bmasseerr2 | Planet Mass Lower Uncertainty   | Earth mass   | Picks the most precise measurement                    |
| pl_rade       | Planet Radius                   | Earth radius | Rocky vs gas planet                                   |
| pl_radeerr1   | Planet Radius Upper Uncertainty | Earth radius | Picks the most precise measurement                    |
| pl_radeerr2   | Planet Radius Lower Uncertainty | Earth radius | Picks the most precise measurement                    |
| pl_orbsmax    | Orbit Semi-Major Axis           | AU           | Distance to its star (1 AU = Earth to Sun)            |
| pl_orbper     | Orbital Period                  | days         | Length of the planet's year                           |
| pl_orbeccen   | Eccentricity                    | 0 to 1       | How oval the orbit is; high means an unstable climate |
| pl_eqt        | Equilibrium Temperature         | K            | Whether water could be liquid                         |
| pl_insol      | Insolation Flux                 | Earth flux   | Light received compared to Earth                      |

## Where it is (for the star map)

| Variable | Full name       | Unit                             | Why it is kept               |
| -------- | --------------- | -------------------------------- | ---------------------------- |
| sy_dist  | Distance        | parsec (1 pc = 3.26 light-years) | Distance from Earth          |
| ra       | Right Ascension | degrees                          | Sky position, like longitude |
| dec      | Declination     | degrees                          | Sky position, like latitude  |
