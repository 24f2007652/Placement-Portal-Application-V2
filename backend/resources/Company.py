from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import User, Role, Company as CompanyModel

class Company(Resource):
    @jwt_required()
    
    def get(self):
        current_user  = get_jwt_identity()
        print(f"Current user:  {current_user}")
        user = User.query.filter_by(email = current_user). first()
        company = CompanyModel.query.filter_by(user_id = user.id).first()
        if company and user.role == Role.company:
            return{
                'message' : 'Weclome to Company Dashboard!',
                'approval_status' : company.approval_status.value,
                
            } , 200
        return {'message' : 'Access Denied. '}, 403

   