from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import User , Role

class ExportCSV(Resource):
    
    @jwt_required()
    def post(self, student_id):
        
        current_user  = get_jwt_identity()
        
        user = User.query.filter_by(email = current_user).first()
        
        if not user or user.role != Role.student :
            return {
                'message' : 'Access Denied'
            },400
            
            
        return{
            'message' : 'the export has started'
        },202
        
        
        