import sqlite3
import os
print('this is the current path',os.getcwd())
def create_store_database():
    try:
        current_dir=os.path.dirname(os.path.abspath(__file__))
        db_path= os.path.join(current_dir,'store.db')
        print(f"file is loading {db_path}")

        conn = sqlite3.connect('store.db')
        cursor = conn.cursor()
        cursor.execute('''
    CREATE TABLE IF NOT EXISTS products
                  (
                  id INTEGER PRIMARY KEY,
                  name TEXT NOT NULL,
                  price REAL,
                  stock INTEGER
                  )
    ''')
        cursor.execute('''
    CREATE TABLE IF NOT EXISTS sales (
                   sale_id INTEGER,
    KEY,
                   product_id INTEGER,
                   quantity INTEGER,
                   sale_date DATE,
                   FOREIGN KEY (product_id)
    REFERENCES products (id)
                   )

    ''')
        sample_products = [(1,'laptop','electronics',1200.0),
                       (2,'mouse','electronics',25.0),
                       (3,'keybord','electronics',45.0),
                       (4,'office chair','furniture',150.0)]
        sample_sales = [
        (1,1,2,'2024-01-10'),
        (2,2,5,'2024-01-12'),
        (3,1,1,'2024-01-15'),
        (4,4,3,'2024-01-20')
        ]
        cursor.executemany('INSERT OR IGNORE INTO products VALUES (?,?,?,?)',sample_products)
        cursor.executemany('INSERT OR IGNORE INTO sales VALUES (?,?,?,?)',sample_sales)
        
        conn.commit()
        conn.close()
        if os.path.exists(db_path):
            print('success')
        else:
            print('not success')
    except Exception as e :
        print(f'error:{e}')
create_store_database()

    