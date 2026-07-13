from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import User, Role, Company as CompanyModel,db,Branch,Placement,Application,ApprovalStatus
from flask import request
from extensions import cache

class Company(Resource):
    @jwt_required()
    @cache.cached(key_prefix="company-dashboard", timeout=120)
    def get(self):
        current_user  = get_jwt_identity()
        print(f"Current user:  {current_user}")
        user = User.query.filter_by(email = current_user). first()
        company = CompanyModel.query.filter_by(user_id = user.id).first()
        placements = Placement.query.filter_by(company_id=company.company_id).all()
        applications = Application.query.filter(Application.placement.has(company_id = company.company_id)).all()
        applications_count = Application.query.filter(Application.placement.has(company_id = company.company_id)).count()
        
        
        if company and user.role == Role.company:
            return{
                'message' : 'Welcome to Company Dashboard!',
                'approval_status' : company.approval_status.value,
                'company_id' : company.company_id,
                'branches' : [branch.value for branch in Branch],
                'status_options':[status.value for status in ApprovalStatus], 
                'placements' : [placement.to_dict() for placement in placements],
                'applications' : [application.to_dict() for application in applications],
                'company_details' : company.to_dict(),
                'applications_count' : applications_count
            } , 200
        return {'message' : 'Access Denied. '}, 403

    @jwt_required()
    
    def put(self, company_id):
        
        
        current_user  = get_jwt_identity()
        print(f"Current user:  {current_user}")
        user = User.query.filter_by(email = current_user). first()
        if not user or user.role !=Role.admin:
            return{
                'message' : 'Access Denied '
            }, 403
            

        company = CompanyModel.query.filter_by(company_id = company_id).first()
        #print(company)
        
        
        if not company:
            return {
                'message' : 'Invalid Company'
            }, 403
            
        data  = request.get_json()
        
        try:
            if data.get('blacklist_status') is not None:
                company.blacklist_status = data.get('blacklist_status')
            
            db.session.commit()
            cache.delete("company-dashboard")
            cache.delete("admin-dashboard")
            cache.delete("student-dashboard")
        
        except Exception as e :
            db.session.rollback()
            return {
                'message': f'Error updating  company : {str(e)}'
            }, 500