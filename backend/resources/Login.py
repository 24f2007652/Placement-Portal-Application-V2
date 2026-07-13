from flask_restful import Resource
from flask import request
from models import User
from flask_jwt_extended import create_access_token
from extensions import cache
class Login(Resource):
    def get(self):
        return {"message": "Welcome to login!"}
    
    def post(self):
        data = request.get_json()
        email = data.get('email')
        password = data.get('password')
        
        user = User.query.filter_by(email=email).first()
        
            
        if user and user.password == password:
            access_token = create_access_token(identity=email)
            if user.role.value ==  "company":
                
                cache.clear()
                return {"message": "Login Successful",
                         "access_token": access_token,
                         "role": user.role.value,
                         "approval_status": user.company.approval_status.value
                        }, 200

            cache.clear()
            
            return {"message": "Login Successful", 
                    "access_token": access_token, 
                    "role": user.role.value
                    }, 200
            

        else:
            return {"message": "Invalid Credentials"}, 400
    

