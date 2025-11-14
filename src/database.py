import os
import sqlite3
from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String, Float, Date, ForeignKey

def create_database():
    """Create SQLite database and tables."""
    # Create SQLite database in the project root
    db_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'ecommerce.db')
    engine = create_engine(f'sqlite:///{db_path}')
    metadata = MetaData()

    # Define tables
    customers = Table('customers', metadata,
        Column('customer_id', Integer, primary_key=True),
        Column('name', String),
        Column('email', String, unique=True),
        Column('join_date', Date)
    )

    categories = Table('categories', metadata,
        Column('category_id', Integer, primary_key=True),
        Column('name', String)
    )

    products = Table('products', metadata,
        Column('product_id', Integer, primary_key=True),
        Column('name', String),
        Column('price', Float),
        Column('category_id', None, ForeignKey('categories.category_id')),
        Column('stock_quantity', Integer)
    )

    orders = Table('orders', metadata,
        Column('order_id', Integer, primary_key=True),
        Column('customer_id', None, ForeignKey('customers.customer_id')),
        Column('order_date', Date),
        Column('total_amount', Float)
    )

    order_items = Table('order_items', metadata,
        Column('order_item_id', Integer, primary_key=True),
        Column('order_id', None, ForeignKey('orders.order_id')),
        Column('product_id', None, ForeignKey('products.product_id')),
        Column('quantity', Integer),
        Column('price_at_purchase', Float)
    )

    # Create all tables
    metadata.create_all(engine)
    print(f"Database created at {db_path}")
    return engine

if __name__ == "__main__":
    create_database()
