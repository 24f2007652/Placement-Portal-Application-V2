from extensions import celery
from services.send_email import send_email
from models import Student, Application, ApprovalStatus
from datetime import date , timedelta




@celery.task(name="tasks.interview_reminder.interview_reminder")

def interview_reminder():
    ''' Send reminders to students 1 day before the interview '''
    
    
    tomorrow = date.today() + timedelta(days=1)
    applications = Application.query.filter_by(status = ApprovalStatus.shortlisted , interview_date = tomorrow)
    
    for application in applications:
        student_name = application.student.name
        student_email = application.student.user.email.strip()
        company_name = application.placement.company.company_name
        job_title = application.placement.job_position.title
        send_email(
            recipients=[student_email],
            subject="Interview Reminder",
            body=(
                f"Hi {student_name},\n\n"
                f"This is a reminder that your interview with {company_name} for the position of {job_title} is scheduled for tomorrow.\n\n"
                "Best regards,\n"
                "The Placement Team"
            )
        )
        
    