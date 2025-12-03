from flask import send_from_directory, abort
from functools import wraps
import os

def get_file_dir(app):
    """Get the upload directory path."""
    return os.path.join(app.instance_path, 'uploads')

def secure_file_response(path, as_attachment=False):
    """Generate a secure file response, checking for path traversal."""
    if '..' in path or path.startswith('/'):
        abort(404)
    return path

def serve_file(app, filename, as_attachment=False):
    """Serve a file from the uploads directory."""
    try:
        return send_from_directory(
            get_file_dir(app),
            filename,
            as_attachment=as_attachment
        )
    except Exception:
        abort(404)

def requires_role(*roles):
    """Decorator to restrict file access by role."""
    def decorator(f):
        @wraps(f)
        def wrapped(*args, **kwargs):
            from flask_jwt_extended import get_jwt_identity
            from models import User
            
            current_user = User.query.get(get_jwt_identity())
            if not current_user or current_user.role not in roles:
                abort(403)
            return f(*args, **kwargs)
        return wrapped
    return decorator