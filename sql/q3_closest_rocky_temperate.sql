SELECT pl_name, star_type,
       ROUND(pl_rade, 2)        AS radius_earths,
       ROUND(pl_insol, 2)       AS light_vs_earth,
       ROUND(sy_dist * 3.26, 1) AS distance_light_years
FROM planets_labeled
WHERE size_class = 'Rocky' AND temperate = 1 AND sy_dist IS NOT NULL
ORDER BY sy_dist
LIMIT 10
