-- 최초 노출 이후 같은 세션의 클릭만 인정한다. 반복 클릭은 한 번으로 센다.
WITH exposures AS (
  SELECT *, ROW_NUMBER() OVER (PARTITION BY member ORDER BY t, session) AS seq
  FROM events WHERE kind = 'view'
), first_session AS (
  SELECT e.arm, e.member, EXISTS (
    SELECT 1 FROM events c
    WHERE c.member=e.member AND c.session=e.session AND c.arm=e.arm
      AND c.kind='start' AND c.t >= e.t
  ) AS clicked
  FROM exposures e WHERE seq=1
)
SELECT arm, 100.0 * AVG(clicked) FROM first_session GROUP BY arm ORDER BY arm;
