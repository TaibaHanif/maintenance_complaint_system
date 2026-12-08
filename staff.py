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
    staff_id = session.get("user_id")

    complaint = db.execute(
        "SELECT * FROM complaints WHERE id = ?", (id,)
    ).fetchone()

    # CHECK 1: Ye complaint meri hai ya nahi?
    if not complaint or complaint["assigned_to"] != staff_id:
        flash("You are not allowed to update this complaint!", "danger")
        return redirect(url_for("staff.staff_complaints"))

    if request.method == "POST":
        new_status = request.form.get("status")
        old_status = complaint["status"]

        # CHECK 2: Assigned se seedha Completed/Resolved mana hai
        if old_status == "Assigned" and new_status in ["Completed", "Resolved"]:
            flash("You cannot skip directly from Assigned to Resolved! First mark it In Progress.", "danger")
            return redirect(url_for("staff.update_status", id=id))

        db.execute(
            "UPDATE complaints SET status = ? WHERE id = ?", (new_status, id)
        )
        db.commit()

        add_history(id, old_status, new_status, staff_id)

        flash("Status updated successfully!", "success")
        return redirect(url_for("staff.staff_complaints"))

    return render_template("update_status.html", complaint=complaint)