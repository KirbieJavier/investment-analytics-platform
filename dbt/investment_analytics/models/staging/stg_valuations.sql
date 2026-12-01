select
    fund_id,
    date::date as valuation_date,
    nav::numeric as nav

from {{ source('raw', 'valuations') }}