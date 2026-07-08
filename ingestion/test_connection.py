import os
import requests
import psycopg2
from dotenv import load_dotenv

load_dotenv()

# Test 1: Companies House API
api_key = os.getenv("COMPANIES_HOUSE_API_KEY")
url = "https://api.company-information.service.gov.uk/search/companies?q=tesco"

response = requests.get(url, auth=(api_key, ""))

if response.status_code == 200:
    print("✅ API Connection: SUCCESS")
    print(f"   Sample result: {response.json()['items'][0]['title']}")
else:
    print(f"❌ API Connection: FAILED (status code: {response.status_code})")

# Test 2: PostgreSQL Connection
try:
    conn = psycopg2.connect(
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT")
    )
    print("✅ Database Connection: SUCCESS")
    conn.close()
except Exception as e:
    print(f"❌ Database Connection: FAILED ({e})")
