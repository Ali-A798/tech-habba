#!/usr/bin/env python
"""
Quick script to create a test user for testing
"""
from app import create_app, db
from app.models import User

app = create_app()

with app.app_context():
    # Clear existing users
    User.query.delete()
    db.session.commit()
    
    # Create test patient
    patient = User(
        username='test',
        email='test@test.com',
        role='patient',
        aadhar='123456789012',
        bpl_status=False
    )
    patient.set_password('test123')
    db.session.add(patient)
    
    # Create test doctor
    doctor = User(
        username='doctor',
        email='doctor@test.com',
        role='doctor',
        kmc_register='KMC12345',
        department='General',
        hospital='Test Hospital'
    )
    doctor.set_password('doctor123')
    db.session.add(doctor)
    
    db.session.commit()
    
    print("✓ Test users created successfully!")
    print("\nTest Credentials:")
    print("\nPatient:")
    print("  Username: test")
    print("  Password: test123")
    print("\nDoctor:")
    print("  Username: doctor")
    print("  Password: doctor123")
