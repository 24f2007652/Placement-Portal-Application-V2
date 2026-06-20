from flask_restful import Resource
from flask import request
from models import db, Company, User, Role
from flask_jwt_extended import create_access_token

class CompanyRegister(Resource):
    
    def get(self):
        return "This is Company registration!"
    
    def post(self):
        data = request.get_json()
        email = data.get('email')
        password = data.get('password')
        company_name = data.get('company_name')
        hr_contact = data.get('hr_contact')
        profile = data.get('profile')
        location = data.get('location')
        website = data.get('website')
        
        new_company = Company(
            company_name = company_name,
            hr_contact = hr_contact,
            profile = profile,
            location = location,
            website = website,
            user = User(
                email = email,
                password = password,
                role = Role.company
            )
        )
        
        db.session.add (new_company)
        db.session.commit()
        print(f"Company {company_name} registerd successfully")
        
        access_token = create_access_token(identity=email)
        return { 'message' : 'Company registered Successfully', 'access_token' : access_token, 'role' : 'company' }, 201

        
        