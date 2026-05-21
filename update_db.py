import sys
import os

# Add current directory to path so we can import app
sys.path.append(os.getcwd())

from app import app, db
from sqlalchemy import text

with app.app_context():
    with db.engine.connect() as conn:
        try:
            # Check if columns exist first might be better but try-except is also fine
            conn.execute(text("ALTER TABLE kullanici ADD COLUMN yasakli_mi BOOLEAN DEFAULT 0"))
            print("yasakli_mi column added.")
        except Exception as e:
            print(f"yasakli_mi error: {e}")
            
        try:
            conn.execute(text("ALTER TABLE kullanici ADD COLUMN yasak_nedeni VARCHAR(255)"))
            print("yasak_nedeni column added.")
        except Exception as e:
            print(f"yasak_nedeni error: {e}")
        
        conn.commit()
        print("Database update process finished.")
