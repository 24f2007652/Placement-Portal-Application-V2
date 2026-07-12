#This is the milestone 1.
from flask import Flask, send_from_directory
from seed_data import seed_database
from models import db
from flask_cors import CORS
from flask_restful import Api
from flask_jwt_extended import JWTManager
from resources.Home import Home
from resources.Login import Login
from resources.Student import Student
from resources.Admin import Admin
from resources.Company import Company
from resources.Student_register import StudentRegister
from resources.Company_register import CompanyRegister
from resources.Placements import Placement
from resources.Application import Application
from resources.ExportCSV import ExportCSV
from resources.ExportStatus import ExportStatus
import os

from flask_mail import Mail, Message
from dotenv import load_dotenv
from extensions import mail, cache
from extensions import celery,init_celery
from flask_caching import Cache



load_dotenv()  

app=Flask(__name__)


#JWT Config
app.config["JWT_SECRET_KEY"] = "mango"
jwt = JWTManager(app)

#Database config
app.config["SQLALCHEMY_DATABASE_URI"] = 'sqlite:///placement_portal.db'
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] =False
db.init_app(app)

#CORS config

api = Api(app)
CORS(app,origins=["http://localhost:5173"])

#Flask mail Config

app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = os.getenv('mail_username')
app.config['MAIL_PASSWORD'] = os.getenv('mail_password')
app.config['MAIL_DEFAULT_SENDER'] = os.getenv('mail_username')

mail.init_app(app)


#Redis Config
app.config['CACHE_TYPE'] = 'RedisCache'
app.config['CACHE_REDIS_HOST'] = 'localhost'
app.config['CACHE_REDIS_PORT'] = 6379
app.config['CACHE_REDIS_DB'] = 1
app.config['CACHE_REDIS_URL'] = 'redis://localhost:6379/1'
app.config['CACHE_DEFAULT_TIMEOUT'] = 60
cache.init_app(app)


#Celery config 
app.config['broker_url'] = os.getenv('BROKER_URL')
app.config['result_backend'] = os.getenv('RESULT_BACKEND')




api.add_resource(Home, "/home")
api.add_resource(Login, "/login")
api.add_resource(Student, "/student", "/student/<int:student_id>")
api.add_resource(Admin, "/admin", "/admin/company/<int:company_id>")
api.add_resource(Company, "/company", "/company/<int:company_id>")
api.add_resource(StudentRegister, "/student_register")
api.add_resource(CompanyRegister, "/company_register")
api.add_resource(Placement, "/placement", "/placement/<int:placement_id>")
api.add_resource(Application, "/application", "/application/<int:application_id>")
api.add_resource(ExportCSV,"/student/export/<int:student_id>")
api.add_resource(ExportStatus,"/student/export/status/<string:task_id>")

@app.route('/uploads/resumes/<path:filename>')
def serve_resume(filename):
    return send_from_directory('uploads/resumes', filename)

@app.route('/uploads/offer_letters/<path:filename>')
def serve_offer_letter(filename):
    return send_from_directory('uploads/offer_letters', filename)

@app.route('/download/uploads/offer_letters/<path:filename>')
def download_offer_letter(filename):
    return send_from_directory('uploads/offer_letters', filename, as_attachment=True)

print(app.config["broker_url"])
print(app.config["result_backend"])
init_celery(app)

import tasks.daily_reminder
import tasks.interview_reminder
import tasks.monthly_report
import tasks.generate_csv_report

with app.app_context():
    cache.clear()
    #db.drop_all()
    db.create_all()
    #seed_database()
    Admin.create_admin()


if __name__ == "__main__":
    
    app.run(debug=True);

