import os
import time
import json
import requests
import psycopg2
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("COMPANIES_HOUSE_API_KEY")
BASE_URL = "https://api.company-information.service.gov.uk/search/companies"



SEARCH_TERMS = ["technology", "consulting", "trading", "services", "limited","group",
          	 "solutions", "construction", "retail", "manufacturing",
                "media", "logistics", "finance", "design", "health"]

def get_db_connection():
    return psycopg2.connect(
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT")
    )

def fetch_companies(search_term, start_index=0, items_per_page=100):
    params = {
        "q": search_term,
        "items_per_page": items_per_page,
        "start_index": start_index
    }
    response = requests.get(BASE_URL, auth=(API_KEY, ""), params=params)
    
    if response.status_code == 200:
        return response.json().get("items", [])
    else:
        print(f"⚠️ Error fetching '{search_term}': {response.status_code}")
        return []

def save_to_db(companies, conn):
    cur = conn.cursor()
    inserted = 0
    
    for company in companies:
        address = company.get("address", {})
        cur.execute("""
            INSERT INTO raw_companies 
            (company_number, company_name, company_status, company_type, 
             date_of_creation, address_line_1, locality, postal_code, 
             sic_codes, raw_json)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
 ON CONFLICT (company_number) DO NOTHING
        """, (
            company.get("company_number"),
            company.get("title"),
            company.get("company_status"),
            company.get("company_type"),
            company.get("date_of_creation"),
            address.get("address_line_1"),
            address.get("locality"),
            address.get("postal_code"),
            json.dumps(company.get("sic_codes", [])),
            json.dumps(company)
        ))
        inserted += 1
    conn.commit()
    cur.close()
    return inserted

def main():
    conn = get_db_connection()
    total_inserted = 0
    
    for term in SEARCH_TERMS:
        print(f"🔍 Searching for: '{term}'")
        
 
        for page in range(10):
            start_index = page * 100
            companies = fetch_companies(term, start_index=start_index)
            
            if not companies:
                break
            
            inserted = save_to_db(companies, conn)
            total_inserted += inserted
            print(f"   ✅ Page {page+1}: inserted {inserted} companies")
            

            time.sleep(0.5)
    
    conn.close()
    print(f"\n🎉 DONE. Total companies inserted: {total_inserted}")

if __name__ == "__main__":
    main()
