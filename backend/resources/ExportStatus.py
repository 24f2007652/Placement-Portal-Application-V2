from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import User , Role
from extensions import celery
from celery.result import AsyncResult



class ExportStatus(Resource):
    
    @jwt_required()
    def get(self, task_id):
        current_user  = get_jwt_identity()
        user = User.query.filter_by(email=current_user).first()
        
        if not user or user.role != Role.student:
            return {
                'message' : 'Access Denied'
            },400
            
        task = celery.AsyncResult(task_id)
        
        return{
            "state" : task.state
        }, 200