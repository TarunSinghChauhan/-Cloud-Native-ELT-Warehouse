{% snapshot snp_customers %}

{{
    config(
      target_schema='snapshots',
      strategy='check',
      unique_key='customer_id',
      check_cols=['plan_tier', 'email'],
    )
}}

select * from {{ source('stripe', 'payments') }}

{% endsnapshot %}
