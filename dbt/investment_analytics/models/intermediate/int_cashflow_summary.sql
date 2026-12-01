select
    fund_id,

    sum(
        case
            when transaction_type = 'Contribution'
            then abs(amount)
            else 0
        end
    ) as contributions,

    sum(
        case
            when transaction_type = 'Distribution'
            then amount
            else 0
        end
    ) as distributions

from {{ ref('stg_cashflows') }}

group by fund_id