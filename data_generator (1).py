import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Set random seed for reproducibility
np.random.seed(42)

# Generate synthetic customer transaction data
def generate_transaction_data(n_rows=500):
    """
    Generate a synthetic dataset with numerical and categorical columns
    representing customer transactions.
    """
    
    # Numerical columns
    ages = np.random.randint(18, 75, n_rows)
    transaction_amounts = np.random.lognormal(mean=4, sigma=1, size=n_rows)
    transaction_amounts = np.round(transaction_amounts, 2)
    
    # Categorical columns
    product_categories = np.random.choice(
        ['Electronics', 'Clothing', 'Home & Garden', 'Sports', 'Books', 'Food'],
        n_rows,
        p=[0.25, 0.20, 0.15, 0.15, 0.15, 0.10]
    )
    
    regions = np.random.choice(
        ['North', 'South', 'East', 'West', 'Central'],
        n_rows,
        p=[0.22, 0.20, 0.18, 0.25, 0.15]
    )
    
    # Generate random dates within the last year
    start_date = datetime.now() - timedelta(days=365)
    transaction_dates = [
        start_date + timedelta(days=np.random.randint(0, 365))
        for _ in range(n_rows)
    ]
    
    # Create DataFrame
    df = pd.DataFrame({
        'TransactionID': range(1, n_rows + 1),
        'Age': ages,
        'TransactionAmount': transaction_amounts,
        'ProductCategory': product_categories,
        'Region': regions,
        'TransactionDate': transaction_dates
    })
    
    return df

# Generate and save the dataset
if __name__ == "__main__":
    print("Generating synthetic customer transaction dataset...")
    df = generate_transaction_data(500)
    
    # Save to CSV
    df.to_csv('customer_transactions.csv', index=False)
    print(f"Dataset generated successfully!")
    print(f"Shape: {df.shape}")
    print(f"\nFirst few rows:")
    print(df.head())
    print(f"\nDataset saved as 'customer_transactions.csv'")
