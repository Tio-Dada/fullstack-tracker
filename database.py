import sqlite3

DATABASE_NAME = "tracker.db"

def get_db_connection():
    """Establishes connection and configures rows to be accessible as dict-like objects."""
    conn = sqlite3.connect(DATABASE_NAME)
    conn.row_factory = sqlite3.Row  # Allows accessing columns by name: row['title']
    return conn

def init_db():
    """Creates tables if they do not already exist."""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # CHALLENGE: Write the SQL query to create the 'tasks' table
    # Columns needed:
    # 1. id: INTEGER, PRIMARY KEY, AUTOINCREMENT
    # 2. title: TEXT, NOT NULL
    # 3. category: TEXT, NOT NULL
    # 4. status: TEXT, DEFAULT 'Pending'
    # 5. created_at: TIMESTAMP, DEFAULT CURRENT_TIMESTAMP
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            -- Fill in your column definitions here
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            category TEXT NOT NULL,
            status TEXT DEFAULT 'Pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    conn.commit()
    conn.close()
    print("Database initialized successfully!")

if __name__ == "__main__":
    init_db()