SELECT star_type,
       COUNT(*) AS n_planets,
       SUM(size_class = 'Rocky' AND temperate = 1) AS rocky_temperate,
       ROUND(100.0 * SUM(size_class = 'Rocky' AND temperate = 1) / COUNT(*), 2) AS pct
FROM planets_labeled
GROUP BY star_type
ORDER BY pct DESC
