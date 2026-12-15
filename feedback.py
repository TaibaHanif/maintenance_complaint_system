from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from db import get_db

feedback_bp = Blueprint('feedback', __name__)

@feedback_bp.route('/feedback/<int:complaint_id>', methods=['GET', 'POST'])
def give_feedback(complaint_id):
    # 1. Login check
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))

    db = get_db()
    user_id = session['user_id']

    # 2. Complaint nikalo
    result = db.table('complaints').select('*').eq('id', complaint_id).execute()
    if not result.data:
        flash('Complaint not found!')
        return redirect(url_for('views.my_complaints'))

    complaint = result.data[0]

    # 3. Rule 1: Sirf owner de sakta hai
    if complaint['user_id'] != user_id:
        flash('You cannot give feedback for this complaint!')
        return redirect(url_for('views.my_complaints'))

    # 4. Rule 2: Sirf Resolved wali pe
    if complaint['status'] != 'Resolved':
        flash('Feedback only for Resolved complaints!')
        return redirect(url_for('views.my_complaints'))

    # 5. Rule 3: Ek baar hi
    if complaint.get('feedback'):
        flash('You already gave feedback!')
        return redirect(url_for('views.my_complaints'))

    # 6. Form submit hua hai?
    if request.method == 'POST':
        rating = request.form.get('rating')
        comment = request.form.get('feedback')

        if not rating or int(rating) < 1 or int(rating) > 5:
            flash('Please select rating 1 to 5')
            return render_template('feedback.html', complaint=complaint)

        # Database mein save karo
        db.table('complaints').update({
            'rating': int(rating),
            'feedback': comment
        }).eq('id', complaint_id).execute()

        flash('Thank you for your feedback!')
        return redirect(url_for('views.my_complaints'))

    # 7. Pehli baar page khula hai to form dikhao
    return render_template('feedback.html', complaint=complaint)