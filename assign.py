from flask import Blueprint, render_template, request, redirect
from db import get_db, add_history

assign_bp = Blueprint('assign', __name__)

@assign_bp.route('/admin/assign/<int:id>', methods=['GET', 'POST'])
def assign_complaint(id):
    db = get_db()

    # 1. Complaint find karo - Supabase style
    result = db.table("complaints").select("*").eq("id", id).execute()
    if not result.data:
        return "Complaint not found", 404
    complaint = result.data[0]

    # 2. Agar Admin ne form submit kiya hai
    if request.method == 'POST':
        staff_id = request.form['staff_id']
        old_status = complaint["status"]

        # 3. Complaint ko staff ko assign karo
        db.table("complaints").update({
            "assigned_to": staff_id,
            "status": "Assigned"
        }).eq("id", id).execute()

        # 4. History me save karo - Pending -> Assigned
        add_history(id, old_status, "Assigned", "admin")

        return redirect('/admin/dashboard')

    # 5. Agar sirf page kholna hai to staff ki list dikhao
    staff_result = db.table("users").select("*").eq("role", "staff").execute()
    staff_list = staff_result.data

    return render_template('assign.html', complaint=complaint, staff=staff_list)