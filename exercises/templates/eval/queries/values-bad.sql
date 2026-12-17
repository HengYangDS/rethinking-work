-- The same query with the cutoff on publication alone: S02's correction, published before the
-- cutoff and ingested after it, counts. The columns are right and the rows are wrong.
WITH available AS (
    SELECT o.*
    FROM source_observations AS o
    JOIN universe AS u USING (security_id)
    WHERE o.event_date = DATE '2026-10-30'
      AND o.published_at <= TIMESTAMPTZ '2026-11-02 09:00:00+00'
),
latest AS (
    SELECT *
    FROM available
    QUALIFY row_number() OVER (
        PARTITION BY security_id, event_date
        ORDER BY revision DESC, published_at DESC, ingested_at DESC, row_no DESC
    ) = 1
)
SELECT u.security_id, l.return_bps
FROM universe AS u
LEFT JOIN latest AS l USING (security_id)
ORDER BY u.security_id;
