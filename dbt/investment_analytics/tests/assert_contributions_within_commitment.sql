select *
from {{ ref('fct_fund_performance') }}
where contributions > commitment