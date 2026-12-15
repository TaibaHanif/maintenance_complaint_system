
from db import supabase

try:
    response = supabase.table("complaints").select("*").limit(1).execute()

    print("Supabase connection successful!")
    print("Database query executed successfully.")

except Exception as e:
    print("Connection test failed:")
    print(e)
