from db import supabase

print("Testing...")
result = supabase.table("complaints").select("*").limit(1).execute()
print("Ho gaya! Connect ho gaya!")
print(result)