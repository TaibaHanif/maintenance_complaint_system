from flask import Blueprint, render_template, session, request
from access import login_required, role_required
from database import get_db

views_bp = Blueprint("views", __name__)

# FR-03: My Complaints - for normal user
@views_bp.route("/my-complaints")
@login_required
def my_complaints():
    user_id = session.get("user_id")
    db = get_db()
    complaints = db.execute(
        "SELECT * FROM complaints WHERE user_id = ? ORDER BY created_at DESC",
        (user_id,)
    ).fetchall()
    return render_template("my_complaints.html", complaints=complaints)

# FR-04: Admin View + Filter - for admin only
@views_bp.route("/admin/complaints")
@login_required
@role_required("admin")
def admin_complaints():
    category = request.args.get("category", "")
    status = request.args.get("status", "")

    db = get_db()

    query = "SELECT * FROM complaints WHERE 1=1"
    params = []

    if category:
        query += " AND category = ?"
        params.append(category)
    if status:
        query += " AND status = ?"
        params.append(status)

    query += " ORDER BY created_at DESC"
    complaints = db.execute(query, params).fetchall()
    return render_template("admin_complaints.html", complaints=complaints, category=category, status=status)