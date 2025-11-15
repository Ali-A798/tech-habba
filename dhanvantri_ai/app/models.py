from app import db
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
from enum import Enum

class UserRole(Enum):
    PATIENT = "patient"
    DOCTOR = "doctor"

class EmergencyLevel(Enum):
    MILD = "mild"
    MODERATE = "moderate"
    EMERGENCY = "emergency"

class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(120), unique=True, nullable=False)
    email = db.Column(db.String(120), nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False)  # 'patient' or 'doctor'
    
    # Patient specific fields
    aadhar = db.Column(db.String(12), nullable=True)
    bpl_status = db.Column(db.Boolean, default=False)
    
    # Doctor specific fields
    kmc_register = db.Column(db.String(50), nullable=True)
    department = db.Column(db.String(100), nullable=True)
    hospital = db.Column(db.String(100), nullable=True)
    
    # Profile settings
    theme = db.Column(db.String(10), default='light')
    language = db.Column(db.String(20), default='english')
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    opd_slips = db.relationship('OPDSlip', backref='patient', lazy=True, foreign_keys='OPDSlip.patient_id')
    medications = db.relationship('Medication', backref='prescribed_by', lazy=True, foreign_keys='Medication.doctor_id')
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
    def to_dict(self):
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'role': self.role,
            'theme': self.theme,
            'language': self.language,
            'aadhar': self.aadhar,
            'kmc_register': self.kmc_register
        }

class OPDSlip(db.Model):
    __tablename__ = 'opd_slips'
    
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    # Patient info
    patient_name = db.Column(db.String(120), nullable=False)
    age = db.Column(db.Integer, nullable=False)
    gender = db.Column(db.String(10), nullable=False)
    mobile = db.Column(db.String(15), nullable=True)
    address = db.Column(db.String(255), nullable=True)
    
    # Medical info
    symptoms = db.Column(db.String(500), nullable=False)  # JSON or comma-separated
    emergency_level = db.Column(db.String(20), nullable=False)  # mild, moderate, emergency
    
    # Hospital info
    hospital_name = db.Column(db.String(120), nullable=False)
    hospital_address = db.Column(db.String(255), nullable=True)
    
    # Vitals (optional)
    bp = db.Column(db.String(20), nullable=True)
    pulse = db.Column(db.String(20), nullable=True)
    temperature = db.Column(db.String(20), nullable=True)
    o2 = db.Column(db.String(20), nullable=True)
    sugar = db.Column(db.String(20), nullable=True)
    
    # Doctor assignment
    assigned_doctor_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    assigned_doctor = db.relationship('User', foreign_keys=[assigned_doctor_id])
    
    # Status
    arrival_time = db.Column(db.DateTime, nullable=True)
    generated_at = db.Column(db.DateTime, default=datetime.utcnow)
    slip_pdf_path = db.Column(db.String(255), nullable=True)
    
    def to_dict(self):
        return {
            'id': self.id,
            'patient_name': self.patient_name,
            'age': self.age,
            'gender': self.gender,
            'symptoms': self.symptoms,
            'emergency_level': self.emergency_level,
            'hospital_name': self.hospital_name,
            'generated_at': self.generated_at.isoformat()
        }

class Medication(db.Model):
    __tablename__ = 'medications'
    
    id = db.Column(db.Integer, primary_key=True)
    opd_slip_id = db.Column(db.Integer, db.ForeignKey('opd_slips.id'), nullable=False)
    doctor_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    patient_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    medicine_name = db.Column(db.String(120), nullable=False)
    dosage = db.Column(db.String(50), nullable=False)  # e.g., "500mg"
    frequency = db.Column(db.String(50), nullable=False)  # e.g., "3 times daily"
    timing = db.Column(db.String(50), nullable=False)  # "before_food" or "after_food"
    duration = db.Column(db.String(50), nullable=False)  # e.g., "5 days"
    
    # Reminders
    reminder_time_1 = db.Column(db.String(10), nullable=True)  # HH:MM format
    reminder_time_2 = db.Column(db.String(10), nullable=True)
    reminder_time_3 = db.Column(db.String(10), nullable=True)
    
    notes = db.Column(db.String(500), nullable=True)
    
    prescribed_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    opd_slip = db.relationship('OPDSlip', backref='medications')
    patient = db.relationship('User', foreign_keys=[patient_id])
    
    def to_dict(self):
        return {
            'id': self.id,
            'medicine_name': self.medicine_name,
            'dosage': self.dosage,
            'frequency': self.frequency,
            'timing': self.timing,
            'duration': self.duration,
            'reminder_time_1': self.reminder_time_1,
            'reminder_time_2': self.reminder_time_2,
            'reminder_time_3': self.reminder_time_3,
            'notes': self.notes
        }
