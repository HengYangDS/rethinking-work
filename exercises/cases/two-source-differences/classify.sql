-- The differences of compare.sql counted under the first convention that accounts for each, and those none
-- accounts for.
-- Run it only after writing down the causes and what each predicts. All values are synthetic.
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
  WHERE a.close IS DISTINCT FROM b.close
), explained AS (
  SELECT d.*, CASE
    WHEN NOT in_b AND EXISTS (SELECT 1 FROM events e WHERE e.security_id = d.security_id AND e.event = 'delisting')
      THEN 'not_on_b_list'
    WHEN in_b AND close_b IS NULL AND EXISTS (SELECT 1 FROM events e WHERE e.security_id = d.security_id
      AND e.event = 'suspension' AND d.trade_date BETWEEN e.first_date AND e.last_date)
      THEN 'suspension_notation'
    WHEN EXISTS (SELECT 1 FROM events e WHERE e.security_id = d.security_id AND e.event = 'split'
      AND d.trade_date < e.first_date AND abs(close_a - close_b * e.ratio) <= 0.005 * e.ratio)
      THEN 'adjusted_history'
    WHEN abs(close_a - close_b) <= 0.005 THEN 'rounding'
    ELSE 'unexplained' END AS cause
  FROM differences d
)
SELECT cause, count(*) AS rows_differing, count(DISTINCT security_id) AS securities,
       min(trade_date) AS first_date, max(trade_date) AS last_date
FROM explained GROUP BY cause ORDER BY rows_differing DESC, cause;
