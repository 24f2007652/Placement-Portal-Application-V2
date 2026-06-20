from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import User, Role, Student as StudentModel

class Student(Resource):
    @jwt_required()
    
    def get(self):
        current_user  = get_jwt_identity()
        print(f"Current user:  {current_user}")
        user = User.query.filter_by(email = current_user). first()
        student = StudentModel.query.filter_by(user_id = user.id).first()
        if student and user.role == Role.student:
            return{
                'message' : 'Weclome to Student Dashboard!'
                
            } , 200
        return {'message' : 'Access Denied. '}, 403

