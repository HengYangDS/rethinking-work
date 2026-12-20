-- List what is reported apart from snapshot differences; never turn unknown returns into zero.
CREATE VIEW source AS
SELECT row_no, security_id, event_date, published_at, ingested_at, revision, return_bps
FROM read_csv_auto('source-observations.csv');
CREATE VIEW universe AS SELECT security_id FROM read_csv_auto('universe.csv');
CREATE VIEW eligible AS
SELECT s.security_id, s.event_date, s.published_at, s.ingested_at, s.revision, s.row_no,
       s.return_bps
FROM source s JOIN universe USING(security_id)
WHERE event_date = DATE '2026-10-30'
AND published_at <= TIMESTAMPTZ '2026-11-02 09:00:00+00'
AND ingested_at <= TIMESTAMPTZ '2026-11-02 09:00:00+00';
CREATE VIEW frozen AS
SELECT security_id, event_date, published_at, ingested_at, revision, row_no, return_bps
FROM (
 SELECT security_id, event_date, published_at, ingested_at, revision, row_no, return_bps,
  ROW_NUMBER() OVER (
  PARTITION BY security_id,event_date
  ORDER BY revision DESC,published_at DESC,ingested_at DESC,row_no DESC
  ) AS rn FROM eligible
) WHERE rn=1;
SELECT security_id,reason FROM (
 SELECT security_id,'missing_return' AS reason FROM frozen WHERE return_bps IS NULL
 UNION ALL
 SELECT u.security_id,
  CASE WHEN EXISTS (SELECT 1 FROM source s WHERE s.security_id=u.security_id
   AND s.event_date=DATE '2026-10-30')
  THEN 'not_available_at_cutoff' ELSE 'no_source_row' END AS reason
 FROM (SELECT DISTINCT security_id FROM universe) u WHERE NOT EXISTS (SELECT 1 FROM frozen f WHERE f.security_id=u.security_id)
 UNION ALL
 SELECT DISTINCT s.security_id,'outside_universe' AS reason
 FROM source s WHERE s.event_date = DATE '2026-10-30' AND NOT EXISTS (SELECT 1 FROM universe u WHERE u.security_id=s.security_id)
) ORDER BY security_id;
