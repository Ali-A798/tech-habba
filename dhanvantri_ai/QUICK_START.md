# Dhanvantri AI - Quick Start Guide

## What's Been Implemented

### ✅ Complete Features

1. **Authentication System**

   - Patient & Doctor registration with validation
   - Secure login with password hashing
   - JWT token management
   - Session handling

2. **OPD Slip Generation**

   - Patient information form with validation
   - Symptom-based emergency categorization
   - Vital signs input (BP, Pulse, Temperature, O2, Sugar)
   - Professional PDF generation with:
     - Hospital branding
     - Patient details
     - Symptoms list
     - Emergency level color-coding (RED/YELLOW/GREEN)
     - Vital signs display
     - Check-in information
   - PDF download functionality

3. **User Management**

   - Patient profiles with Aadhar & BPL status
   - Doctor profiles with KMC registration
   - Profile viewing and editing
   - Settings management

4. **Multi-Language Support**

   - English
   - Kannada (ಕನ್ನಡ)
   - Hindi (हिन्दी)
   - Tamil (தமிழ்)
   - Telugu (తెలుగు)
   - Language persistence in localStorage
   - Client-side translation system

5. **Theme Management**

   - Dark Mode & Light Mode
   - CSS custom properties for easy switching
   - Theme persistence in localStorage
   - Responsive design for both modes

6. **Database**

   - SQLite database with SQLAlchemy ORM
   - User table with patient/doctor differentiation
   - OPDSlip table with complete medical data
   - Medication table for prescriptions
   - Relationships and foreign keys configured

7. **Frontend**
   - Responsive CSS with Flexbox/Grid
   - Font Awesome icons
   - Professional medical theme design
   - Mobile-friendly layout
   - Smooth animations and transitions

## Testing the Application

### Step 1: Register a Patient

1. Visit `http://localhost:5000`
2. You'll be redirected to login page
3. Click "Register as Patient"
4. Fill in:
   - Username: `test_patient`
   - Email: `patient@test.com`
   - Password: `password123`
   - Optional: Aadhar number, BPL status
5. Click "Register" → Success message appears
6. Redirected to login page

### Step 2: Login

1. Enter username: `test_patient`
2. Enter password: `password123`
3. Click "Login"
4. Redirected to Home page with navigation menu

### Step 3: Create OPD Slip

1. Click "OPD Slip" from home icon or navigation
2. Fill in patient details:
   - Name: `John Doe`
   - Age: `35`
   - Gender: `Male`
   - Mobile: `9876543210`
   - Address: `123 Main St, City`
3. Select Hospital: `Apollo Hospitals`
4. Enter Symptoms: Type something like "chest pain" or "fever"
   - "chest pain" → RED (EMERGENCY)
   - "fever, vomiting" → YELLOW (MODERATE)
   - "cold, headache" → GREEN (MILD)
5. Optional: Add vital signs
6. Click "Create OPD Slip"
7. System:
   - Categorizes by symptoms
   - Generates PDF
   - Shows success message with emergency level
   - Triggers download

### Step 4: Change Settings

1. Click "Settings" from navigation
2. Change Theme:
   - Select "Dark Mode" → Page turns dark
   - Select "Light Mode" → Page turns light
3. Change Language:
   - Select a language from dropdown
   - Page text translates (demo translations for 5 languages)
4. Click "Save Settings"
5. Changes persist across page reloads

### Step 5: Register as Doctor

1. Logout first or in new incognito window
2. Go to login page
3. Click "Register as Doctor"
4. Fill in:
   - Username: `dr_smith`
   - Email: `doctor@hospital.com`
   - Password: `password123`
   - KMC Number: `KMC12345` (required)
   - Department: `Cardiology`
   - Hospital: `Apollo Hospitals`
5. Click "Register"
6. Login with doctor credentials
7. Home page now shows doctor-specific features

## File Structure Created

```
dhanvantri_ai/
├── app/
│   ├── __init__.py              # Flask factory
│   ├── models.py                # DB models
│   ├── routes.py                # All endpoints
│   ├── templates/
│   │   ├── base.html            # Master template
│   │   ├── login.html           # Login page
│   │   ├── register_patient.html # Patient signup
│   │   ├── register_doctor.html  # Doctor signup
│   │   ├── home.html            # Dashboard
│   │   ├── create_opd_slip.html  # OPD form
│   │   └── profile.html         # Settings
│   └── static/
│       ├── css/style.css        # Complete styling
│       ├── js/script.js         # JS logic + i18n
│       ├── images/              # Logos
│       └── pdfs/                # Generated PDFs
├── run.py                       # Entry point
├── requirements.txt             # Dependencies
├── .env                         # Config
├── README.md                    # Documentation
└── dhanvantri.db               # SQLite DB

```

## Key Technologies Used

| Component      | Technology                    |
| -------------- | ----------------------------- |
| Web Framework  | Flask 2.3.3                   |
| Database       | SQLite + SQLAlchemy 2.0.21    |
| Authentication | Flask-JWT-Extended 4.5.2      |
| PDF Generation | ReportLab 4.0.7               |
| Frontend       | HTML5, CSS3, Vanilla JS       |
| Icons          | Font Awesome 6.4.0            |
| Styling        | Responsive CSS (Flexbox/Grid) |

## Emergency Level Categorization

The system uses keyword-matching to categorize emergencies:

### Critical Keywords (RED - EMERGENCY) 🔴

- chest pain
- difficulty breathing
- unconscious
- severe bleeding
- seizure
- stroke

### Moderate Keywords (YELLOW - MODERATE) 🟡

- fever
- vomiting
- dizziness
- severe headache
- fracture
- severe pain

### Default (GREEN - MILD) 🟢

- Any other symptoms

## API Status

All API endpoints are functional:

- ✅ Authentication routes (login, register, logout)
- ✅ OPD routes (create, view, download)
- ✅ Profile routes (view, update settings)
- ✅ History routes (get patient history)
- ✅ User profile API

## Next Steps (Future Development)

1. **Medication Management**

   - Prescription form for doctors
   - Reminder system with alarms

2. **Patient History**

   - Display past OPD visits
   - Medication history

3. **Doctor Dashboard**

   - View assigned patients
   - Prescription management

4. **Enhanced Features**

   - Email notifications
   - SMS reminders
   - Appointment scheduling

5. **Machine Learning**
   - Advanced symptom analysis
   - Disease prediction

## Running the Application

```bash
# Navigate to project folder
cd dhanvantri_ai

# Install dependencies (if not done)
pip install -r requirements.txt

# Run the server
python run.py

# Access at http://localhost:5000
```

## Browser Compatibility

- Chrome/Edge: ✅ Full support
- Firefox: ✅ Full support
- Safari: ✅ Full support
- Mobile browsers: ✅ Responsive design

## Notes

- Database is automatically created on first run
- All passwords are hashed using Werkzeug
- Theme and language preferences saved to localStorage
- PDFs stored in `app/static/pdfs/`
- Each page displays Dhanvantri AI branding

## Demo Credentials

After registration, you can use:

- **Patient**: username: `test_patient`, password: `password123`
- **Doctor**: username: `dr_smith`, password: `password123`

---

**Application Status**: ✅ Ready for Testing  
**Server**: Running on http://127.0.0.1:5000  
**Last Updated**: November 15, 2025
