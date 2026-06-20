from flask_restful import Resource
from flask import request
from models import db, Student, User, Role
from flask_jwt_extended import create_access_token

class StudentRegister(Resource):
    
    def post(self):
        data = request.get_json()
        email = data.get('email')
        password = data.get('password')
        name = data.get('name')
        education = data.get('education')
        branch = data.get('branch')
        skills = data.get('skills')
        resume_link = data.get('resume_link')
        
        new_student = Student(
            name =name,
            education = education,
            branch = branch,
            skills = skills,
            resume_link =resume_link,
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