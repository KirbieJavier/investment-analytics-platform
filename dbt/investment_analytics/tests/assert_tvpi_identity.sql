select *
from {{ ref('fct_fund_performance') }}
where
    contributions > 0
    and abs(
        tvpi - (dpi + rvpi)
    ) > 0.02