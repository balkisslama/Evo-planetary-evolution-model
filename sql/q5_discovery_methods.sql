SELECT CAST(disc_year / 10 AS INT) * 10 AS decade, discoverymethod,
       COUNT(*) AS n_planets
FROM planets
GROUP BY decade, discoverymethod
HAVING n_planets >= 10
ORDER BY decade, n_planets DESC
