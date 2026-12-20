-- Every security and day on which the two sources do not agree. All values are synthetic.
WITH a AS (
  SELECT security_id, trade_date, close FROM read_csv('source-a.csv', header = true,
    columns = {'security_id': 'VARCHAR', 'trade_date': 'DATE', 'close': 'DECIMAL(12,4)'})
), b AS (
  SELECT security_id, trade_date, close FROM read_csv('source-b.csv', header = true,
    columns = {'security_id': 'VARCHAR', 'trade_date': 'DATE', 'close': 'DECIMAL(12,4)'})
)
SELECT security_id, trade_date, a.close AS close_a, b.close AS close_b,
       CASE WHEN b.security_id IS NULL THEN 'only_in_a'
            WHEN a.security_id IS NULL THEN 'only_in_b'
            WHEN a.close IS NULL THEN 'empty_in_a'
            WHEN b.close IS NULL THEN 'empty_in_b'
            ELSE 'values_differ' END AS difference
FROM a FULL JOIN b USING (security_id, trade_date)
WHERE a.security_id IS NULL OR b.security_id IS NULL OR a.close IS DISTINCT FROM b.close
ORDER BY security_id, trade_date;
