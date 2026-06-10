-- tests/assert_mrr_sum_is_correct.sql

-- The sum of components (new + expansion + contraction) should equal the net change in MRR
WITH monthly_metrics AS (
    SELECT
        month,
        SUM(new_mrr) AS tot_new,
        SUM(expansion_mrr) AS tot_exp,
        SUM(contraction_mrr) AS tot_con,
        SUM(ending_mrr) AS tot_end,
        LAG(SUM(ending_mrr)) OVER (ORDER BY month) AS prev_end
    FROM {{ ref('fct_mrr_movements') }}
    GROUP BY 1
)

SELECT
    *
FROM monthly_metrics
WHERE month > (SELECT MIN(month) FROM monthly_metrics) -- Skip first month
  AND ABS(tot_end - (prev_end + tot_new + tot_exp + tot_con)) > 0.01
