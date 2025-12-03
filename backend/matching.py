from models import StudentProfile, Job, Application, db
from sqlalchemy import and_

def calculate_skill_match(student_skills, job_skills):
    """
    Calculate match percentage based on skill overlap
    """
    if not student_skills or not job_skills:
        return 0
    
    student_skill_list = [skill.strip().lower() for skill in student_skills.split(',')]
    job_skill_list = [skill.strip().lower() for skill in job_skills.split(',')]
    
    if not job_skill_list:
        return 0
    
    matching_skills = set(student_skill_list) & set(job_skill_list)
    match_percentage = (len(matching_skills) / len(job_skill_list)) * 100
    
    return min(match_percentage, 100)

def get_recommended_jobs(student_id, limit=10):
    """
    Get recommended jobs for a student based on skill matching
    """
    student_profile = StudentProfile.query.filter_by(user_id=student_id).first()
    if not student_profile or not student_profile.skills:
        return []
    
    all_jobs = Job.query.filter_by(is_active=True).all()
    scored_jobs = []
    
    for job in all_jobs:
        # Check if already applied
        existing_application = Application.query.filter_by(
            student_id=student_id, job_id=job.id
        ).first()
        
        if existing_application:
            continue
        
        # Calculate match score
        match_score = calculate_skill_match(student_profile.skills, job.required_skills)
        
        scored_jobs.append({
            'job': job,
            'match_score': match_score,
            'matching_skills': list(set(
                [skill.strip().lower() for skill in student_profile.skills.split(',')]
            ) & set(
                [skill.strip().lower() for skill in job.required_skills.split(',')]
            ))
        })
    
    # Sort by match score descending
    scored_jobs.sort(key=lambda x: x['match_score'], reverse=True)
    
    return scored_jobs[:limit]

def get_recommended_candidates(job_id, limit=10):
    """
    Get recommended candidates for a job based on skill matching
    """
    job = Job.query.get(job_id)
    if not job:
        return []
    
    all_students = StudentProfile.query.all()
    scored_candidates = []
    
    for student in all_students:
        # Check if already applied
        existing_application = Application.query.filter_by(
            student_id=student.user_id, job_id=job_id
        ).first()
        
        if existing_application:
            continue
        
        # Calculate match score
        match_score = calculate_skill_match(student.skills, job.required_skills)
        
        scored_candidates.append({
            'student': student,
            'match_score': match_score,
            'matching_skills': list(set(
                [skill.strip().lower() for skill in student.skills.split(',')]
            ) & set(
                [skill.strip().lower() for skill in job.required_skills.split(',')]
            ))
        })
    
    # Sort by match score descending
    scored_candidates.sort(key=lambda x: x['match_score'], reverse=True)
    
    return scored_candidates[:limit]