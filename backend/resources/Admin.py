from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity 
from models import User, Role, db, Admin as AdminModel, Company, Student, ApprovalStatus,Job_position, Application,Placement
from flask import request
from extensions import cache
import time


class Admin(Resource):
    @jwt_required()
    @cache.cached(key_prefix="admin-dashboard", timeout=120)
    def get(self):
        current_user = get_jwt_identity()
        print(f"Current User : {current_user}")
        user = User.query.filter_by(email = current_user).first()
        
        #time.sleep(5)
        companies = Company.query.all()
        
        students = Student.query.all()
        
        placements = (Placement.query.join(Company)
                      .filter(
                          Company.approval_status == ApprovalStatus.approved,
                          Company.blacklist_status == False
                      )
                      .all()
                      )
        
        applications = Application.query.all()
        
        #Fetching counts
        total_companies = Company.query.count()
        total_students = Student.query.count()
        total_job_positions = Job_position.query.count()
        total_applications = Application.query.count()
        
        
        if user and user.role == Role.admin :
            return{
                'message' : 'Welcome to Admin Dashboard!',
                'companies' : [company.to_dict() for company in companies],
                'students' : [student.to_dict() for student in students],
                'placements' : [placement.to_dict() for placement in placements],
                'applications' : [application.to_dict() for application in applications],
                'total_companies' : total_companies,
                'total_students' : total_students,
                'total_job_positions' : total_job_positions,
                'total_applications' : total_applications,
            } , 200 
        return { 'message' : 'Access Denied. '}, 403

    @jwt_required()
    
    def put(self, company_id):
        current_user = get_jwt_identity()
        user = User.query.filter_by(email = current_user).first()

        if not user or user.role != Role.admin :
                return { 'message' : 'Access Denied. '}, 403
        
        company = Company.query.filter_by(company_id = company_id).first()
        placements = Placement.query.filter_by(company_id = company_id).all()
       
        if not company:
            return {'message' : 'Invalid Company'}, 403

        data = request.get_json()
        new_status = data.get('approval_status')
        
        if new_status not in ['pending', 'approved', 'rejected']:
            return {'message' : 'Invalid Status'}, 403
        
        company.approval_status = ApprovalStatus[new_status]
        
        if new_status == 'rejected' or new_status == 'pending':
            company.blacklist_status = True
            for placement in placements:
                placement.blacklist_status = True
                placement.status = False
            
        if new_status == 'approved':
            company.blacklist_status = False
            for placement in placements:
                placement.blacklist_status = False
                placement.status = True
        
        db.session.commit()
        cache.delete("admin-dashboard")
        cache.delete("company-dashboard")
        cache.delete("student-dashboard")
        
        return {'message' : 'Approval status updated ',
                'company' : company.company_name
                }, 200

    @staticmethod
    def create_admin():
        existing_admin = User.query.filter_by(email = "admin@placement.com").first()
        
        if not existing_admin:
            new_user = User(
                email = "admin@placement.com",
                password = "admin123",
                role = Role.admin
            )
            db.session.add(new_user)
            db.session.flush()
            
            new_admin = AdminModel(
                user_id = new_user.id
            )
            db.session.add(new_admin)
            db.session.commit()
            print(f"Admin added succefully with ID {new_admin.user_id}")
        else:
            print(f"Admin already exists with ID  {existing_admin.id}")
            