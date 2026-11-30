CREATE OR REPLACE VIEW vw_fund_performance AS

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

    f.commitment -
    ABS(SUM(
        CASE
            WHEN c.type = 'Contribution' THEN c.amount
            ELSE 0
        END
    )) AS unfunded_commitment,

    SUM(
        CASE
            WHEN c.type = 'Distribution' THEN c.amount
            ELSE 0
        END
    ) AS distributions,

    v.nav,

    ROUND(
        SUM(
            CASE WHEN c.type = 'Distribution'
            THEN c.amount ELSE 0 END
        )::numeric /
        NULLIF(
            ABS(SUM(
                CASE WHEN c.type = 'Contribution'
                THEN c.amount ELSE 0 END
            )), 0
        ),
        2
    ) AS dpi,

    ROUND(
        v.nav::numeric /
        NULLIF(
            ABS(SUM(
                CASE WHEN c.type = 'Contribution'
                THEN c.amount ELSE 0 END
            )), 0
        ),
        2
    ) AS rvpi,

    ROUND(
        (
            v.nav +
            SUM(
                CASE WHEN c.type = 'Distribution'
                THEN c.amount ELSE 0 END
            )
        )::numeric /
        NULLIF(
            ABS(SUM(
                CASE WHEN c.type = 'Contribution'
                THEN c.amount ELSE 0 END
            )), 0
        ),
        2
    ) AS tvpi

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
    v.nav;