import os
from dotenv import load_dotenv
from supabase import create_client

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_SECRET_KEY")

if not url or not key:
    raise ValueError("SUPABASE_URL and SUPABASE_SECRET_KEY must be set in .env file")

supabase = create_client(url, key)

def get_db():
    return supabase

def add_history(complaint_id, old_status, new_status, changed_by):
    data = {
        "complaint_id": complaint_id,
        "old_status": old_status,
        "new_status": new_status,
        "changed_by": changed_by
    }
    result = supabase.table("status_history").insert(data).execute()
    return result

