from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import User, Role, Application as ApplicationModel, db, ApprovalStatus
from flask import request


class Application(Resource):
    
    def get(self):
        return {'message' : 'Welcome to Application Endpoint!'}, 200
    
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
            
            if data.get('status') is not None:
                application.status = ApprovalStatus[new_status]
                db.session.commit()
                return {'message' : 'Application status updated successfully!'}, 200
        except Exception as e :
            db.session.rollback()
            return {'message' : 'Failed to update application status.'}, 500
                