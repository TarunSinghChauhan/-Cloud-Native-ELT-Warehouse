WITH payments AS (
    SELECT * FROM {{ ref('stg_stripe__payments') }}
    WHERE status = 'succeeded'
),

monthly_payments AS (
    SELECT
        customer_id,
        DATE_TRUNC('month', payment_at) AS month,
        plan_tier,
        SUM(amount_usd) AS monthly_revenue
    FROM payments
    GROUP BY 1, 2, 3
),

subscription_history AS (
    SELECT
        customer_id,
        month,
        plan_tier,
        monthly_revenue,
        LAG(monthly_revenue) OVER (PARTITION BY customer_id ORDER BY month) AS prev_month_revenue,
        LAG(month) OVER (PARTITION BY customer_id ORDER BY month) AS prev_month
    FROM monthly_payments
)

SELECT
    *,
    CASE
        WHEN prev_month_revenue IS NULL THEN 'New'
        WHEN PREV_MONTH < DATEADD('month', -1, month) THEN 'Reactivated'
        WHEN monthly_revenue > prev_month_revenue THEN 'Expansion'
        WHEN monthly_revenue < prev_month_revenue THEN 'Contraction'
        WHEN monthly_revenue = prev_month_revenue THEN 'Retained'
    END AS movement_type
FROM subscription_history
