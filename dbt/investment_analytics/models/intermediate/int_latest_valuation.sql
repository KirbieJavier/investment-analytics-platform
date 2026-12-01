with ranked_valuations as (

    select
        fund_id,
        valuation_date,
        nav,

        row_number() over (
            partition by fund_id
            order by valuation_date desc
        ) as valuation_rank

    from {{ ref('stg_valuations') }}

)

select
    fund_id,
    valuation_date,
    nav

from ranked_valuations

where valuation_rank = 1