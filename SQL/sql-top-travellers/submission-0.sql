-- Write your query below
SELECT u.name, COALESCE(SUM(r.distance), 0) AS travelled_distance -- we could use coalesce
FROM users u
LEFT JOIN rides r ON u.id = r.user_id
GROUP BY u.name, u.id -- included u.id field in Groupby clause
ORDER BY travelled_distance DESC, u.name ASC; -- Read the question properly