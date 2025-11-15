#!/usr/bin/env python
"""Create a test OPDSlip for user 'test' and generate the PDF."""
from app import create_app, db
from app.models import User, OPDSlip
from app.routes import generate_opd_pdf

app = create_app()
with app.app_context():
    user = User.query.filter_by(username='test').first()
    if not user:
        print('Test user not found. Create test users first.')
    else:
        opd = OPDSlip(
            patient_id=user.id,
            patient_name='Test Patient',
            age=30,
            gender='Male',
            mobile='9876543210',
            address='123 Test Street',
            symptoms='fever and cough',
            emergency_level='moderate',
            hospital_name='City Hospital',
            hospital_address='123 City Rd'
        )
        db.session.add(opd)
        db.session.commit()
        path = generate_opd_pdf(opd)
        opd.slip_pdf_path = path
        db.session.commit()
        print('Created OPD slip id:', opd.id)
        print('PDF path:', path)
