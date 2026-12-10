SELECT size_class, COUNT(*) AS n_planets,
       ROUND(100.0 * AVG(pl_bmasse_filled), 1) AS pct_mass_calculated,
       ROUND(100.0 * AVG(pl_rade_filled), 1)   AS pct_radius_calculated
FROM planets_labeled
GROUP BY size_class
ORDER BY n_planets DESC
