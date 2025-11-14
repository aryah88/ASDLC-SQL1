import os
import pandas as pd
from sqlalchemy import create_engine
from database import create_database

def load_data_to_db():
    """Load CSV data into SQLite database."""
    # Create database and get engine
    engine = create_database()
    
    # Get the project root directory
    project_root = os.path.dirname(os.path.dirname(__file__))
    data_dir = os.path.join(project_root, 'data')
    
    # Load and insert data for each CSV file
    csv_files = {
        'customers': 'customers.csv',
        'products': 'products.csv',
        'categories': 'categories.csv',
        'orders': 'orders.csv',
        'order_items': 'order_items.csv'
    }
    
    for table_name, file_name in csv_files.items():
        file_path = os.path.join(data_dir, file_name)
        if os.path.exists(file_path):
            try:
                df = pd.read_csv(file_path)
                df.to_sql(table_name, engine, if_exists='append', index=False)
                print(f"Loaded {len(df)} records into {table_name}")
            except Exception as e:
                print(f"Error loading {file_name}: {str(e)}")
        else:
            print(f"Warning: {file_name} not found, skipping...")

if __name__ == "__main__":
    load_data_to_db()
