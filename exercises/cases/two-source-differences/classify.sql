-- The differences of compare.sql counted under the first convention that accounts for each, and those none
-- accounts for. A one-sided row is a difference even when both closes are empty. A security absent from B is
-- explained only by its delisting, on the days through its last trading day. All values are synthetic.
WITH a AS (
  SELECT security_id, trade_date, close FROM read_csv('source-a.csv', header = true,
    columns = {'security_id': 'VARCHAR', 'trade_date': 'DATE', 'close': 'DECIMAL(12,4)'})
), b AS (
  SELECT security_id, trade_date, close FROM read_csv('source-b.csv', header = true,
    columns = {'security_id': 'VARCHAR', 'trade_date': 'DATE', 'close': 'DECIMAL(12,4)'})
), events AS (
  SELECT * FROM read_csv('reference-events.csv', header = true, columns = {'security_id': 'VARCHAR',
    'event': 'VARCHAR', 'first_date': 'DATE', 'last_date': 'DATE', 'ratio': 'DECIMAL(6,2)'})
), differences AS (
  SELECT security_id, trade_date, a.close AS close_a, b.close AS close_b,
         a.security_id IS NOT NULL AS in_a, b.security_id IS NOT NULL AS in_b
  FROM a FULL JOIN b USING (security_id, trade_date)
  WHERE a.security_id IS NULL OR b.security_id IS NULL OR a.close IS DISTINCT FROM b.close
), explained AS (
  SELECT d.*,
    CASE WHEN NOT in_b AND NOT EXISTS (SELECT 1 FROM b WHERE b.security_id = d.security_id)
      AND EXISTS (SELECT 1 FROM events e WHERE e.security_id = d.security_id AND e.event = 'delisting'
        AND d.trade_date <= e.first_date)
      THEN 'not_on_b_list'
    WHEN in_a AND in_b AND close_b IS NULL AND EXISTS (SELECT 1 FROM events e WHERE e.security_id = d.security_id
      AND e.event = 'suspension' AND d.trade_date BETWEEN e.first_date AND e.last_date)
      AND close_a = (SELECT a2.close FROM a a2 WHERE a2.security_id = d.security_id
        AND a2.trade_date < (SELECT min(e.first_date) FROM events e WHERE e.security_id = d.security_id
          AND e.event = 'suspension' AND d.trade_date BETWEEN e.first_date AND e.last_date)
        ORDER BY a2.trade_date DESC LIMIT 1)
      THEN 'suspension_notation'
    WHEN in_a AND in_b AND EXISTS (SELECT 1 FROM events e WHERE e.security_id = d.security_id AND e.event = 'split'
      AND d.trade_date < e.first_date)
      AND abs(close_a - close_b * (SELECT CAST(product(e.ratio) AS DECIMAL(12,2)) FROM events e WHERE e.security_id = d.security_id
        AND e.event = 'split' AND d.trade_date < e.first_date))
        <= 0.005 * (SELECT CAST(product(e.ratio) AS DECIMAL(12,2)) FROM events e WHERE e.security_id = d.security_id
        AND e.event = 'split' AND d.trade_date < e.first_date)
      THEN 'adjusted_history'
    WHEN NOT EXISTS (SELECT 1 FROM events e WHERE e.security_id = d.security_id AND e.event = 'split'
      AND d.trade_date < e.first_date) AND abs(close_a - close_b) <= 0.005 THEN 'rounding'
    ELSE 'unexplained' END AS cause
  FROM differences d
)
SELECT cause, count(*) AS rows_differing, count(DISTINCT security_id) AS securities,
       min(trade_date) AS first_date, max(trade_date) AS last_date
FROM explained GROUP BY cause ORDER BY rows_differing DESC, cause;
