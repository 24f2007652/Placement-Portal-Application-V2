from flask import request
from flask_restful import Resource
from models import db, User, Placement as PlacementModel, Role, Job_position, Company,ApprovalStatus
from flask_jwt_extended import jwt_required, get_jwt_identity 
from datetime import date
from extensions import cache

class Placement(Resource):

    
    def get(self):
        return {'message' : 'Welcome to Placement Dashboard!'}, 200
    
    @jwt_required()
    def post(self):
        current_user = get_jwt_identity()
        user = User.query.filter_by(email = current_user).first()
        
        if not user or user.role not in (Role.admin, Role.company):
            return {'message' : 'Access Denied. '}, 403
        
        data = request.get_json()
        company_id = data.get('company_id')


        company = Company.query.filter_by(company_id=company_id).first()
        if not company:
            return {'message': 'Invalid Company'}, 403

        if company.approval_status != ApprovalStatus.approved:
            return {'message': 'Company is not approved. Cannot create placement.'}, 403
        
        new_job = Job_position(
            company_id=company.company_id,
            title=data.get('job_title'),
            salary=data.get('salary'),
            job_description=data.get('job_description')
        )
        db.session.add(new_job)
        db.session.flush() #to get job_id before creating placement
        
        application_deadline = date.fromisoformat(data.get('application_deadline'))
        joining_date = date.fromisoformat(data.get('joining_date'))
        
        new_placement = PlacementModel(
            company_id=company.company_id,
            job_id=new_job.job_id,
            skill_required=data.get('skills_required'),
            CGPA=data.get('CGPA'),
            year=data.get('year'),
            branch=data.get('branch'),
            application_deadline=application_deadline,
            joining_date=joining_date
        )
        db.session.add(new_placement)
        db.session.commit()
        cache.delete("company-dashboard")
        cache.delete("student-dashboard")
        return {'message' : 'Placement Added Successfully!'}, 201
    
    @jwt_required()
    def delete(self, placement_id):
        current_user = get_jwt_identity()
        user = User.query.filter_by(email = current_user).first()
        
        if not user or user.role not in (Role.admin, Role.company):
            return {'message' : 'Access Denied. '}, 403
        
        placement = PlacementModel.query.filter_by(placement_id = placement_id).first()
        if not placement:
            return {'message' : 'Invalid Placement'}, 403
        db.session.delete(placement)
        db.session.commit()
        cache.delete("company-dashboard")
        cache.delete("student-dashboard")
        cache.delete("admin-dashboard")
        
        return {'message' : 'Placement Deleted Successfully!'}, 200
    
    @jwt_required()
    def put(self, placement_id):
        current_user = get_jwt_identity()
        user = User.query.filter_by(email = current_user).first()
        
        if not user or user.role not in (Role.admin, Role.company):
            return {'message' : 'Access Denied. '}, 403
        
        placement = PlacementModel.query.filter_by(placement_id = placement_id).first()
        if not placement:
            return {'message' : 'Invalid Placement'}, 403
        
        data = request.get_json()
        try:
            if user.role == Role.company:
                if data.get('status') is not None:
                    placement.status = data.get('status')
                
                db.session.commit()
                cache.delete("company-dashboard")
                cache.delete("admin-dashboard")
                cache.delete("student-dashboard")
                #print(f"Placement status updated successfully for placement_id: {placement_id}")
                
            if user.role == Role.admin:
                blacklist_status = data.get('blacklist_status')

                if blacklist_status is not None:
                    print(blacklist_status)
                    placement.blacklist_status = blacklist_status
                
                db.session.commit()
                cache.delete("admin-dashboard")
                cache.delete("company-dashboard")
                cache.delete("student-dashboard")
                #print(f"Placement blacklist status updated successfully for placement_id: {placement_id}")
        
        except Exception as e :
            db.session.rollback()
            return {
                'message': f'Error updating  placement  : {str(e)}'
            }, 500
        print(f"Placement status updated successfully for placement_id: {placement_id}")
        return {'message' : 'Placement Status Updated Successfully!'}, 200