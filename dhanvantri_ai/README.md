# Dhanvantri AI - Medical OPD Management System

A comprehensive web-based application for managing hospital OPD (Out-Patient Department) operations with support for patient registration, OPD slip generation, medication management, and multilingual support.

## Features

### 1. **Authentication System**

- **Patient Registration**: Username, Email, Password, Optional Aadhar, BPL Status
- **Doctor Registration**: Username, Email, Password, KMC Registration Number, Department, Hospital
- **Secure Login**: JWT-based authentication with session management

### 2. **Home Screen**

- Navigation panel with icons for:
  - OPD Slip Creation
  - Medication Management
  - Patient History
  - Settings
- Quick statistics dashboard
- Profile and Settings access from top-right corner

### 3. **OPD Slip Generation**

- Patient Information Collection:
  - Name, Age, Gender, Mobile, Address
  - Aadhar Number
  - Nearby Hospital Selection
- Medical Information:
  - Symptom Selection/Input
  - Vital Signs (BP, Pulse, Temperature, O2, Sugar)
- **Automatic Emergency Categorization**:
  - 🔴 RED (EMERGENCY) - Critical symptoms
  - 🟡 YELLOW (MODERATE) - Moderate symptoms
  - 🟢 GREEN (MILD) - Mild symptoms
- **PDF Generation**: Professional OPD slip with:
  - Hospital details
  - Patient information
  - Symptoms list
  - Emergency level with color coding
  - Vital signs
  - Check-in information
- **Download & Share**: Download PDF and send to doctor

### 4. **Medication Management**

- Doctor can prescribe medications with:
  - Medicine name and dosage
  - Frequency (e.g., "3 times daily")
  - Timing (Before/After food)
  - Duration
  - Multiple reminder times
  - Notes/Instructions
- Medication reminders and alarm system

### 5. **Patient History**

- Complete medical history for each patient:
  - Past OPD visits
  - Previous medications
  - Medical records
  - Doctor can view and reference past data

### 6. **Settings & Profile**

- **Profile Section**:
  - Patient/Doctor details
  - Contact information
  - Medical credentials (for doctors)
- **Settings Section**:
  - **Theme Management**:
    - Dark Mode
    - Light Mode
  - **Language Support** (5 Languages):
    - English
    - Kannada (ಕನ್ನಡ)
    - Hindi (हिन्दी)
    - Tamil (தமிழ்)
    - Telugu (తెలుగు)

### 7. **Branding**

- Dhanvantri AI logo on all pages
- Consistent medical-themed design
- Professional styling

## Project Structure

```
dhanvantri_ai/
├── app/
│   ├── __init__.py              # Flask app factory
│   ├── models.py                # Database models (User, OPDSlip, Medication)
│   ├── routes.py                # All routes (auth, home, opd, medication, history, profile)
│   ├── templates/
│   │   ├── base.html            # Base template with header, nav, footer
│   │   ├── login.html           # Login page
│   │   ├── register_patient.html # Patient registration
│   │   ├── register_doctor.html  # Doctor registration
│   │   ├── home.html            # Home/Dashboard
│   │   ├── create_opd_slip.html  # OPD slip creation form
│   │   └── profile.html         # Profile & Settings
│   └── static/
│       ├── css/
│       │   └── style.css        # Responsive styling with dark mode
│       ├── js/
│       │   └── script.js        # Theme toggle, language switching, localization
│       ├── images/              # Logo and images
│       └── pdfs/                # Generated OPD slip PDFs
├── run.py                       # Flask application entry point
├── requirements.txt             # Python dependencies
├── .env                         # Environment variables
└── dhanvantri.db               # SQLite database (auto-generated)
```

## Technology Stack

### Backend

- **Framework**: Flask 2.3.3
- **Database**: SQLite with SQLAlchemy ORM
- **Authentication**: JWT (Flask-JWT-Extended)
- **PDF Generation**: ReportLab

### Frontend

- **HTML5/CSS3**: Responsive design with Flexbox/Grid
- **JavaScript**: Vanilla JS for interactivity
- **Icon Library**: Font Awesome 6.4.0
- **Theme Support**: CSS custom properties for dark/light modes
- **Localization**: Client-side translation system

### Database

- **User Model**: Patient and Doctor profiles
- **OPDSlip Model**: OPD records with symptoms and vitals
- **Medication Model**: Prescription tracking with reminders

## Installation & Setup

### Prerequisites

- Python 3.8+
- pip package manager

### Steps

1. **Clone/Extract Project**

   ```bash
   cd dhanvantri_ai
   ```

2. **Create Virtual Environment (Optional but Recommended)**

   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   # or
   source venv/bin/activate  # Linux/Mac
   ```

3. **Install Dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Set Environment Variables**

   - Update `.env` file with:
     ```
     FLASK_APP=run.py
     FLASK_ENV=development
     SECRET_KEY=your-secret-key
     JWT_SECRET_KEY=your-jwt-secret
     DATABASE_URL=sqlite:///dhanvantri.db
     ```

5. **Run Application**

   ```bash
   python run.py
   ```

6. **Access Application**
   - Open browser and navigate to: `http://localhost:5000`

## Usage Guide

### For Patients

1. **Register**

   - Click "Register as Patient"
   - Enter Username, Email, Password
   - Optional: Add Aadhar number and BPL status

2. **Create OPD Slip**

   - Click "OPD Slip" from home
   - Fill in medical details
   - Select nearby hospital
   - Enter symptoms
   - Submit to generate slip
   - Download PDF slip

3. **View Profile**
   - Access settings to update theme/language

### For Doctors

1. **Register**

   - Click "Register as Doctor"
   - Enter KMC Registration number (required)
   - Add department and hospital details

2. **View Patient History**

   - Click "History" to see patient records
   - Review past OPD visits
   - Check previous medications

3. **Prescribe Medication**
   - Select patient's OPD slip
   - Add medication details
   - Set timing and reminders
   - Save prescription

## Symptom Categorization

The system automatically categorizes patients based on symptoms:

### Emergency (RED 🔴)

- Chest pain
- Difficulty breathing
- Unconsciousness
- Severe bleeding
- Seizures

### Moderate (YELLOW 🟡)

- Fever
- Vomiting
- Severe headache
- Dizziness
- Fractures

### Mild (GREEN 🟢)

- Common cold
- Mild headache
- Minor injuries
- General check-up

## API Endpoints

### Authentication

- `POST /auth/register_patient` - Register patient
- `POST /auth/register_doctor` - Register doctor
- `POST /auth/login` - User login
- `POST /auth/logout` - User logout

### OPD Management

- `POST /opd/create` - Create OPD slip
- `GET /opd/<slip_id>` - View OPD slip
- `GET /opd/<slip_id>/download` - Download OPD PDF

### Medication

- `POST /medication/prescribe` - Prescribe medication
- `GET /medication/<medication_id>` - Get medication details

### History

- `GET /history/patient/<patient_id>` - Get patient history

### Profile

- `GET /profile/` - View profile
- `POST /profile/update` - Update settings (theme/language)

## Database Schema

### User Table

- id, username, email, password_hash
- role (patient/doctor)
- aadhar, bpl_status (patient fields)
- kmc_register, department, hospital (doctor fields)
- theme, language
- created_at, updated_at

### OPDSlip Table

- id, patient_id, patient_name, age, gender
- mobile, address, aadhar
- symptoms, emergency_level
- hospital_name, hospital_address
- bp, pulse, temperature, o2, sugar
- assigned_doctor_id
- generated_at, slip_pdf_path

### Medication Table

- id, opd_slip_id, doctor_id, patient_id
- medicine_name, dosage, frequency, timing, duration
- reminder_time_1, reminder_time_2, reminder_time_3
- notes, prescribed_at

## Security Features

- Password hashing with Werkzeug
- JWT token-based authentication
- Session management
- Input validation
- Protected routes with authorization checks
- CSRF protection ready

## Future Enhancements

1. **Advanced Features**

   - SMS/Email notifications for medication reminders
   - Appointment scheduling
   - Doctor availability calendar
   - Hospital bed management

2. **Machine Learning**

   - Symptom prediction using scikit-learn
   - Disease risk assessment
   - Treatment recommendation engine

3. **Mobile App**

   - React Native/Flutter mobile application
   - Offline functionality

4. **Integration**

   - Hospital management system integration
   - Insurance claim automation
   - Pharmacy integration

5. **Analytics**
   - Patient statistics dashboard
   - Disease prevalence reports
   - Doctor performance metrics

## Troubleshooting

### Issue: Port 5000 already in use

**Solution**: Change port in `run.py` or kill existing process

### Issue: Database errors

**Solution**: Delete `dhanvantri.db` to reset database

### Issue: Theme not changing

**Solution**: Clear browser cache and localStorage

### Issue: Translations not showing

**Solution**: Ensure JavaScript is enabled; check browser console for errors

## Support & Contact

For issues or suggestions, please contact the development team or create an issue in the repository.

## License

This project is provided for educational and medical purposes.

---

**Created**: November 2025  
**Version**: 1.0.0  
**Status**: Active Development
