-- total rows
SELECT COUNT(*) AS total_rows
FROM events;

-- event type distribution
SELECT
    event_type,
    COUNT(*) AS cnt
FROM events
GROUP BY event_type
ORDER BY cnt DESC;
