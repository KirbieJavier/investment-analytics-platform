SELECT
    f.fund_id,
    f.fund_name,
    f.strategy,
    f.vintage_year,
    f.region,
    f.commitment,

    ABS(SUM(
        CASE
            WHEN c.type = 'Contribution' THEN c.amount
            ELSE 0
        END
    )) AS contributions,

    SUM(
        CASE
            WHEN c.type = 'Distribution' THEN c.amount
            ELSE 0
        END
    ) AS distributions,

    v.nav

FROM funds f

LEFT JOIN cashflows c
    ON f.fund_id = c.fund_id

LEFT JOIN valuations v
    ON f.fund_id = v.fund_id

GROUP BY
    f.fund_id,
    f.fund_name,
    f.strategy,
    f.vintage_year,
    f.region,
    f.commitment,
    v.nav

ORDER BY f.fund_id;