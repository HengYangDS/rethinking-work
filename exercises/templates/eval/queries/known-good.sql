-- The rule of the case, on the three tables the ruler loads. The case's own reconcile.sql states
-- the same rule on the CSV files; both are held to expected-differences.csv.
WITH available AS (
    SELECT o.*
    FROM source_observations AS o
    JOIN universe AS u USING (security_id)
    WHERE o.event_date = DATE '2026-10-30'
      AND o.published_at <= TIMESTAMPTZ '2026-11-02 09:00:00+00'
      AND o.ingested_at <= TIMESTAMPTZ '2026-11-02 09:00:00+00'
),
latest AS (
    SELECT *
    FROM available
    QUALIFY row_number() OVER (
        PARTITION BY security_id, event_date
        ORDER BY revision DESC, published_at DESC, ingested_at DESC, row_no DESC
    ) = 1
),
expected AS (
    SELECT security_id, event_date, return_bps FROM latest WHERE return_bps IS NOT NULL
)
SELECT coalesce(e.security_id, s.security_id) AS security_id,
       e.return_bps AS expected_bps,
       s.return_bps AS snapshot_bps,
       CASE WHEN e.security_id IS NULL THEN 'not_accepted_at_cutoff'
            WHEN s.security_id IS NULL THEN 'missing_in_snapshot'
            ELSE 'value_mismatch' END AS reason,
       s.return_bps - e.return_bps AS snapshot_minus_expected_bps
FROM expected AS e
FULL JOIN (SELECT * FROM research_snapshot WHERE event_date = DATE '2026-10-30') AS s USING (security_id, event_date)
WHERE e.security_id IS NULL OR s.security_id IS NULL OR e.return_bps IS DISTINCT FROM s.return_bps
ORDER BY security_id;
