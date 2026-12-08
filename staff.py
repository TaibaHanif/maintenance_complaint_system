from flask import Blueprint, render_template, session, redirect, url_for, request, flash
from access import login_required, role_required
from database import get_db, add_history

staff_bp = Blueprint("staff", __name__)

# 1. Staff ko uski complaints dikhana
@staff_bp.route("/staff/complaints")
@login_required
@role_required("staff")
def staff_complaints():
    staff_id = session.get("user_id")
    
    db = get_db()
    complaints = db.execute(
        "SELECT * FROM complaints WHERE assigned_to = ?", (staff_id,)
    ).fetchall()
    
    return render_template("staff_complaints.html", complaints=complaints)

# 2. Kisi ek complaint ka status update karna
@staff_bp.route("/staff/update/<int:id>", methods=["GET", "POST"])
@login_required
@role_required("staff")
def update_status(id):
    db = get_db()

    if request.method == "POST":
        new_status = request.form.get("status")
        
        # Purana status nikalo
        old = db.execute(
            "SELECT status FROM complaints WHERE id = ?", (id,)
        ).fetchone()
        old_status = old["status"]

        # Naya status save karo
        db.execute(
            "UPDATE complaints SET status = ? WHERE id = ?", (new_status, id)
        )
        db.commit()

        # History me likh do - kisne kab badla
        add_history(id, old_status, new_status, session.get("user_id"))

        flash("Status updated successfully!", "success")
        return redirect(url_for("staff.staff_complaints"))

    complaint = db.execute(
        "SELECT * FROM complaints WHERE id = ?", (id,)
    ).fetchone()
    
    return render_template("update_status.html", complaint=complaint)