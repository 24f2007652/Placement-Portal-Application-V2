from extensions import celery
from models import Student, Application
from datetime import datetime
import os
import csv 
from services.send_email import send_email

EXPORT_FOLDER = "uploads/exports"
os.makedirs(EXPORT_FOLDER, exist_ok=True)

@celery.task(name="tasks.generate_csv_report.generate_csv_report")

def generate_csv_report(student_id):
    #print(f"Generating CSV report for student id: {student_id}")
    
    student = Student.query.get(student_id)
    if not student:
        return {
            'message': f'Student with ID {student_id} not found.'
        }, 404
        
    applications = Application.query.filter_by(student_id = student_id).all()
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    filename = f'student_{student.student_id}_{timestamp}.csv'
    
    filepath =  os.path.join(EXPORT_FOLDER, filename)
    

    with open(filepath, 'w', newline="") as file:   
    
        writer = csv.writer(file)
        
        writer.writerow([
            "Student ID",
            "Company Name",
            "Drive Title",
            "Application Status",
            "Application Date"
        ]
        )
        
        for application in applications:
            
            writer.writerow([
                
                    application.student_id,
                    application.placement.company.company_name,
                    application.placement.job_position.title,
                    application.status.value,
                    application.date
                ])
        
    send_email(
           subject="Application History Export",
           recipients=[student.user.email],
           body="Your application history has been exported successfully. Please find the CSV attached.",
           attachment_path=filepath
       )