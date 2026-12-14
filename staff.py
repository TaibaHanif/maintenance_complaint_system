from db import get_db, add_history

# Allowed status changes ONLY
# Assigned -> In Progress
# In Progress -> Resolved
ALLOWED_TRANSITIONS = {
    "Assigned": "In Progress",
    "In Progress": "Resolved"
}

def get_staff_complaints(staff_id):
    """Staff can ONLY see their own complaints, not other staff's."""
    db = get_db()
    result = db.table("complaints") \
        .select("*") \
        .eq("assigned_to", staff_id) \
        .execute()
    return result.data

def get_one_complaint(complaint_id, staff_id):
    """Get one complaint, but only if it belongs to this staff."""
    db = get_db()
    result = db.table("complaints") \
        .select("*") \
        .eq("id", complaint_id) \
        .eq("assigned_to", staff_id) \
        .execute()
    if result.data:
        return result.data[0]
    return None

def update_status(complaint_id, new_status, staff_id):
    """Update status with all rules."""
    db = get_db()

    # 1. Check complaint exists AND belongs to this staff
    complaint = get_one_complaint(complaint_id, staff_id)
    if not complaint:
        return {"success": False, "error": "Complaint not found or not assigned to you"}

    old_status = complaint["status"]

    # 2. Check if this change is allowed
    # Reject all other status changes
    allowed_next = ALLOWED_TRANSITIONS.get(old_status)
    if allowed_next != new_status:
        return {
            "success": False,
            "error": f"Not allowed: {old_status} -> {new_status}. Only {old_status} -> {allowed_next} is allowed"
        }

    # 3. Update status in Supabase (No db.commit() needed)
    db.table("complaints") \
        .update({"status": new_status}) \
        .eq("id", complaint_id) \
        .execute()

    # 4. Record every successful change in status_history
    add_history(complaint_id, old_status, new_status, staff_id)

    return {"success": True, "old_status": old_status, "new_status": new_status}