# Cloud-Native ELT Data Warehouse ❄️

A production-grade ELT pipeline architecture using **Airbyte**, **Snowflake**, **dbt Core**, and **Streamlit**.

## 🏗 Architecture
```text
[Sources] ------------> [Ingestion] -----------> [Storage] ------------> [Transformation] ----------> [Exploration]
Stripe   \             | Airbyte   |           | Snowflake |           | dbt Core      |         | Streamlit  |
SFDC      \----------->| (Docker)  | --------> | (RAW DB)  | --------> | (MARTS DB)    | ------> | Dashboard  |
Postgres  /            |           |           |           |           |               |         |            |
Amplitude/             +-----------+           +-----------+           +---------------+         +------------+
                                                    |                         |
                                                    |                         |
                                              [Quality Gates] <---------------+
                                              - Data Contracts
                                              - dbt Expectations
                                              - GitHub Actions
```

## 🚀 Tech Stack
-   **Storage**: Snowflake (Cloud Data Warehouse)
-   **Ingestion**: Airbyte (ELT Tool)
-   **Transformation**: dbt Core (SQL modeling, SCD Type 2, MRR Waterfall)
-   **Orchestration**: GitHub Actions (CI/CD)
-   **Monitoring**: Streamlit (Custom observability dashboard)
-   **Quality**: dbt-expectations, Data Contracts (v1.5+)

## 🛠 Setup & Deployment

### 1. Data Generation
Generate the 7.2M row synthetic dataset:
```bash
cd data
pip install pandas numpy faker
python generate_data.py
```

### 2. Airbyte Setup
Spin up the local ingestion engine:
```bash
cd airbyte
docker-compose up -d
```
Access UI at `localhost:8000`. Configure sources using the `airbyte/setup_guide.md`.

### 3. Snowflake Configuration
Execute the DDL in `snowflake/setup.sql`. This sets up:
- Databases (RAW, STAGING, MARTS)
- RBAC Roles & Users
- Row Access Policies & Masking for PII
- Resource Monitors (Cost optimization)

### 4. dbt Transformation
Initialize and run the modeling layer:
```bash
cd dbt
dbt deps
dbt seed
dbt build
```

### 5. Monitoring Dashboard
```bash
cd streamlit
pip install streamlit plotly
streamlit run app.py
```

## 📊 Business Logic Implemented
- **MRR Waterfall**: Calculation of New, Expansion, Contraction, and Net MRR per month.
- **Sessionization**: Window functions to group user events into 30-minute sessions.
- **SCD Type 2**: Tracking customer plan changes over time using dbt snapshots.
- **Data Contracts**: Enforced schema validation on critical financial models.
