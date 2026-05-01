import sqlite3
import os

db_path = 'db.sqlite3'

def view_data():
    if not os.path.exists(db_path):
        print(f"Error: {db_path} not found!")
        return

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Get all application tables
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = [t[0] for t in cursor.fetchall() if t[0].startswith('api_')]

    print("--- Sanctuary Travels Database Entries ---\n")
    
    for table in tables:
        display_name = table.replace('api_', '').upper()
        print(f"================ {display_name} ================")
        try:
            cursor.execute(f"SELECT * FROM {table}")
            rows = cursor.fetchall()
            
            # Get column names
            cursor.execute(f"PRAGMA table_info({table})")
            cols = [c[1] for c in cursor.fetchall()]
            
            if not rows:
                print(" (No entries yet)\n")
            else:
                # Print header
                header = " | ".join(cols)
                print(header)
                print("-" * len(header))
                # Print rows
                for row in rows:
                    print(" | ".join(str(val) for val in row))
                print("\n")
        except Exception as e:
            print(f" Error reading table {table}: {e}\n")
            
    conn.close()

if __name__ == "__main__":
    view_data()
