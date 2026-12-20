# 🏥 Medical Camp Registration Portal

A responsive web-based application developed using **Python, Flask, SQLite, HTML5, CSS3, and JavaScript** to simplify medical camp registration and participant management.

The portal allows users to explore available medical camps, register as participants, and receive registration confirmation. It also provides an admin dashboard to manage and view registered participants.

---

## 📌 Project Overview

The Medical Camp Registration Portal is designed to make medical camp registration easier, faster, and more organised.

It provides a simple user interface for participants and a secure admin login system for viewing registration records.

## ✨ Key Features

### 👥 User Features
- Responsive and user-friendly homepage.
- View available medical camps.
- Explore camp details and information.
- Register for medical camps.
- Input validation for registration forms.
- Registration confirmation message.
- Contact and information page.

### 🔐 Admin Features
- Admin login authentication.
- Admin dashboard.
- View all registered participants.
- Display participant details:
  - Participant ID
  - Full Name
  - Age
  - Contact Number
  - Selected Medical Camp
  - Registration Date and Time (IST)
- Chronological registration display, with the newest registration at the bottom.
- Admin logout functionality.

### 📱 Additional Features
- Responsive desktop and mobile layouts.
- Mobile-friendly navigation menu.
- SQLite database integration.
- Error handling for invalid requests and database operations.
- Consistent UI design across pages.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework |
| SQLite | Database management |
| HTML5 | Website structure |
| CSS3 | Styling and responsive design |
| JavaScript | Client-side interactions |
| Jinja2 | Dynamic HTML templating |
| VS Code | Development environment |

---

## 📂 Project Structure

```text
Medical Camp Registration Portal/
│
├── app.py
├── medical_camp.db
├── requirements.txt
├── .gitignore
├── README.md
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── camps.html
│   ├── registration.html
│   ├── contact.html
│   ├── 404.html
│   ├── admin_login.html
│   └── admin_dashboard.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   │
│   ├── js/
│   │   └── script.js
│   │
│   └── images/
│
└── documentation/
    ├── level-1/
    ├── level-2/
    ├── level-3/
    ├── level-4/
    └── level-5/
        ├── screenshots/
        └── level-5-report.md
```

---

## ⚙️ Installation and Setup

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/Mausamchaturvedi/Medical-Camp-Registration-Portal.git
```

### 2. Navigate to the Project Folder

```bash
cd "Medical Camp Registration Portal"
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
python app.py
```

### 7. Open in Browser

Visit:

```text
http://127.0.0.1:5000/
```

The SQLite database is initialised automatically when the application starts.

---

## 🔑 Admin Dashboard

The admin dashboard provides access to participant registration records.

**Admin Login URL:**

```text
http://127.0.0.1:5000/admin/login
```

Configure your admin username and password using environment variables:

- `ADMIN_USERNAME`
- `ADMIN_PASSWORD`

Also configure a strong `SECRET_KEY` before deployment. Do not publish actual credentials or secret keys in the repository.

---

## 🗄️ Database Information

The project uses **SQLite** to store participant registration information.

### Participants Table

| Column | Description |
|---|---|
| id | Unique participant ID |
| name | Participant's full name |
| age | Participant's age |
| contact | Contact number |
| camp | Selected medical camp |
| registered_at | Registration date and time |

Participant records are retrieved and displayed in the admin dashboard.

---

## 📸 Project Screenshots

The project screenshots and documentation are organised inside:

```text
documentation/
```

Each project level has its own documentation and screenshots.

- Level 1 – Basic website structure
- Level 2 – Medical camp details
- Level 3 – Registration functionality
- Level 4 – Database and admin dashboard
- Level 5 – Final UI improvements and testing

Refer to the level-wise reports for the complete implementation and screenshots.

---

## 🧪 Testing

The following application features were tested successfully:

- Homepage and navigation links.
- Camp details page.
- Registration form validation.
- Successful registration submission.
- Participant data storage in SQLite.
- Admin login authentication.
- Admin dashboard and participant records.
- Registration date and time in IST.
- Chronological registration ordering.
- Admin logout.
- Responsive desktop and mobile layouts.

**Testing Status:** All performed tests passed successfully.

---

## 🚀 Future Enhancements

Potential improvements for future versions include:

- Email confirmation after registration.
- Search and filter participants.
- Export participant records to CSV or Excel.
- Edit and delete participant records.
- Password hashing and enhanced authentication.
- Deployment to a cloud hosting platform.
- Additional admin management features.

---

## 🔒 Security Notes

- Keep secret keys and administrator credentials outside the source code.
- Do not commit private credentials or production database records.
- Disable Flask debug mode in production.
- Use HTTPS and a production-ready WSGI server when deploying.
- Restrict access to participant information.

---

## 👩‍💻 Developer

**Project:** Medical Camp Registration Portal  
**Category:** Web Development  
**Backend:** Python & Flask  
**Database:** SQLite  
**Frontend:** HTML, CSS & JavaScript

---

## 📄 Project Documentation

This project was developed and documented in five progressive levels, covering the initial website structure, camp listings, registration functionality, database integration, admin dashboard, UI improvements, and final testing.

---

⭐ If you find this project useful, consider giving the repository a star!

**Thank you for visiting the Medical Camp Registration Portal repository.**
