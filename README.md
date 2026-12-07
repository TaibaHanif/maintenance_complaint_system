# University Maintenance Complaint Management System

A web-based system designed to help students and university staff report maintenance problems and track their progress.

## Project Overview

The University Maintenance Complaint Management System allows users to submit maintenance complaints online. Administrators can manage complaints and assign them to maintenance staff, while staff members can update complaint statuses.

## Objectives

- Make the complaint submission process easier.
- Help users track their complaints.
- Allow administrators to manage and assign complaints.
- Help maintenance staff update complaint progress.
- Improve communication and complaint management.

## Technologies Used

- **Programming Language:** Python
- **Backend Framework:** Flask
- **Database:** Supabase
- **Frontend:** HTML, CSS, Bootstrap
- **Version Control:** Git and GitHub

## User Roles

### 1. User
- Register and log in.
- Submit maintenance complaints.
- View submitted complaints.
- Track complaint status.
- Give feedback after resolution.

### 2. Admin
- View all complaints.
- Filter complaints by category and status.
- Assign pending complaints to staff.

### 3. Staff
- View complaints assigned to them.
- Update complaint status.
- Mark complaints as resolved.

## Main Features

- User Registration and Login
- Complaint Submission
- View My Complaints
- Admin Complaint Management
- Complaint Assignment
- Staff Status Updates
- User Feedback

## Complaint Status

A complaint follows this sequence:

**Pending → Assigned → In Progress → Resolved**

## Project Structure

```text
maintenance-complaint-system/
│
├── app.py
├── access.py
├── db.py
├── schema.sql
├── seed.py
├── auth.py
├── submit.py
├── views.py
├── feedback.py
├── assign.py
├── staff.py
│
├── templates/
│   ├── base.html
│   ├── register.html
│   ├── login.html
│   ├── submit.html
│   ├── my_complaints.html
│   ├── admin_complaints.html
│   ├── feedback.html
│   ├── assign.html
│   └── staff_complaints.html
│
├── static/
│   └── style.css
│
├── tests/
├── docs/
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/TaibaHanif/maintenance_complaint_system.git
```

2. Open the project folder:

```bash
cd maintenance_complaint_system
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

5. Install the required packages:

```bash
pip install -r requirements.txt
```

6. Run the Flask application (when the application setup is complete):

```bash
python app.py
```

7. Open the local address shown in the terminal in your browser.

## Project Status

**Currently in Development**

## Team

University Maintenance Complaint Management System — Student Project.