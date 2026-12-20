# Medical Camp Registration Portal
## Level 4 – Database Integration and Admin Dashboard

**Project Name:** Medical Camp Registration Portal  
**Level:** Level 4  
**Technology Stack:** Python, Flask, SQLite, HTML5, CSS3, JavaScript  
**Development Environment:** Visual Studio Code  

---

## 1. Introduction

Level 4 focuses on database integration and administrator functionality in the Medical Camp Registration Portal.

The application stores participant registration details in an SQLite database and provides an administrator dashboard to retrieve and view registered participants.

This level makes the application more practical by introducing persistent data storage and administrative management.

## 2. Objectives

- Integrate an SQLite database with the Flask application.
- Store participant registration information.
- Retrieve registered participant records.
- Develop an administrator dashboard.
- Implement admin login and logout functionality.
- Display the total number of registrations.
- Display registration date and time in Indian Standard Time (IST).
- Handle database errors appropriately.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| SQLite | Database management |
| HTML5 | Webpage structure |
| CSS3 | Styling and responsive design |
| JavaScript | Frontend interactions |
| Jinja2 | Dynamic HTML rendering |
| Visual Studio Code | Development environment |

## 4. Database Implementation

The project uses SQLite as its database management system.

**Database Name:** `medical_camp.db`

**Table Name:** `participants`

The participants table contains the following fields:

| Field Name | Data Type | Description |
|---|---|---|
| id | INTEGER | Unique participant ID |
| name | TEXT | Participant name |
| age | INTEGER | Participant age |
| contact | TEXT | Contact number |
| camp | TEXT | Selected medical camp |
| registered_at | TIMESTAMP | Registration date and time |

The database table is automatically created when the application initializes the database.

## 5. Participant Data Storage

When a participant submits the registration form:

1. The application receives the submitted information.
2. The backend validates the entered details.
3. Valid information is inserted into the SQLite database.
4. The database stores the participant record.
5. The application displays a successful registration confirmation.

The stored information remains available even after the application is restarted.

## 6. Admin Authentication

An administrator can access the dashboard through the admin login page.

The authentication system includes:

- Admin username and password verification.
- Session-based login functionality.
- Protected admin dashboard.
- Unauthorized access prevention.
- Admin logout functionality.

Users who are not logged in as administrators are redirected to the login page when attempting to access the dashboard.

## 7. Admin Dashboard

The Admin Dashboard allows the administrator to view registered medical camp participants.

The dashboard displays:

- Total number of registrations.
- Participant ID.
- Participant name.
- Age.
- Contact number.
- Selected medical camp.
- Registration date and time in IST.

The participant records are retrieved directly from the SQLite database and displayed in a structured table.

## 8. Date and Time Management

The application displays participant registration timestamps in Indian Standard Time (IST).

The dashboard presents the date and time in a readable format.

**Example Display Format:**

`20 December 2026, 12:27:19 AM IST`

This makes it easier for the administrator to identify when each participant completed registration.

## 9. Error Handling

Basic error handling is implemented to improve application reliability.

The application handles:

- Invalid admin login credentials.
- Unauthorized dashboard access.
- Database connection or query errors.
- Missing or invalid registration information.

## 10. Project Screenshots

The following screenshots demonstrate the implementation and testing of Level 4.

### 10.1 Admin Login Page

[![Admin Login Page](screenshots/01-admin-login.png)](screenshots/01-admin-login.png)

### 10.2 Admin Dashboard

[![Admin Dashboard](screenshots/02-admin-dashboard.png)](screenshots/02-admin-dashboard.png)

### 10.3 Registered Participants

[![Registered Participants](screenshots/03-registered-participants.png)](screenshots/03-registered-participants.png)

### 10.4 Registration Date and Time in IST

[![Registration Date and Time IST](screenshots/04-registration-date-time-ist.png)](screenshots/04-registration-date-time-ist.png)

### 10.5 Multiple Participant Records

[![Multiple Participant Records](screenshots/05-multiple-participants.png)](screenshots/05-multiple-participants.png)

### 10.6 Admin Dashboard – Mobile View

[![Admin Dashboard Mobile View](screenshots/06-admin-mobile-view.png)](screenshots/06-admin-mobile-view.png)

### 10.7 Admin Logout

[![Admin Logout](screenshots/07-admin-logout.png)](screenshots/07-admin-logout.png)

## 11. Testing Results

| Test Case | Expected Result | Status |
|---|---|---|
| Admin login with valid credentials | Admin dashboard opens | Passed |
| Admin login with invalid credentials | Error message is displayed | Passed |
| Access dashboard without login | Redirects to admin login | Passed |
| Submit participant registration | Data is saved in SQLite | Passed |
| Retrieve participant records | Records are displayed | Passed |
| Display total registrations | Correct registration count appears | Passed |
| Display registration timestamp | Date and time appear in IST | Passed |
| Admin logout | Admin session ends | Passed |

*Note: Testing statuses should reflect the tests actually performed.*

## 12. Outcome

After completing Level 4, the Medical Camp Registration Portal supports:

- Persistent participant data storage.
- SQLite database integration.
- Dynamic retrieval of participant records.
- Administrator login and logout.
- Protected admin dashboard.
- Total registration count.
- IST-based registration timestamps.
- Basic database error handling.

## 13. Conclusion

Level 4 successfully introduces database integration and administrator functionality into the Medical Camp Registration Portal.

The application can now store participant information, retrieve registration records, and display them through a protected admin dashboard.

This level establishes the database and administration foundation required for the final project.

## 14. Next Level – Level 5

Level 5 will focus on:

- Final user interface improvements.
- Responsive design verification.
- Complete application testing.
- Navigation and form verification.
- Error handling improvements.
- Deployment preparation.
- Final project presentation.