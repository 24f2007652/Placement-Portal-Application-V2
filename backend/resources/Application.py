from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import User, Role, Application as ApplicationModel, db, ApprovalStatus,Student
from flask import request
from datetime import date
import os
from werkzeug.utils import secure_filename
from extensions import cache


UPLOAD_FOLDER = "uploads/offer_letters"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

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
        
        if not user or user.role not in [Role.company, Role.student]:
            return {'message' : 'Access Denied. '}, 403
        
        application = ApplicationModel.query.filter_by(application_id = application_id).first()
        
        if not application:
            return {'message' : 'Invalid Application'}, 403
        
        try:
            if user.role == Role.company:
                new_status = request.form.get('status')
                new_feedback = request.form.get('feedback')
                new_interview_date = request.form.get('interview_date')
                offer_letter = request.files.get('offer_letter')
                

                
                if  offer_letter and offer_letter.filename != '' and offer_letter.filename is not None:
                    safe_name = secure_filename(offer_letter.filename)
                    filename = f"offer_letter_{application_id}_{safe_name}"
                    save_path = os.path.join(UPLOAD_FOLDER, filename)
                    offer_letter.save(save_path)
                
                    updated_save_path = save_path.replace("\\", "/")
                    
                    application.offer_letter_link = updated_save_path
                
                if new_status is not None :
                    application.status = ApprovalStatus[new_status]
                if new_feedback is not None :
                    application.feedback = new_feedback
                if new_interview_date is not None and new_interview_date != '':
                    application.interview_date = date.fromisoformat(new_interview_date)
        
                db.session.commit()
                cache.delete("company-dashboard")
                cache.delete("student-dashboard")
                cache.delete("admin-dashboard")
            if user.role == Role.student:
                data = request.get_json()
                if data.get('status') is not None :
                    application.blacklist_status = data.get('status')
                    
                    db.session.commit()
                    cache.delete("student-dashboard")
                    cache.delete("company-dashboard")
                    cache.delete("admin-dashboard")
            return {'message' : 'Application status updated successfully!'}, 200
        except Exception as e :
            print("Error updating application status:", str(e))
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
        cache.delete("student-dashboard")
        return {'message' : 'Application submitted successfully!'}, 201