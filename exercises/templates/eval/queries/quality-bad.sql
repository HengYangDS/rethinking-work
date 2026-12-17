-- The same query reading an empty return as zero: S04's missing return goes unreported. The
-- columns are right and the rows are wrong.
WITH available AS (
    SELECT o.* REPLACE (coalesce(o.return_bps, 0) AS return_bps)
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
)
SELECT security_id, reason FROM (
    SELECT security_id, 'missing_return' AS reason FROM latest WHERE return_bps IS NULL
    UNION ALL
    SELECT u.security_id,
        CASE WHEN EXISTS (SELECT 1 FROM source_observations AS s
                          WHERE s.security_id = u.security_id AND s.event_date = DATE '2026-10-30')
             THEN 'not_available_at_cutoff' ELSE 'no_source_row' END AS reason
    FROM universe AS u
    WHERE NOT EXISTS (SELECT 1 FROM latest AS l WHERE l.security_id = u.security_id)
    UNION ALL
    SELECT DISTINCT o.security_id, 'outside_universe' AS reason
    FROM source_observations AS o
    WHERE NOT EXISTS (SELECT 1 FROM universe AS u WHERE u.security_id = o.security_id)
)
ORDER BY security_id;
