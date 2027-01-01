-- Write your query below

SELECT U.NAME, COALESCE(SUM(R.DISTANCE), 0) AS travelled_distance FROM USERS AS U LEFT JOIN RIDES AS R ON R.USER_ID = U.ID GROUP BY U.ID ORDER BY travelled_distance DESC, U.NAME ASC;