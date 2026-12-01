select
    transaction_id,
    fund_id,
    date::date as transaction_date,
    type as transaction_type,
    amount::numeric as amount

from {{ source('raw', 'cashflows') }}
