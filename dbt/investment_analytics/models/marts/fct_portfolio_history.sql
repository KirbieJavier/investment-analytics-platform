select
    v.valuation_date,
    f.fund_id,
    f.fund_name,
    f.strategy,
    f.vintage_year,
    f.region,
    f.commitment,
    v.nav

from {{ ref('stg_valuations') }} v

inner join {{ ref('stg_funds') }} f
    on v.fund_id = f.fund_id