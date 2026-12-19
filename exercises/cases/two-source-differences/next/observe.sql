-- What the next batch shows: its differences larger than rounding. Compare with predict.sql's rows.
-- Run from this directory: the case directory above holds the first batch's files under the same names.
WITH a AS (
  SELECT security_id, trade_date, close FROM read_csv('source-a.csv', header = true,
    columns = {'security_id': 'VARCHAR', 'trade_date': 'DATE', 'close': 'DECIMAL(12,4)'})
), b AS (
  SELECT security_id, trade_date, close FROM read_csv('source-b.csv', header = true,
    columns = {'security_id': 'VARCHAR', 'trade_date': 'DATE', 'close': 'DECIMAL(12,4)'})
)
SELECT security_id, trade_date,
       CASE WHEN b.security_id IS NULL THEN 'only_in_a'
            WHEN a.security_id IS NULL THEN 'only_in_b'
            WHEN b.close IS NULL THEN 'empty_in_b'
            ELSE 'values_differ' END AS difference
FROM a FULL JOIN b USING (security_id, trade_date)
WHERE a.security_id IS NULL OR b.security_id IS NULL
   OR (a.close IS DISTINCT FROM b.close AND (a.close IS NULL OR b.close IS NULL OR abs(a.close - b.close) > 0.005))
ORDER BY security_id, trade_date;
