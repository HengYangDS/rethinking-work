-- Values are synthetic counts, not returns or portfolio exposures. Each side is summed to one row
-- per entity first, so a key listed twice is added up rather than compared twice and dropped.
WITH expected AS (
  SELECT entity_id, SUM(value) AS value FROM read_csv_auto('entity-expected.csv') GROUP BY entity_id
), observed AS (
  SELECT entity_id, SUM(value) AS value FROM read_csv_auto('entity-observed.csv') GROUP BY entity_id
)
SELECT COALESCE(e.entity_id, o.entity_id) AS entity_id,
       e.value AS expected_value, o.value AS observed_value,
       COALESCE(o.value, 0) - COALESCE(e.value, 0) AS observed_minus_expected
FROM expected e FULL JOIN observed o USING (entity_id)
WHERE e.entity_id IS NULL OR o.entity_id IS NULL
   OR e.value IS DISTINCT FROM o.value
ORDER BY entity_id;
