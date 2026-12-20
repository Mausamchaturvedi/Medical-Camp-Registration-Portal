
# Medical Camp Registration Portal
## Level 3 – Registration Form Implementation

### 1. Introduction
Level 3 focuses on developing a functional medical camp registration form using Flask, HTML and CSS.

### 2. Objectives
- Create a user-friendly registration form.
- Collect participant information.
- Allow users to select a medical camp.
- Validate submitted information.
- Display registration confirmation.

### 3. Technologies Used
- Python
- Flask Framework
- HTML5
- CSS3
- JavaScript
- Visual Studio Code

### 4. Registration Form Fields
1. Full Name
2. Age
3. Contact Number
4. Medical Camp Selection

### 5. Form Validation
The following validations were implemented and tested:

- All fields are required.
- Age must be between 1 and 120.
- Contact number must contain exactly 10 digits.
- A valid medical camp must be selected.
- Appropriate error messages are displayed for invalid submissions.

### 6. Registration Confirmation
After submitting valid information, the application displays:
- Registration Successful message.
- Participant name.
- Selected medical camp.
- Button to view other medical camps.

### 7. Project Screenshots

#### 7.1 Registration Form – Desktop
![Registration Form Desktop](screenshots/01-registration-form-desktop.png)

#### 7.2 Registration Form – Mobile
![Registration Form Mobile](screenshots/02-registration-form-mobile.png)

#### 7.3 Successful Registration
![Successful Registration](screenshots/03-successful-registration.png)

#### 7.4 Empty Form Validation
![Empty Form Validation](screenshots/04-empty-form-validation.png)

#### 7.5 Invalid Age Validation
![Invalid Age Validation](screenshots/05-invalid-age-validation.png)

#### 7.6 Invalid Contact Validation
![Invalid Contact Validation](screenshots/06-invalid-contact-validation.png)

### 8. Testing Results

| Test Case | Expected Result | Status |
|---|---|---|
| Open registration page | Form displayed | Passed |
| Submit empty form | Validation error | Passed |
| Enter invalid age | Age validation error | Passed |
| Enter invalid contact | Contact validation error | Passed |
| Submit valid details | Success confirmation | Passed |
| Mobile responsiveness | Responsive form | Passed |

### 9. Conclusion
Level 3 of the Medical Camp Registration Portal has been successfully implemented and tested. The registration form accepts participant details, validates user input and displays a confirmation message after successful submission.

Permanent participant data storage and administration features will be implemented in Level 4.
