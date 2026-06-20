from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity 
from models import User, Role, db, Admin as AdminModel

class Admin(Resource):
    @jwt_required()
    def get(self):
        current_user = get_jwt_identity()
        print(f"Current User : {current_user}")
        user = User.query.filter_by(email = current_user).first()
        
        if user and user.role == Role.admin :
            return{
                'message' : 'Welcome to Admin Dashboard!'
            } , 200 
        return { 'message' : 'Access Denied. '}, 403


    @staticmethod
    def create_admin():
        existing_admin = User.query.filter_by(email = "admin@placement.com").first()
        
        if not existing_admin:
            new_user = User(
                email = "admin@placement.com",
                password = "admin123",
                role = Role.admin
            )
            db.session.add(new_user)
            db.session.flush()
            
            new_admin = AdminModel(
                user_id = new_user.id
            )
            db.session.add(new_admin)
            db.session.commit()
            print(f"Admin added succefully with ID {new_admin.user_id}")
        else:
            print(f"Admin already exists with ID  {existing_admin.id}")
            