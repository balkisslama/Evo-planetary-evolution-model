SELECT size_class, COUNT(*) AS n_planets, ROUND(AVG(pl_eqt)) AS avg_temp_K
FROM planets_labeled
GROUP BY size_class
ORDER BY n_planets DESC
