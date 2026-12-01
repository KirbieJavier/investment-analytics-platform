select
    fund_id,
    fund_name,
    strategy,
    vintage_year,
    region,
    commitment::numeric as commitment

from {{ source('raw', 'funds') }}