from flask import jsonify
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
from models import db, User

jwt = JWTManager()

def init_auth(app):
    jwt.init_app(app)

@jwt.user_identity_loader
def user_identity_lookup(user):
    # Ensure JWT 'sub' is a string to avoid 422 errors in some JWT backends
    return str(user.id)

@jwt.user_lookup_loader
def user_lookup_callback(_jwt_header, jwt_data):
    identity = jwt_data["sub"]
    try:
        user_id = int(identity)
    except (TypeError, ValueError):
        return None
    return User.query.get(user_id)

def validate_email(email):
    import re
    # Basic format check
    if not re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', email):
        return False, "Invalid email format"
    
    # Domain validation - allow common domains and educational institutions
    domain = email.split('@')[1].lower()
    allowed_domains = {
        'gmail.com', 'yahoo.com', 'outlook.com', 'hotmail.com', 'edu',
        'ac.in', 'university.edu', 'student.edu', 'college.edu'
    }
    if not any(domain.endswith(d) for d in allowed_domains):
        return False, "Invalid email domain. Please use a valid email from a recognized provider or educational institution."
    
    return True, None

def validate_password(password):
    import re
    if len(password) < 8:
        return False, "Password must be at least 8 characters long"
    
    if not re.search(r'[A-Z]', password):
        return False, "Password must contain at least one uppercase letter"
    
    if not re.search(r'[a-z]', password):
        return False, "Password must contain at least one lowercase letter"
    
    if not re.search(r'[0-9]', password):
        return False, "Password must contain at least one number"
    
    if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        return False, "Password must contain at least one special character"
    
    return True, None

def register_user(email, password, role, **kwargs):
    # Check if user already exists
    existing_user = User.query.filter_by(email=email).first()
    if existing_user:
        return None, f"Email '{email}' is already registered. Please login or use a different email."
    
    # Validate email
    email_valid, email_error = validate_email(email)
    if not email_valid:
        return None, email_error
    
    # Validate password
    password_valid, password_error = validate_password(password)
    if not password_valid:
        return None, password_error
    
    user = User(email=email, role=role)
    user.set_password(password)
    db.session.add(user)
    
    try:
        db.session.commit()
        
        # Create profile based on role with sanitized fields
        if role == 'student':
            from models import StudentProfile
            allowed_student = {"full_name","phone","university","course","year_of_study","cgpa","skills","projects","certifications","resume_url"}
            data = {k: v for k, v in kwargs.items() if k in allowed_student}
            # Ensure full_name has a value
            if 'full_name' not in data or not data['full_name']:
                data['full_name'] = ''
            profile = StudentProfile(user_id=user.id, **data)
        elif role == 'recruiter':
            from models import RecruiterProfile
            allowed_recruiter = {"company_name","phone","company_size","industry","website","email_id"}
            data = {k: v for k, v in kwargs.items() if k in allowed_recruiter}
            # Ensure company_name has a value
            if 'company_name' not in data or not data['company_name']:
                data['company_name'] = ''
            # Set email_id from the user's email
            data['email_id'] = email
            profile = RecruiterProfile(user_id=user.id, **data)
        elif role == 'admin':
            from models import AdminProfile
            allowed_admin = {"full_name","phone","department"}
            data = {k: v for k, v in kwargs.items() if k in allowed_admin}
            profile = AdminProfile(user_id=user.id, **data)
        
        if role in ['student', 'recruiter', 'admin']:
            db.session.add(profile)
            db.session.commit()
        
        return user, None
    except Exception as e:
        db.session.rollback()
        return None, f"Registration failed: {str(e)}"

def authenticate_user(email, password):
    user = User.query.filter_by(email=email, is_active=True).first()
    if user and user.check_password(password):
        access_token = create_access_token(identity=user)
        return access_token, user, None
    return None, None, "Invalid credentials"