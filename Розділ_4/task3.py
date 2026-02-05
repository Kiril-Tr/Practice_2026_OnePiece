import os
from dotenv import load_dotenv

load_dotenv()

print("--- SECRET CONFIGURATION ---")
print(f"Database URL: {os.getenv('DB_URL')}")
print(f"API Key: {os.getenv('API_KEY')}")