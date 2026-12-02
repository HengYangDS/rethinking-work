-- The rows of the next batch that will differ by more than rounding, derived from its events alone: the three
-- causes beyond rounding found in the first batch, applied to five trading days nobody has compared yet. Neither
-- source's closes are read; source A supplies only its trading days. As in the first batch, B's file is assumed
-- to have been built on the batch's last day. All values are synthetic.
WITH events AS (
  SELECT * FROM read_csv('reference-events.csv', header = true, columns = {'security_id': 'VARCHAR',
    'event': 'VARCHAR', 'first_date': 'DATE', 'last_date': 'DATE', 'ratio': 'DECIMAL(6,2)'})
), days AS (
  SELECT DISTINCT trade_date FROM read_csv('source-a.csv', header = true,
    columns = {'security_id': 'VARCHAR', 'trade_date': 'DATE', 'close': 'DECIMAL(12,4)'})
)
SELECT e.security_id, d.trade_date, CASE e.event
         WHEN 'delisting' THEN 'only_in_a'
         WHEN 'suspension' THEN 'empty_in_b'
         ELSE 'values_differ' END AS difference
FROM events e JOIN days d ON CASE e.event
       WHEN 'delisting' THEN d.trade_date <= e.first_date
       WHEN 'suspension' THEN d.trade_date BETWEEN e.first_date AND e.last_date
       ELSE d.trade_date < e.first_date END
ORDER BY e.security_id, d.trade_date;
