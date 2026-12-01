select
    f.fund_id,
    f.fund_name,
    f.strategy,
    f.vintage_year,
    f.region,
    f.commitment,

    coalesce(c.contributions, 0) as contributions,

    f.commitment
        - coalesce(c.contributions, 0)
        as unfunded_commitment,

    coalesce(c.distributions, 0) as distributions,

    v.valuation_date,

    coalesce(v.nav, 0) as nav,

    round(
        coalesce(c.distributions, 0)::numeric
        /
        nullif(c.contributions, 0),
        2
    ) as dpi,

    round(
        coalesce(v.nav, 0)::numeric
        /
        nullif(c.contributions, 0),
        2
    ) as rvpi,

    round(
        (
            coalesce(v.nav, 0)
            + coalesce(c.distributions, 0)
        )::numeric
        /
        nullif(c.contributions, 0),
        2
    ) as tvpi

from {{ ref('stg_funds') }} f

left join {{ ref('int_cashflow_summary') }} c
    on f.fund_id = c.fund_id

left join {{ ref('int_latest_valuation') }} v
    on f.fund_id = v.fund_id