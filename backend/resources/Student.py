from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import User, Role, Student as StudentModel,db
from flask import request


class Student(Resource):
    @jwt_required()
    
    def get(self):
        current_user  = get_jwt_identity()
        print(f"Current user:  {current_user}")
        user = User.query.filter_by(email = current_user). first()
        student = StudentModel.query.filter_by(user_id = user.id).first()
        if student and user.role == Role.student:
            return{
                'message' : 'Weclome to Student Dashboard!',
                'student': student.to_dict()
                
                
            } , 200
        return {'message' : 'Access Denied. '}, 403

    @jwt_required()
    def put(self, student_id):
        
        current_user =  get_jwt_identity()
        print(f"Current user:  {current_user}")
        user = User.query.filter_by(email = current_user). first()
        
        if not user or user.role !=Role.admin:
            return{
                'message' : 'Access Denied '
            }, 403
            
        student = StudentModel.query.filter_by(student_id = student_id).first()
        
        #print(student)
        
        
        if not student:
            return {
                'message' : 'Invalid Student'
            }, 403
        
        data = request.get_json()
        
        
        try:
            if data.get('blacklist_status') is not None:
                student.blacklist_status = data.get('blacklist_status')
                
            db.session.commit()
        
        except Exception as e:
            db.session.rollback()
            return {
                'message': f'Error updating  student : {str(e)}'
            }, 500