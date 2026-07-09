from flask_restful import Resource
from flask import request
from models import db, Student, User, Role
from flask_jwt_extended import create_access_token
import os
from werkzeug.utils import secure_filename


UPLOAD_FOLDER = "uploads/resumes"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


class StudentRegister(Resource):
    
    def post(self):
        # data = request.get_json()
        # email = data.get('email')
        # password = data.get('password')
        # name = data.get('name')
        # education = data.get('education')
        # branch = data.get('branch')
        # skills = data.get('skills')
        # resume_link = data.get('resume_link')
        # print(f"Resume : {resume_link}")
        # file  = resume_link
        
        
        email = request.form.get("email")
        password = request.form.get("password")
        name = request.form.get("name")
        cgpa = request.form.get("cgpa")
        year = request.form.get("year")
        education = request.form.get("education")
        branch = request.form.get("branch")
        skills = request.form.get("skills")
        file = request.files.get('resume_link')
        
        print(f"Resume : {file}")

        if not file or file.filename == '' or file.filename is None:
            return { 'message' : 'Resume file is required' }, 400
        
        safe_name = secure_filename(file.filename)
        filename = f"{name}_{safe_name}"
        save_path = os.path.join(UPLOAD_FOLDER, filename)
        file.save(save_path)
        
        updated_save_path = save_path.replace("\\", "/")

        new_student = Student(
            name =name,
            CGPA = cgpa,
            year = year,
            education = education,
            branch = branch,
            skills = skills,
            resume_link = updated_save_path,
            user = User(
                email = email,
                password = password,
                role = Role.student
            )
        )
        
        db.session.add(new_student)
        db.session.commit()
        print(f"Student {name} registered successfully")
        access_token = create_access_token(identity=email)
        return { 'message' : 'Student registered Successfully', 'access_token' : access_token, 'role' : 'student' }, 201