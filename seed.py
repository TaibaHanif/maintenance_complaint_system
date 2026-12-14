from db import get_db
from werkzeug.security import generate_password_hash

supabase = get_db()

# 1. Create sample users
users = [
    {
        "name": "Admin",
        "email": "admin@example.com",
        "password_hash": generate_password_hash("Admin123"),
        "role": "admin"
    },
    {
        "name": "Staff One",
        "email": "staff1@example.com",
        "password_hash": generate_password_hash("Staff123"),
        "role": "staff"
    },
    {
        "name": "Staff Two",
        "email": "staff2@example.com",
        "password_hash": generate_password_hash("Staff123"),
        "role": "staff"
    },
    {
        "name": "Student",
        "email": "student@example.com",
        "password_hash": generate_password_hash("Student123"),
        "role": "user"
    }
]

user_ids = {}

for user in users:
    existing = (
        supabase.table("users")
        .select("id")
        .eq("email", user["email"])
        .execute()
    )

    if existing.data:
        user_ids[user["email"]] = existing.data[0]["id"]
        print(user["email"], "already exists")
    else:
        result = supabase.table("users").insert(user).execute()
        user_ids[user["email"]] = result.data[0]["id"]
        print(user["email"], "inserted successfully")


# 2. Create a sample complaint
student_id = user_ids["student@example.com"]

complaint = {
    "user_id": student_id,
    "category": "Electrical",
    "building": "Block A",
    "room": "101",
    "description": "Classroom light is not working",
    "priority": "Medium",
    "status": "Pending"
}

result = (
    supabase.table("complaints")
    .insert(complaint)
    .execute()
)

print("Sample complaint inserted successfully!")
print(result.data)