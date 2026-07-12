from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import User, Role, Student as StudentModel,db,Application,Placement, Branch
from flask import request
import os 
from werkzeug.utils import secure_filename
from extensions import cache

UPLOAD_FOLDER = "uploads/resumes"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


class Student(Resource):
    @jwt_required()
    @cache.cached(key_prefix="student-dashboard", timeout=120)
    def get(self, student_id =None):
        current_user  = get_jwt_identity()
        print(f"Current user:  {current_user}")
        user = User.query.filter_by(email = current_user). first()
        
        if student_id is None:
            student = StudentModel.query.filter_by(user_id = user.id).first()
            applications  = Application.query.filter_by(student_id = student.student_id).all()
            placements = Placement.query.all()
            placement_ids = [app.placement_id for app in applications]
        
            #print(f"Student blacklist status: {student.blacklist_status}")
        
            if student and user.role == Role.student:
                if student.blacklist_status:
                    return{
                        'error' : 'You are blacklisted. Please contact the admin for further assistance.',
                    }, 403
                return{
                    'message' : 'Weclome to Student Dashboard!',
                    'student': student.to_dict(),
                    'applications' : [application.to_dict() for application in applications],
                    'placements' : [placement.to_dict() for placement in placements],
                    'applied_placement_ids' : placement_ids,
                    'branches' : [branch.value for branch in Branch]
                    
                    
                } , 200
        else:
            student = StudentModel.query.filter_by(student_id = student_id).first()
            
            if student and user.role == Role.admin:
                return{
                    'student' : student.to_dict()
                },200
                
        return {'message' : 'Access Denied. '}, 403

    @jwt_required()
    def put(self, student_id):
        
        current_user =  get_jwt_identity()
        print(f"Current user:  {current_user}")
        user = User.query.filter_by(email = current_user). first()
        
        if not user or user.role not in [Role.admin, Role.student]:
            return{
                'message' : 'Access Denied '
            }, 403
            
        student = StudentModel.query.filter_by(student_id = student_id).first()
        
        #print(student)
        
        
        if not student:
            return {
                'message' : 'Invalid Student'
            }, 403
        
        try:
            
            if user.role == Role.admin:    
                data = request.get_json()
                
                if data.get('blacklist_status') is not None:
                    student.blacklist_status = data.get('blacklist_status')
                    db.session.commit()
                cache.delete("student-dashboard")
                cache.delete("admin-dashboard")
                
            else:
                student_email = request.form.get('student_email')
                student_password = request.form.get('student_password')    
                student_name = request.form.get('student_name')
                branch = request.form.get('branch')
                year = request.form.get('year')
                cgpa = request.form.get('cgpa')
                education = request.form.get('education')
                skills = request.form.get('skills')
                file = request.files.get('resume_link')
                
                

                if student_email is not None:
                        student.user.email = student_email
                if student_password is not None:
                        student.user.password = student_password
                        
                if student_name is not None:
                        student.name = student_name
                        
                if education is not None:
                        student.education = education
                        
                if skills is not None:
                        student.skills = skills
                        
                if branch is not None:
                        student.branch = branch

                if year is not None:
                        student.year = year

                if cgpa is not None:
                        student.CGPA = cgpa
                        
                if  file and file.filename != '' and file.filename is not None:
                        safe_name = secure_filename(file.filename)
                        filename = f"{student_name}_{safe_name}"
                        save_path = os.path.join(UPLOAD_FOLDER, filename)
                        file.save(save_path)
                        updated_save_path = save_path.replace("\\", "/")

                        student.resume_link  = updated_save_path
                        
                        
                db.session.commit()
                cache.delete("student-dashboard")
                cache.delete("admin-dashboard")
                cache.delete("company-dashboard")
                
                return{
                    'message': 'Student updated successfully'},200
            
        except Exception as e:
            db.session.rollback()
            return {
                'message': f'Error updating  student : {str(e)}'
            }, 500