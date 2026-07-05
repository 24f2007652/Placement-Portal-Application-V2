from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import User, Role, Student as StudentModel,db,Application,Placement
from flask import request


class Student(Resource):
    @jwt_required()
    
    def get(self):
        current_user  = get_jwt_identity()
        print(f"Current user:  {current_user}")
        user = User.query.filter_by(email = current_user). first()
        student = StudentModel.query.filter_by(user_id = user.id).first()
        applications  = Application.query.filter_by(student_id = student.student_id).all()
        placements = Placement.query.all()
        placement_ids = [app.placement_id for app in applications]
        
        
        if student and user.role == Role.student:
            return{
                'message' : 'Weclome to Student Dashboard!',
                'student': student.to_dict(),
                'applications' : [application.to_dict() for application in applications],
                'placements' : [placement.to_dict() for placement in placements],
                'applied_placement_ids' : placement_ids
                
                
            } , 200
        return {'message' : 'Access Denied. '}, 403

    @jwt_required()
    def put(self, student_id):
        
        current_user =  get_jwt_identity()
        print(f"Current user:  {current_user}")
        user = User.query.filter_by(email = current_user). first()
        
        if not user or user.role not in [Role.admin, Role.student]:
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
                
            if data.get('student_name') is not None:
                student.name  = data.get('student_name')
                
            if data.get('education') is not None:
                student.education  = data.get('education')
                
            if data.get('skills') is not None:
                student.skills  = data.get('skills')
                
            if data.get('branch') is not None:
                student.branch  = data.get('branch')
                
            if data.get('resume_link') is not None:
                student.resume_link  = data.get('resume_link')
                
                
            db.session.commit()
            
            return{
                'message': 'Student updated successfully'},200
        
        except Exception as e:
            db.session.rollback()
            return {
                'message': f'Error updating  student : {str(e)}'
            }, 500