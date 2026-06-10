# Airbyte Local Setup Guide

## 1. Local Deployment
To start Airbyte locally, navigate to the `airbyte/` directory and run:
`docker-compose up -d`
Access the UI at `http://localhost:8000` (Default: airbyte/password).

## 2. Source Configuration (Local CSV)
Since we are using local files generated in `/data`, use the **File (CSV)** Source Connector.
- **Dataset Name**: `stripe_payments`, `salesforce_opportunities`, etc.
- **Format**: `csv`
- **Path**: `/tmp/airbyte_local/data/stripe_payments.csv` (Note: You must mount the project `data/` folder to the Airbyte container).

## 3. Destination Configuration (Snowflake)
Follow the `snowflake/setup.sql` to create the `AIRBYTE_ROLE` and `AIRBYTE_USER` before configuring the destination in Airbyte.

## 4. Sync Strategy
- **Stripe Payments**: *Incremental (Append-only)* based on `created_at`. Reason: Transactions are immutable historical logs.
- **Salesforce Opportunities**: *Full Refresh - Overwrite* (Small volume, 15k rows) or *Incremental (Deduped History)* based on `updated_at`. Reason: Status changes frequently.
- **Product Events**: *Incremental (Append-only)* based on `event_timestamp`. Reason: Extremely high volume (5M+), Full Refresh is too costly.
- **Amplitude Events**: *Incremental (Append-only)* based on `event_time`. Reason: High volume event stream.

## 5. Normalization
Set to **Raw Data Only**. We will handle all normalization and transformation in **dbt Core** to maintain version control and complex logic.
