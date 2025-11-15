from flask import Blueprint, render_template, request, jsonify, redirect, url_for, session, send_file
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from app import db
from app.models import User, OPDSlip, Medication, UserRole, EmergencyLevel
from datetime import datetime, timedelta
import json
import os

# Blueprints
auth_bp = Blueprint('auth', __name__, url_prefix='/auth')
home_bp = Blueprint('home', __name__, url_prefix='/')
opd_bp = Blueprint('opd', __name__, url_prefix='/opd')
medication_bp = Blueprint('medication', __name__, url_prefix='/medication')
history_bp = Blueprint('history', __name__, url_prefix='/history')
profile_bp = Blueprint('profile', __name__, url_prefix='/profile')

# ============= AUTHENTICATION ROUTES =============

@auth_bp.route('/register_patient', methods=['GET', 'POST'])
def register_patient():
    if request.method == 'POST':
        # Handle both JSON and form data
        if request.is_json:
            data = request.get_json()
        else:
            data = request.form.to_dict()
        
        username = data.get('username', '').strip()
        email = data.get('email', '').strip()
        password = data.get('password', '').strip()
        
        # Validate input
        if not username or not email or not password:
            return jsonify({'error': 'Missing required fields'}), 400
        
        # Check if user exists
        if User.query.filter_by(username=username).first():
            return jsonify({'error': 'Username already exists'}), 409
        
        # Create new patient
        user = User(
            username=username,
            email=email,
            role='patient',
            aadhar=data.get('aadhar', '').strip() or None,
            bpl_status=data.get('bpl_status', False)
        )
        user.set_password(password)
        
        db.session.add(user)
        db.session.commit()
        
        return jsonify({'message': 'Patient registered successfully', 'user_id': user.id}), 201
    
    return render_template('register_patient.html')

@auth_bp.route('/register_doctor', methods=['GET', 'POST'])
def register_doctor():
    if request.method == 'POST':
        # Handle both JSON and form data
        if request.is_json:
            data = request.get_json()
        else:
            data = request.form.to_dict()
        
        username = data.get('username', '').strip()
        email = data.get('email', '').strip()
        password = data.get('password', '').strip()
        kmc_register = data.get('kmc_register', '').strip()
        
        if not username or not email or not password or not kmc_register:
            return jsonify({'error': 'Missing required fields'}), 400
        
        if User.query.filter_by(username=username).first():
            return jsonify({'error': 'Username already exists'}), 409
        
        user = User(
            username=username,
            email=email,
            role='doctor',
            kmc_register=kmc_register,
            department=data.get('department', '').strip() or None,
            hospital=data.get('hospital', '').strip() or None
        )
        user.set_password(password)
        
        db.session.add(user)
        db.session.commit()
        
        return jsonify({'message': 'Doctor registered successfully', 'user_id': user.id}), 201
    
    return render_template('register_doctor.html')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        # Handle both JSON and form data
        if request.is_json:
            data = request.get_json()
        else:
            data = request.form.to_dict()
        
        username = data.get('username', '').strip()
        password = data.get('password', '').strip()
        
        if not username or not password:
            return jsonify({'error': 'Username and password required'}), 400
        
        user = User.query.filter_by(username=username).first()
        
        if not user or not user.check_password(password):
            return jsonify({'error': 'Invalid credentials'}), 401
        
        # Create JWT token
        access_token = create_access_token(identity=user.id)
        session['user_id'] = user.id
        session['user_role'] = user.role
        
        return jsonify({
            'message': 'Login successful',
            'access_token': access_token,
            'user_id': user.id,
            'role': user.role,
            'username': user.username
        }), 200
    
    return render_template('login.html')

@auth_bp.route('/logout', methods=['POST'])
def logout():
    session.clear()
    return jsonify({'message': 'Logged out successfully'}), 200

# ============= HOME ROUTES =============

@home_bp.route('/', methods=['GET'])
def index():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
    
    user = User.query.get(session['user_id'])
    return render_template('home.html', user=user)

@home_bp.route('/api/user/profile', methods=['GET'])
@jwt_required()
def get_user_profile():
    user_id = get_jwt_identity()
    user = User.query.get(user_id)
    
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    return jsonify(user.to_dict()), 200

# ============= OPD ROUTES =============

@opd_bp.route('/create', methods=['GET', 'POST'])
def create_opd_slip():
    if request.method == 'POST':
        data = request.get_json() if request.is_json else request.form
        user_id = session.get('user_id')
        
        if not user_id:
            return jsonify({'error': 'Not authenticated'}), 401
        
        # Determine emergency level based on symptoms
        symptoms = data.get('symptoms', '').lower()
        emergency_level = categorize_emergency(symptoms)
        
        opd_slip = OPDSlip(
            patient_id=user_id,
            patient_name=data.get('patient_name'),
            age=int(data.get('age')),
            gender=data.get('gender'),
            mobile=data.get('mobile'),
            address=data.get('address'),
            symptoms=data.get('symptoms'),
            emergency_level=emergency_level,
            hospital_name=data.get('hospital_name'),
            hospital_address=data.get('hospital_address'),
            bp=data.get('bp'),
            pulse=data.get('pulse'),
            temperature=data.get('temperature'),
            o2=data.get('o2'),
            sugar=data.get('sugar')
        )
        
        db.session.add(opd_slip)
        db.session.commit()
        
        # Generate PDF slip
        pdf_path = generate_opd_pdf(opd_slip)
        opd_slip.slip_pdf_path = pdf_path
        db.session.commit()
        
        return jsonify({
            'message': 'OPD slip created successfully',
            'slip_id': opd_slip.id,
            'emergency_level': emergency_level,
            'pdf_path': pdf_path
        }), 201
    
    return render_template('create_opd_slip.html')

@opd_bp.route('/<int:slip_id>', methods=['GET'])
def view_opd_slip(slip_id):
    slip = OPDSlip.query.get(slip_id)
    
    if not slip:
        return jsonify({'error': 'OPD slip not found'}), 404
    
    if slip.patient_id != session.get('user_id') and slip.assigned_doctor_id != session.get('user_id'):
        return jsonify({'error': 'Unauthorized'}), 403
    
    return jsonify(slip.to_dict()), 200

@opd_bp.route('/<int:slip_id>/download', methods=['GET'])
def download_opd_slip(slip_id):
    from flask import send_file

    slip = OPDSlip.query.get(slip_id)

    if not slip:
        return jsonify({'error': 'OPD slip not found'}), 404

    # Authorization: only patient or assigned doctor can download
    if slip.patient_id != session.get('user_id') and slip.assigned_doctor_id != session.get('user_id'):
        return jsonify({'error': 'Unauthorized'}), 403

    file_path = slip.slip_pdf_path
    if not file_path:
        return jsonify({'error': 'PDF not available'}), 404

    # Ensure absolute path - handle legacy relative paths like 'app/static/...'
    if not os.path.isabs(file_path):
        normalized = file_path.replace('\\', '/')
        if normalized.startswith('app/'):
            # strip leading 'app/' then join with package dir
            normalized = normalized[4:]
        file_path = os.path.join(os.path.dirname(__file__), *normalized.split('/'))

    if os.path.exists(file_path):
        return send_file(file_path, as_attachment=True, download_name=f'OPD_Slip_{slip_id}.pdf')

    return jsonify({'error': 'PDF not available'}), 404

# ============= MEDICATION ROUTES =============

@medication_bp.route('/prescribe', methods=['GET', 'POST'])
def prescribe_medication():
    if request.method == 'GET':
        return render_template('medication.html')
    
    if 'user_id' not in session:
        return jsonify({'error': 'Not authenticated'}), 401
    
    user = User.query.get(session['user_id'])
    if user.role != 'doctor':
        return jsonify({'error': 'Only doctors can prescribe medications'}), 403
    
    data = request.get_json() if request.is_json else request.form
    
    medication = Medication(
        opd_slip_id=data.get('opd_slip_id'),
        doctor_id=session['user_id'],
        patient_id=data.get('patient_id'),
        medicine_name=data.get('medicine_name'),
        dosage=data.get('dosage'),
        frequency=data.get('frequency'),
        timing=data.get('timing'),
        duration=data.get('duration'),
        reminder_time_1=data.get('reminder_time_1'),
        reminder_time_2=data.get('reminder_time_2'),
        reminder_time_3=data.get('reminder_time_3'),
        notes=data.get('notes')
    )
    
    db.session.add(medication)
    db.session.commit()
    
    return jsonify({
        'message': 'Medication prescribed successfully',
        'medication_id': medication.id
    }), 201

@medication_bp.route('/<int:medication_id>', methods=['GET'])
def get_medication(medication_id):
    medication = Medication.query.get(medication_id)
    
    if not medication:
        return jsonify({'error': 'Medication not found'}), 404
    
    return jsonify(medication.to_dict()), 200

# ============= HISTORY ROUTES =============

@history_bp.route('/patient/<int:patient_id>', methods=['GET'])
def get_patient_history(patient_id):
    if 'user_id' not in session:
        return render_template('history.html')
    
    if session.get('user_id') != patient_id and session.get('user_role') != 'doctor':
        return jsonify({'error': 'Unauthorized'}), 403
    
    patient = User.query.get(patient_id)
    if not patient or patient.role != 'patient':
        return jsonify({'error': 'Patient not found'}), 404
    
    opd_slips = OPDSlip.query.filter_by(patient_id=patient_id).all()
    medications = Medication.query.filter_by(patient_id=patient_id).all()
    
    if request.headers.get('Accept') == 'application/json':
        return jsonify({
            'patient': patient.to_dict(),
            'opd_slips': [slip.to_dict() for slip in opd_slips],
            'medications': [med.to_dict() for med in medications]
        }), 200
    
    return render_template('history.html')

# ============= PROFILE ROUTES =============

@profile_bp.route('/', methods=['GET'])
def user_profile():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
    
    user = User.query.get(session['user_id'])
    return render_template('profile.html', user=user)

@profile_bp.route('/update', methods=['POST'])
def update_profile():
    if 'user_id' not in session:
        return jsonify({'error': 'Not authenticated'}), 401
    
    user = User.query.get(session['user_id'])
    data = request.get_json() if request.is_json else request.form
    
    user.theme = data.get('theme', user.theme)
    user.language = data.get('language', user.language)
    
    db.session.commit()
    
    return jsonify({
        'message': 'Profile updated successfully',
        'user': user.to_dict()
    }), 200

# ============= HELPER FUNCTIONS =============

def categorize_emergency(symptoms):
    """Categorize emergency level based on symptoms"""
    emergency_keywords = ['chest pain', 'difficulty breathing', 'unconscious', 'severe bleeding', 'critical']
    moderate_keywords = ['fever', 'vomiting', 'dizziness', 'severe headache', 'fracture']
    
    symptoms_lower = symptoms.lower()
    
    for keyword in emergency_keywords:
        if keyword in symptoms_lower:
            return 'emergency'
    
    for keyword in moderate_keywords:
        if keyword in symptoms_lower:
            return 'moderate'
    
    return 'mild'

def generate_opd_pdf(opd_slip):
    """Generate PDF for OPD slip"""
    from reportlab.lib.pagesizes import letter
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import inch
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
    from reportlab.lib import colors
    from reportlab.lib.enums import TA_CENTER, TA_LEFT
    import os
    
    # Determine color based on emergency level
    emergency_color = {
        'emergency': colors.red,
        'moderate': colors.yellow,
        'mild': colors.green
    }.get(opd_slip.emergency_level, colors.green)
    
    color_name = {
        'emergency': '🔴 RED (EMERGENCY)',
        'moderate': '🟡 YELLOW (MODERATE)',
        'mild': '🟢 GREEN (MILD)'
    }.get(opd_slip.emergency_level, 'MILD')
    
    # Create PDF folder inside the package (absolute path)
    pdf_folder = os.path.join(os.path.dirname(__file__), 'static', 'pdfs')
    os.makedirs(pdf_folder, exist_ok=True)

    filename = os.path.join(pdf_folder, f"opd_slip_{opd_slip.id}_{datetime.now().timestamp()}.pdf")
    doc = SimpleDocTemplate(filename, pagesize=letter)
    
    styles = getSampleStyleSheet()
    story = []
    
    # Title
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=16,
        textColor=colors.black,
        spaceAfter=6,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    story.append(Paragraph("DHANVANTRI AI", title_style))
    story.append(Paragraph(opd_slip.hospital_name, title_style))
    story.append(Spacer(1, 0.1*inch))
    
    # Emergency category
    slip_title = f"OPD SLIP - {color_name}"
    story.append(Paragraph(slip_title, title_style))
    story.append(Spacer(1, 0.15*inch))
    
    # Patient information table
    patient_data = [
        ['PATIENT INFORMATION', ''],
        ['Patient Name', opd_slip.patient_name],
        ['Age / Gender', f"{opd_slip.age} / {opd_slip.gender}"],
        ['Patient ID', str(opd_slip.id)],
        ['Mobile Number', opd_slip.mobile or 'N/A'],
        ['Address', opd_slip.address or 'N/A'],
        ['AADHAR', getattr(User.query.get(opd_slip.patient_id), 'aadhar', 'N/A') or 'N/A'],
    ]
    
    patient_table = Table(patient_data, colWidths=[2.5*inch, 3.5*inch])
    patient_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 11),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    
    story.append(patient_table)
    story.append(Spacer(1, 0.15*inch))
    
    # Symptoms
    symptoms_data = [
        ['SYMPTOMS', ''],
        ['', opd_slip.symptoms],
    ]
    symptoms_table = Table(symptoms_data, colWidths=[2.5*inch, 3.5*inch])
    symptoms_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    story.append(symptoms_table)
    story.append(Spacer(1, 0.1*inch))
    
    # Emergency category details
    emergency_data = [
        ['EMERGENCY CATEGORY', ''],
        ['LEAF COLOR', color_name],
        ['Priority Level', 'Immediate Attention' if opd_slip.emergency_level == 'emergency' else 'Routine'],
    ]
    emergency_table = Table(emergency_data, colWidths=[2.5*inch, 3.5*inch])
    emergency_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    story.append(emergency_table)
    story.append(Spacer(1, 0.1*inch))
    
    # Slip Generated info
    generated_data = [
        ['Slip Generated', str(opd_slip.generated_at.strftime('%d-%m-%Y %H:%M:%S'))],
        ['Status', 'Pending Doctor Review'],
    ]
    generated_table = Table(generated_data, colWidths=[2.5*inch, 3.5*inch])
    generated_table.setStyle(TableStyle([
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
    ]))
    story.append(generated_table)
    
    # Build PDF
    doc.build(story)
    
    return filename

# Symptoms classification (can be enhanced with ML)
CRITICAL_SYMPTOMS = ['chest pain', 'difficulty breathing', 'unconscious', 'severe bleeding', 'seizure', 'stroke']
MODERATE_SYMPTOMS = ['fever', 'vomiting', 'severe headache', 'dizziness', 'fracture', 'severe pain']
