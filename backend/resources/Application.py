from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import User, Role, Application as ApplicationModel, db, ApprovalStatus,Student
from flask import request
from datetime import date

class Application(Resource):
    
    @jwt_required()
    def get(self,application_id):
        current_user = get_jwt_identity()
        user = User.query.filter_by(email=current_user).first()
        
        if not user :
            return {'message' : 'Access Denied. '}, 403
        
        application = ApplicationModel.query.filter_by(application_id = application_id).first()

        if not application:
            return {'message' : 'Application not found.'}, 404
        
        

        return {'message' : 'Welcome to Application Endpoint!',
                'application' : application.to_dict(),
                'status_options':[status.value for status in ApprovalStatus], 

                }, 200
    
    @jwt_required()
    def put(self, application_id):
        current_user = get_jwt_identity()
        user  = User.query.filter_by(email=current_user).first()
        
        if not user or user.role != Role.company:
            return {'message' : 'Access Denied. '}, 403
        
        application = ApplicationModel.query.filter_by(application_id = application_id).first()
        
        if not application:
            return {'message' : 'Invalid Application'}, 403
        
        try:
            data = request.get_json()
            new_status = data.get('status')
            new_feedback = data.get('feedback')
            new_interview_date = data.get('interview_date')

            if data.get('status') is not None :
                application.status = ApprovalStatus[new_status]
            if data.get('feedback') is not None :
                application.feedback = new_feedback
            if data.get('interview_date') is not None:
                application.interview_date = date.fromisoformat(new_interview_date)

            db.session.commit()
            return {'message' : 'Application status updated successfully!'}, 200
        except Exception as e :
            db.session.rollback()
            return {'message' : 'Failed to update application status.'}, 500
        
        
    @jwt_required()
    def post(self):
        current_user  = get_jwt_identity()
            
        user = User.query.filter_by(email = current_user).first()
            
        if not user or user.role != Role.student:
            return {'message' : 'Access Denied. '}, 403
        
        data = request.get_json()
        student = Student.query.filter_by(student_id = data.get('student_id')).first()
        if not student:
            return {'message' : 'Student not found.'}, 404
        
        application = ApplicationModel(
            student_id = data.get('student_id'),
            placement_id = data.get('selected_placement_id'),
        )
        
        db.session.add(application)
        db.session.commit()
        
        return {'message' : 'Application submitted successfully!'}, 201