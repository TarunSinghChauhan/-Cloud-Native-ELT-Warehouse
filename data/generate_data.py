import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime, timedelta
import os

# Initialize Faker
fake = Faker()
Faker.seed(42)
np.random.seed(42)

# Configuration
NUM_CUSTOMERS = 50000
NUM_STRIPE_TXNS = 200000
NUM_SFDC_OPPS = 15000
NUM_PRODUCT_EVENTS = 5000000
NUM_AMPLITUDE_EVENTS = 2000000
START_DATE = datetime(2023, 1, 1)
END_DATE = datetime(2024, 12, 31)

# Get current workspace absolute path
WORKSPACE_DIR = os.getcwd()
DATA_DIR = os.path.join(WORKSPACE_DIR, "cloud-native-elt-project", "data")
os.makedirs(DATA_DIR, exist_ok=True)

def generate_customers():
    print("Generating Customers...")
    customer_ids = [f"cust_{i:06d}" for i in range(1, NUM_CUSTOMERS + 1)]
    account_ids = [f"acc_{i:06d}" for i in range(1, NUM_CUSTOMERS + 1)]
    user_ids = [f"user_{i:06d}" for i in range(1, NUM_CUSTOMERS + 1)]
    
    customers_df = pd.DataFrame({
        'customer_id': customer_ids,
        'account_id': account_ids,
        'user_id': user_ids,
        'name': [fake.company() for _ in range(NUM_CUSTOMERS)],
        'email': [fake.company_email() for _ in range(NUM_CUSTOMERS)],
        'plan_tier': np.random.choice(['Starter', 'Growth', 'Enterprise'], NUM_CUSTOMERS, p=[0.6, 0.3, 0.1]),
        'country': [fake.country_code() for _ in range(NUM_CUSTOMERS)],
        'created_at': [fake.date_time_between(start_date=START_DATE, end_date=END_DATE) for _ in range(NUM_CUSTOMERS)]
    })
    return customers_df

def generate_stripe_payments(customers_df):
    print("Generating Stripe Payments...")
    data = []
    statuses = ['succeeded', 'failed', 'refunded']
    status_weights = [0.9, 0.07, 0.03]
    methods = ['card', 'bank_transfer', 'apple_pay', 'google_pay']
    
    for _ in range(NUM_STRIPE_TXNS):
        row = customers_df.iloc[random.randint(0, NUM_CUSTOMERS - 1)]
        amount = 50 if row['plan_tier'] == 'Starter' else (200 if row['plan_tier'] == 'Growth' else 1000)
        if row['plan_tier'] == 'Enterprise':
            amount += random.randint(-100, 500)
            
        data.append({
            'payment_id': f"pay_{fake.uuid4()[:8]}",
            'customer_id': row['customer_id'],
            'amount': amount,
            'currency': 'USD',
            'status': np.random.choice(statuses, p=status_weights),
            'payment_method': random.choice(methods),
            'created_at': fake.date_time_between(start_date=row['created_at'], end_date=END_DATE),
            'metadata_plan_tier': row['plan_tier']
        })
    df = pd.DataFrame(data)
    df.to_csv(os.path.join(DATA_DIR, "stripe_payments.csv"), index=False)

def generate_salesforce_opportunities(customers_df):
    print("Generating Salesforce Opportunities...")
    stages = ['Prospecting', 'Qualification', 'Proposal', 'Negotiation', 'Closed-Won', 'Closed-Lost']
    stage_weights = [0.1, 0.1, 0.2, 0.2, 0.3, 0.1]
    lead_sources = ['Inbound', 'Outbound', 'Referral', 'Partner', 'G2']
    
    data = []
    for i in range(NUM_SFDC_OPPS):
        row = customers_df.iloc[random.randint(0, NUM_CUSTOMERS - 1)]
        data.append({
            'opportunity_id': f"006{fake.uuid4()[:12]}",
            'account_id': row['account_id'],
            'contact_id': f"003{fake.uuid4()[:12]}",
            'stage': np.random.choice(stages, p=stage_weights),
            'amount': random.randint(5000, 100000),
            'close_date': fake.date_between(start_date=row['created_at'].date(), end_date=END_DATE.date()),
            'owner_id': f"005{random.randint(1, 50):05d}",
            'lead_source': random.choice(lead_sources),
            'created_at': fake.date_time_between(start_date=row['created_at'], end_date=END_DATE)
        })
    df = pd.DataFrame(data)
    df.to_csv(os.path.join(DATA_DIR, "salesforce_opportunities.csv"), index=False)

def generate_product_events(customers_df):
    print("Generating Product Events (High Volume)...")
    event_types = ['login', 'feature_used', 'export', 'invite_sent', 'upgrade_clicked']
    feature_names = ['Dashboard', 'Report Builder', 'API Keys', 'Team Settings', 'Advanced Analytics']
    devices = ['desktop', 'mobile', 'tablet']
    
    user_indices = np.arange(NUM_CUSTOMERS)
    weights = 1 / (user_indices + 1)**0.8
    weights /= weights.sum()
    
    chunk_size = 500000
    first_chunk = True
    output_path = os.path.join(DATA_DIR, "product_events.csv")
    
    for i in range(0, NUM_PRODUCT_EVENTS, chunk_size):
        curr_chunk_size = min(chunk_size, NUM_PRODUCT_EVENTS - i)
        chosen_indices = np.random.choice(user_indices, curr_chunk_size, p=weights)
        
        chunk_data = []
        for idx in chosen_indices:
            row = customers_df.iloc[idx]
            chunk_data.append({
                'user_id': row['user_id'],
                'account_id': row['account_id'],
                'event_type': random.choice(event_types),
                'event_timestamp': fake.date_time_between(start_date=row['created_at'], end_date=END_DATE),
                'feature_name': random.choice(feature_names),
                'session_id': f"sess_{fake.uuid4()[:8]}",
                'device_type': random.choice(devices),
                'plan_tier': row['plan_tier']
            })
        
        df = pd.DataFrame(chunk_data)
        df.to_csv(output_path, mode='a', index=False, header=first_chunk)
        first_chunk = False
        print(f"  Processed {i + curr_chunk_size} product events...")

def generate_amplitude_events(customers_df):
    print("Generating Amplitude Events...")
    devices = ['macOS', 'Windows', 'iOS', 'Android']
    
    user_indices = np.arange(NUM_CUSTOMERS)
    weights = 1 / (user_indices + 1)**0.6
    weights /= weights.sum()
    
    chunk_size = 500000
    first_chunk = True
    output_path = os.path.join(DATA_DIR, "amplitude_events.csv")
    
    for i in range(0, NUM_AMPLITUDE_EVENTS, chunk_size):
        curr_chunk_size = min(chunk_size, NUM_AMPLITUDE_EVENTS - i)
        chosen_indices = np.random.choice(user_indices, curr_chunk_size, p=weights)
        
        chunk_data = []
        for idx in chosen_indices:
            row = customers_df.iloc[idx]
            chunk_data.append({
                'event_id': f"amp_{fake.uuid4()[:10]}",
                'user_id': row['user_id'],
                'event_name': random.choice(['page_view', 'button_click', 'form_submit']),
                'event_time': fake.date_time_between(start_date=row['created_at'], end_date=END_DATE),
                'device_type': random.choice(devices),
                'country': row['country'],
                'session_duration_seconds': random.randint(10, 1800),
                'pages_visited': random.randint(1, 15),
                'referrer': random.choice(['google', 'direct', 'linkedin', 'twitter'])
            })
            
        df = pd.DataFrame(chunk_data)
        df.to_csv(output_path, mode='a', index=False, header=first_chunk)
        first_chunk = False
        print(f"  Processed {i + curr_chunk_size} amplitude events...")

if __name__ == "__main__":
    customers_df = generate_customers()
    # Save a reference customer file for referential checks later if needed
    customers_df.to_csv(os.path.join(DATA_DIR, "customers_seed.csv"), index=False)
    generate_stripe_payments(customers_df)
    generate_salesforce_opportunities(customers_df)
    generate_product_events(customers_df)
    generate_amplitude_events(customers_df)
    print("Data generation complete!")
