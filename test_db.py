import traceback
import sys
from app.database import engine

def test_connection():
    try:
        print("Testing DB connection...")
        with engine.connect() as conn:
            print("Successfully connected!")
            sys.exit(0)
    except Exception as e:
        print("Failed to connect:")
        print(traceback.format_exc())
        sys.exit(1)

if __name__ == "__main__":
    test_connection()
