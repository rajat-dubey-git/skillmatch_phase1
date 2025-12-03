from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from models import db, User, StudentProfile, RecruiterProfile, Job, Application, bcrypt
from auth import init_auth, register_user, authenticate_user, jwt_required
from matching import get_recommended_jobs, get_recommended_candidates, calculate_skill_match
from flask_jwt_extended import create_access_token, get_jwt_identity, current_user as jwt_current_user
from dotenv import load_dotenv
from datetime import datetime
from datetime import timedelta
import os
import smtplib
from email.mime.text import MIMEText
from werkzeug.utils import secure_filename
from resume_parser import parse_resume
from routes.files import files_bp

app = Flask(__name__, static_folder=os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'frontend', 'build')))
load_dotenv()
# Select configuration based on environment
env = os.environ.get('FLASK_ENV', '').lower()
if env == 'production':
    app.config.from_object('config_production.ProductionConfig')
else:
    app.config.from_object('config.Config')

# Initialize extensions
db.init_app(app)
bcrypt.init_app(app)
init_auth(app)
CORS(app)

# Register blueprints
app.register_blueprint(files_bp, url_prefix='/api')

# Serve React frontend build
@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def serve_react(path):
    build_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'frontend', 'build'))
    target = os.path.join(build_dir, path)
    if path and os.path.exists(target):
        return send_from_directory(build_dir, path)
    return send_from_directory(build_dir, 'index.html')

# Create tables
with app.app_context():
    db.create_all()

def send_email(to_email, subject, body):
    smtp_host = os.environ.get('SMTP_HOST')
    smtp_port = int(os.environ.get('SMTP_PORT', '587'))
    smtp_user = os.environ.get('SMTP_USER')
    smtp_pass = os.environ.get('SMTP_PASS')
    smtp_from = os.environ.get('SMTP_FROM') or smtp_user
    if not (smtp_host and smtp_user and smtp_pass and smtp_from):
        return False
    msg = MIMEText(body, 'plain')
    msg['Subject'] = subject
    msg['From'] = smtp_from
    msg['To'] = to_email
    try:
        with smtplib.SMTP(smtp_host, smtp_port) as server:
            server.starttls()
            server.login(smtp_user, smtp_pass)
            server.send_message(msg)
        return True
    except Exception:
        # Log exception to help debugging SMTP failures in dev
        try:
            app.logger.exception(f"Failed to send email to {to_email}")
        except Exception:
            # fallback to print if logger not configured
            print(f"Failed to send email to {to_email}")
        return False


# Auth Routes
@app.route('/api/register', methods=['POST'])
def register():
    data = request.get_json()

    user, error = register_user(
        email=data.get('email'),
        password=data.get('password'),
        role=data.get('role'),
        full_name=data.get('full_name'),
        company_name=data.get('company_name'),
        phone=data.get('phone')
    )
    
    if error:
        # If email already exists, return 409 Conflict, otherwise 400 Bad Request
        status_code = 409 if 'already' in (error or '').lower() else 400
        return jsonify({'error': error}), status_code
    
    access_token = create_access_token(identity=user)
    return jsonify({
        'access_token': access_token,
        'user': {
            'id': user.id,
            'email': user.email,
            'role': user.role
        }
    }), 201

@app.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()
    
    access_token, user, error = authenticate_user(
        email=data.get('email'),
        password=data.get('password')
    )
    
    if error:
        return jsonify({'error': error}), 401
    
    return jsonify({
        'access_token': access_token,
        'user': {
            'id': user.id,
            'email': user.email,
            'role': user.role
        }
    })

# Student Routes
@app.route('/api/student/profile', methods=['GET', 'PUT'])
@jwt_required()
def student_profile():
    try:
        current_user = jwt_current_user
        if not current_user:
            user_id = get_jwt_identity()
            current_user = User.query.get(int(user_id))
        
        if not current_user or current_user.role != 'student':
            return jsonify({'error': 'Access denied'}), 403
        
        profile = StudentProfile.query.filter_by(user_id=current_user.id).first()
        
        if request.method == 'GET':
            if not profile:
                return jsonify({'error': 'Profile not found'}), 404
            
            return jsonify({
                'full_name': profile.full_name,
                'phone': profile.phone,
                'university': profile.university,
                'course': profile.course,
                'year_of_study': profile.year_of_study,
                'cgpa': profile.cgpa,
                'skills': profile.skills,
                'projects': profile.projects,
                'certifications': profile.certifications,
                'resume_url': profile.resume_url
            })
        
        elif request.method == 'PUT':
            data = request.get_json()
            
            if not profile:
                profile = StudentProfile(user_id=current_user.id)
                db.session.add(profile)
            
            profile.full_name = data.get('full_name', profile.full_name)
            profile.phone = data.get('phone', profile.phone)
            profile.university = data.get('university', profile.university)
            profile.course = data.get('course', profile.course)
            profile.year_of_study = data.get('year_of_study', profile.year_of_study)
            profile.cgpa = data.get('cgpa', profile.cgpa)
            profile.skills = data.get('skills', profile.skills)
            profile.projects = data.get('projects', profile.projects)
            profile.certifications = data.get('certifications', profile.certifications)
            profile.resume_url = data.get('resume_url', profile.resume_url)
            profile.updated_at = datetime.utcnow()
            
            db.session.commit()
            
            return jsonify({'message': 'Profile updated successfully'})
    except Exception as e:
        print(f"Error in student_profile: {str(e)}")
        return jsonify({'error': f'Server error: {str(e)}'}), 500


@app.route('/api/student/resume', methods=['POST'])
@jwt_required()
def upload_resume():
    try:
        current_user = jwt_current_user
        if not current_user:
            user_id = get_jwt_identity()
            current_user = User.query.get(int(user_id))
        
        if not current_user or current_user.role != 'student':
            return jsonify({'error': 'Access denied'}), 403

        if 'resume' not in request.files:
            return jsonify({'error': 'No file part'}), 400

        file = request.files['resume']
        if file.filename == '':
            return jsonify({'error': 'No selected file'}), 400

        # Check file extension
        allowed_extensions = {'.pdf', '.docx', '.txt'}
        file_ext = os.path.splitext(file.filename)[1].lower()
        if file_ext not in allowed_extensions:
            return jsonify({'error': 'File type not supported. Please upload PDF, DOCX, or TXT files.'}), 400

        # Ensure instance/uploads exists
        upload_dir = os.path.join(app.instance_path, 'uploads')
        os.makedirs(upload_dir, exist_ok=True)

        # Save with secure filename including user ID and timestamp
        filename = secure_filename(f"resume_user_{current_user.id}_{int(datetime.utcnow().timestamp())}_{file.filename}")
        save_path = os.path.join(upload_dir, filename)
        file.save(save_path)

        # Parse resume using enhanced parser
        parse_result, error = parse_resume(save_path)
        if error:
            os.unlink(save_path)  # Clean up file if parsing failed
            return jsonify({'error': f'Failed to parse resume: {error}'}), 400

        # Update student profile with extracted information
        profile = StudentProfile.query.filter_by(user_id=current_user.id).first()
        if not profile:
            # create with an empty full_name to satisfy NOT NULL constraint
            profile = StudentProfile(user_id=current_user.id, full_name='')
            db.session.add(profile)

        if parse_result['skills']:
            # Merge with existing skills
            existing = (profile.skills or '')
            existing_set = set(s.strip().lower() for s in existing.split(',') if s.strip())
            combined = sorted(existing_set.union(set(s.lower() for s in parse_result['skills'])))
            profile.skills = ', '.join(combined)

        # Store resume URL
        profile.resume_url = filename
        profile.updated_at = datetime.utcnow()
        try:
            db.session.commit()
        except Exception as e:
            # Rollback and remove saved file to avoid orphan files
            db.session.rollback()
            try:
                os.unlink(save_path)
            except Exception:
                pass
            return jsonify({'error': f'Failed to save resume info: {str(e)}'}), 500

        return jsonify({
            'message': 'Resume uploaded and processed successfully',
            'skills': parse_result['skills'],
            'resume_url': filename
        })
    except Exception as e:
        print(f"Error in upload_resume: {str(e)}")
        return jsonify({'error': f'Server error: {str(e)}'}), 500

@app.route('/api/student/jobs/recommended')
@jwt_required()
def get_recommended_jobs_route():
    current_user = jwt_current_user
    
    if current_user.role != 'student':
        return jsonify({'error': 'Access denied'}), 403
    
    recommended_jobs = get_recommended_jobs(current_user.id)
    
    result = []
    for job_data in recommended_jobs:
        job = job_data['job']
        result.append({
            'id': job.id,
            'title': job.title,
            'company': job.recruiter.recruiter_profile.company_name,
            'location': job.location,
            'job_type': job.job_type,
            'match_score': job_data['match_score'],
            'matching_skills': job_data['matching_skills'],
            'created_at': job.created_at.isoformat()
        })
    
    return jsonify(result)

# Job Routes
@app.route('/api/jobs', methods=['GET', 'POST'])
@jwt_required()
def jobs():
    current_user = jwt_current_user
    
    if request.method == 'GET':
        jobs = Job.query.filter_by(is_active=True).all()
        result = []
        
        for job in jobs:
            result.append({
                'id': job.id,
                'title': job.title,
                'company': job.recruiter.recruiter_profile.company_name,
                'location': job.location,
                'job_type': job.job_type,
                'salary_range': job.salary_range,
                'created_at': job.created_at.isoformat()
            })
        
        return jsonify(result)
    
    elif request.method == 'POST':
        if current_user.role != 'recruiter':
            return jsonify({'error': 'Access denied'}), 403
        
        data = request.get_json()
        # Basic validation
        required_fields = ['title', 'description', 'required_skills']
        missing = [f for f in required_fields if not data.get(f)]
        if missing:
            return jsonify({'error': f"Missing required fields: {', '.join(missing)}"}), 400

        # Parse optional deadline safely
        deadline = None
        if data.get('application_deadline'):
            try:
                deadline = datetime.fromisoformat(data['application_deadline'])
            except Exception:
                return jsonify({'error': 'Invalid application_deadline format. Use YYYY-MM-DD'}), 400

        job = Job(
            recruiter_id=current_user.id,
            title=data['title'],
            description=data['description'],
            required_skills=data['required_skills'],
            job_type=data.get('job_type', 'Full-time'),
            location=data.get('location', ''),
            salary_range=data.get('salary_range', ''),
            application_deadline=deadline
        )

        db.session.add(job)
        db.session.commit()
        
        return jsonify({'message': 'Job posted successfully', 'job_id': job.id}), 201

@app.route('/api/jobs/<int:job_id>', methods=['PUT', 'DELETE'])
@jwt_required()
def job_detail(job_id):
    current_user = jwt_current_user

    job = Job.query.get(job_id)
    if not job:
        return jsonify({'error': 'Job not found'}), 404

    # Only the owning recruiter or admin can modify/delete
    if current_user.role not in ['recruiter', 'admin']:
        return jsonify({'error': 'Access denied'}), 403
    if current_user.role == 'recruiter' and job.recruiter_id != current_user.id:
        return jsonify({'error': 'Access denied'}), 403

    if request.method == 'PUT':
        data = request.get_json()
        job.title = data.get('title', job.title)
        job.description = data.get('description', job.description)
        job.required_skills = data.get('required_skills', job.required_skills)
        job.job_type = data.get('job_type', job.job_type)
        job.location = data.get('location', job.location)
        job.salary_range = data.get('salary_range', job.salary_range)
        if 'is_active' in data:
            job.is_active = bool(data['is_active'])
        if data.get('application_deadline'):
            job.application_deadline = datetime.fromisoformat(data['application_deadline'])
        db.session.commit()
        return jsonify({'message': 'Job updated successfully'})

    # DELETE
    db.session.delete(job)
    db.session.commit()
    return jsonify({'message': 'Job deleted successfully'})

# Application Routes
@app.route('/api/applications', methods=['POST'])
@jwt_required()
def create_application():
    current_user = jwt_current_user
    
    if current_user.role != 'student':
        return jsonify({'error': 'Access denied'}), 403
    
    data = request.get_json()
    job_id = data.get('job_id')
    cover_letter = data.get('cover_letter', '')
    
    # Check if already applied
    existing_application = Application.query.filter_by(
        student_id=current_user.id, job_id=job_id
    ).first()
    
    if existing_application:
        return jsonify({'error': 'Already applied to this job'}), 400
    
    application = Application(
        student_id=current_user.id,
        job_id=job_id,
        cover_letter=cover_letter
    )
    
    db.session.add(application)
    db.session.commit()
    
    return jsonify({'message': 'Application submitted successfully'}), 201

@app.route('/api/student/applications', methods=['GET'])
@jwt_required()
def list_my_applications():
    current_user = jwt_current_user
    if current_user.role != 'student':
        return jsonify({'error': 'Access denied'}), 403
    apps = Application.query.filter_by(student_id=current_user.id).all()
    result = []
    for app in apps:
        job = Job.query.get(app.job_id)
        recruiter_profile = RecruiterProfile.query.filter_by(user_id=job.recruiter_id).first() if job else None
        result.append({
            'id': app.id,
            'job_id': app.job_id,
            'job_title': job.title if job else 'N/A',
            'company': recruiter_profile.company_name if recruiter_profile else 'N/A',
            'status': app.status,
            'applied_at': app.applied_at.isoformat()
        })
    return jsonify(result)

# Admin Routes
@app.route('/api/admin/stats')
@jwt_required()
def admin_stats():
    current_user = jwt_current_user
    
    if current_user.role != 'admin':
        return jsonify({'error': 'Access denied'}), 403
    
    # Counts by role
    total_students = User.query.filter_by(role='student').count()
    total_recruiters = User.query.filter_by(role='recruiter').count()
    total_admins = User.query.filter_by(role='admin').count()
    total_jobs = Job.query.count()
    total_applications = Application.query.count()

    role_counts = {
        'student': total_students,
        'recruiter': total_recruiters,
        'admin': total_admins
    }

    return jsonify({
        'total_students': total_students,
        'total_recruiters': total_recruiters,
        'total_admins': total_admins,
        'total_jobs': total_jobs,
        'total_applications': total_applications,
        'role_counts': role_counts
    })

# Recruiter Routes
@app.route('/api/recruiter/jobs')
@jwt_required()
def recruiter_jobs():
    current_user = jwt_current_user
    
    if current_user.role != 'recruiter':
        return jsonify({'error': 'Access denied'}), 403
    
    jobs = Job.query.filter_by(recruiter_id=current_user.id).all()
    result = []
    
    for job in jobs:
        result.append({
            'id': job.id,
            'title': job.title,
            'description': job.description,
            'required_skills': job.required_skills,
            'job_type': job.job_type,
            'location': job.location,
            'salary_range': job.salary_range,
            'is_active': job.is_active,
            'created_at': job.created_at.isoformat()
        })
    
    return jsonify(result)

@app.route('/api/recruiter/jobs/<int:job_id>/applications')
@jwt_required()
def job_applications(job_id):
    current_user = jwt_current_user
    
    if current_user.role != 'recruiter':
        return jsonify({'error': 'Access denied'}), 403
    
    # Verify job belongs to current recruiter
    job = Job.query.filter_by(id=job_id, recruiter_id=current_user.id).first()
    if not job:
        return jsonify({'error': 'Job not found'}), 404
    
    applications = Application.query.filter_by(job_id=job_id).all()
    result = []
    
    for app in applications:
        student_profile = StudentProfile.query.filter_by(user_id=app.student_id).first()
        result.append({
            'id': app.id,
            'student_id': app.student_id,
            'student_name': student_profile.full_name if student_profile else 'N/A',
            'status': app.status,
            'cover_letter': app.cover_letter,
            'match_score': calculate_skill_match(
                student_profile.skills if student_profile else '',
                job.required_skills
            ),
            'applied_at': app.applied_at.isoformat(),
            # Provide the resume filename so frontend/recruiter can build a download URL
            'resume_url': student_profile.resume_url if student_profile else None
        })
    
    return jsonify(result)

@app.route('/api/recruiter/jobs/<int:job_id>/recommended-candidates')
@jwt_required()
def recommended_candidates(job_id):
    current_user = jwt_current_user
    
    if current_user.role != 'recruiter':
        return jsonify({'error': 'Access denied'}), 403
    
    candidates = get_recommended_candidates(job_id)
    result = []
    
    for candidate_data in candidates:
        student = candidate_data['student']
        result.append({
            'student': {
                'id': student.user_id,
                'full_name': student.full_name,
                'university': student.university,
                'course': student.course,
                'skills': student.skills
            },
            'match_score': candidate_data['match_score'],
            'matching_skills': candidate_data['matching_skills']
        })
    
    return jsonify(result)

# Application Status Update
@app.route('/api/applications/<int:application_id>', methods=['PUT'])
@jwt_required()
def update_application(application_id):
    current_user = jwt_current_user
    
    application = Application.query.get(application_id)
    if not application:
        return jsonify({'error': 'Application not found'}), 404
    
    # Verify recruiter owns the job
    job = Job.query.filter_by(id=application.job_id, recruiter_id=current_user.id).first()
    if not job and current_user.role != 'admin':
        return jsonify({'error': 'Access denied'}), 403
    
    data = request.get_json()
    application.status = data.get('status', application.status)
    application.updated_at = datetime.utcnow()
    
    db.session.commit()

    # Notify student by email if available
    student = User.query.get(application.student_id)
    if student and student.email:
        try:
            send_email(
                to_email=student.email,
                subject='Your application status has changed',
                body=f"Hello,\n\nYour application for job ID {application.job_id} is now \"{application.status}\".\n\nRegards,\nSkillMatch"
            )
        except Exception:
            pass
    
    return jsonify({'message': 'Application updated successfully'})

# Admin Routes
@app.route('/api/admin/users')
@jwt_required()
def admin_users():
    current_user = jwt_current_user
    
    if current_user.role != 'admin':
        return jsonify({'error': 'Access denied'}), 403
    
    users = User.query.all()
    result = []
    
    for user in users:
        result.append({
            'id': user.id,
            'email': user.email,
            'role': user.role,
            'is_active': user.is_active,
            'created_at': user.created_at.isoformat()
        })
    
    return jsonify(result)

@app.route('/api/admin/jobs')
@jwt_required()
def admin_jobs():
    current_user = jwt_current_user
    
    if current_user.role != 'admin':
        return jsonify({'error': 'Access denied'}), 403
    
    jobs = Job.query.all()
    result = []
    
    for job in jobs:
        recruiter_profile = RecruiterProfile.query.filter_by(user_id=job.recruiter_id).first()
        result.append({
            'id': job.id,
            'title': job.title,
            'company_name': recruiter_profile.company_name if recruiter_profile else 'N/A',
            'job_type': job.job_type,
            'is_active': job.is_active,
            'created_at': job.created_at.isoformat()
        })
    
    return jsonify(result)

@app.route('/api/admin/applications')
@jwt_required()
def admin_applications():
    current_user = jwt_current_user
    
    if current_user.role != 'admin':
        return jsonify({'error': 'Access denied'}), 403
    
    applications = Application.query.all()
    result = []
    
    for app in applications:
        student_profile = StudentProfile.query.filter_by(user_id=app.student_id).first()
        job = Job.query.get(app.job_id)
        recruiter_profile = RecruiterProfile.query.filter_by(user_id=job.recruiter_id).first()
        
        result.append({
            'id': app.id,
            'student_name': student_profile.full_name if student_profile else 'N/A',
            'job_title': job.title,
            'company_name': recruiter_profile.company_name if recruiter_profile else 'N/A',
            'status': app.status,
            'applied_at': app.applied_at.isoformat(),
            'job_id': app.job_id
        })
    
    return jsonify(result)

@app.route('/api/admin/users/<int:user_id>', methods=['PUT'])
@jwt_required()
def admin_update_user(user_id):
    current_user = jwt_current_user
    
    if current_user.role != 'admin':
        return jsonify({'error': 'Access denied'}), 403
    
    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    data = request.get_json()
    user.is_active = data.get('is_active', user.is_active)
    
    db.session.commit()
    
    return jsonify({'message': 'User updated successfully'})

if __name__ == '__main__':
    app.run(debug=True, port=5000)