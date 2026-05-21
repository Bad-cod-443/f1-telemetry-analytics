SELECT 
    p.pilot_name AS "Пилот",
    t.team_name AS "Команда",
    ROUND(CAST(AVG(lt.lap_time_seconds) AS NUMERIC), 3) AS "Среднее время (сек)"
FROM lap_telemetry lt
JOIN pilots p ON lt.pilot_id = p.pilot_id
JOIN teams t ON p.team_id = t.team_id
JOIN races r ON lt.race_id = r.race_id
WHERE r.track_name = 'Monza'
GROUP BY p.pilot_name, t.team_name
ORDER BY "Среднее время (сек)" ASC;


-- ПРОДВИНУТАЯ АНАЛИТИКА: Поиск лучшего круга для каждого пилота в каждой гонке
-- Демонстрирует использование CTE (WITH) и оконных функций (RANK() OVER).
WITH RankedLaps AS (
    SELECT 
        p.pilot_name AS "Пилот",
        r.track_name AS "Трасса",
        lt.lap_time_seconds AS "Время круга",
        lt.tire_compound AS "Шины",
        RANK() OVER (
            PARTITION BY lt.pilot_id, lt.race_id 
            ORDER BY lt.lap_time_seconds ASC
        ) as lap_rank
    FROM lap_telemetry lt
    JOIN pilots p ON lt.pilot_id = p.pilot_id
    JOIN races r ON lt.race_id = r.race_id
)
SELECT "Пилот", "Трасса", "Время круга", "Шины"
FROM RankedLaps
WHERE lap_rank = 1;