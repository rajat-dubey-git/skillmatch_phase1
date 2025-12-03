from flask import Blueprint, send_file, abort
from flask_jwt_extended import jwt_required, current_user as jwt_current_user
import os
from file_utils import get_file_dir, secure_file_response, requires_role

files_bp = Blueprint('files', __name__)

@files_bp.route('/uploads/<path:filename>')
@jwt_required()
@requires_role('admin', 'recruiter', 'student')
def serve_resume(filename):
    """
    Serve uploaded resume files securely.
    Only accessible by:
    - The student who owns the resume
    - Recruiters (for candidates)
    - Admins
    """
    try:
        # Extract user_id from filename (format: resume_user_ID_timestamp_originalname)
        parts = filename.split('_')
        if len(parts) < 3 or parts[0] != 'resume' or parts[1] != 'user':
            abort(404)
        
        user_id = int(parts[2])
        
        # Check permissions
        current_user = jwt_current_user
        if current_user.role == 'student' and current_user.id != user_id:
            abort(403)  # Students can only access their own resumes
        
        filepath = secure_file_response(filename)
        return send_file(
            os.path.join(get_file_dir(files_bp.app), filepath),
            as_attachment=False
        )
    except (ValueError, IndexError):
        abort(404)
    except Exception as e:
        print(f"Error serving file: {e}")
        abort(500)