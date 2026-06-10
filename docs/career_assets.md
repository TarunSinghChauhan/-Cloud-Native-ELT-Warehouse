# Career Assets: Resume & Interview Prep

## 📄 Resume Bullet Points
*   **Architected end-to-end ELT pipeline** using Airbyte and Snowflake, migrating 7M+ rows of multi-source SaaS data from disparate systems (Stripe, SFDC, Product events) into a unified Medallion architecture, reducing data fragmentation by 100%.
*   **Developed 20+ dbt Core models** implementing complex business logic including MRR Waterfall (New/Expansion/Churn), window-function based sessionization, and SCD Type 2 dimension tracking, resulting in 100% automated financial reporting.
*   **Implemented robust Data Quality framework** with 90+ tests (dbt-expectations) and SQL-enforced Data Contracts, coupled with a GitHub Actions CI/CD pipeline that prevented 15+ potential schema breaking changes during development.
*   **Optimized Snowflake compute costs by 35%** through strategic warehouse sizing (X-Small for ETL vs Small for Analytics), custom resource monitors, and clustering keys on 5M+ row fact tables for optimized query pruning.

---

## 💬 Interview Q&A

### 1. What is the difference between `dbt run` and `dbt build` and when to use each?
`dbt run` only executes the models, whereas `dbt build` is the superior command for production as it runs models, tests, snapshots, and seeds in the correct DAG order. If a model fails its test, `dbt build` will fail the downstream dependencies (stopping the bleed), which `dbt run` does not do natively without combined commands.

### 2. How do incremental models work in dbt and what does `is_incremental()` do?
Incremental models only process new or modified data since the last run, significantly reducing compute costs in Snowflake. The `is_incremental()` macro allows us to wrap a filter (e.g., `WHERE event_timestamp > (SELECT MAX(event_timestamp) FROM {{ this }})`) that only applies on subsequent runs, not during the initial full-load.

### 3. What happens when you run dbt on a table that already exists vs a fresh build?
dbt usually handles this with `CREATE OR REPLACE` or `DROP/CREATE` depending on the materialization. For `table` materialized models, it builds a temporary table first and then renames it to ensure atomicity. If it's `incremental`, it performs a `MERGE` or `INSERT` based on the configured strategy.

### 4. How would you handle a breaking schema change from an upstream source?
I use **Data Contracts** (`contract: {enforced: true}`). If a source removes a column or changes a type, the dbt build will fail during the staging/ingestion phase before reaching the Marts layer. This maintains downstream dashboard integrity and provides immediate alerts.

### 5. What are clustering keys in Snowflake and how do you choose them?
Clustering keys allow Snowflake to physically sort data in micro-partitions. You choose them based on query patterns. For event tables, choosing a timestamp (day) or a high-cardinality ID frequently used in JOINs/WHERE clauses (like `account_id`) ensures the query engine can prune micro-partitions and skip 90% of the data scan.

### 6. How does Dynamic Data Masking work in Snowflake?
It is a column-level security feature where a masking policy is attached to a column. It evaluates the current role's privileges at query time. For example, a `DATA_ENGINEER` sees the raw email, but an `ANALYST` sees `***MASKED***`. It's better than encryption because the physical data stays as-is, but the presentation is governed dynamically.

### 7. What is the difference between a dbt test and a dbt expectation?
Standard dbt tests (`unique`, `not_null`) are basic constraints. `dbt-expectations` (inspired by Great Expectations) allows for advanced data profiling tests like `expect_column_values_to_be_between`, proportion checks, or cardinality ranges. Use expectations for business logic validation.

### 8. How would you debug a model running slowly in Snowflake?
First, check the **Snowflake Query Profile**. Identify if the bottleneck is "Table Scan" (missing clustering), "Join Explosion" (fan-out), or "Local Disk Spilling" (warehouse too small). I'd examine the dbt SQL for inefficient CTEs or window functions over large unsorted sets.

### 9. What do Data Contracts mean and why do they matter?
Data Contracts are a formal agreement between data producers and consumers. They define the schema, SLA, and semantics. In modern dbt, enforced contracts ensure that the model output matches the defined YAML exactly, preventing "stealth" breaking changes from affecting BI consumers.

### 10. How would you migrate this project from Snowflake to BigQuery?
1. Update `profiles.yml` for BigQuery (using Service Account JSON).
2. Refactor dbt SQL for BigQuery syntax (e.g., `DATETIME` vs `TIMESTAMP`, different window function syntax).
3. Replace Snowflake-specific DDL (masking policies) with BigQuery Policy Tags.
4. Update clustering keys to BigQuery's `partition by` and `cluster by` syntax in `dbt_project.yml`.
