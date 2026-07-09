from extensions import celery
from services.send_email import send_email
from models import Student, Placement

@celery.task(name="tasks.daily_reminder.send_daily_reminder")


def send_daily_reminder():
    '''Send daily reminders to students about on going drives and there deadlines.'''
    
    students = Student.query.all()
    placements = (
        Placement.query
        .order_by(Placement.application_deadline.asc())
        .all()
    )

    deadline_lines = []

    for placement in placements:
        line = (
        f"- {placement.company.company_name} | {placement.job_position.title} | Deadline: {placement.application_deadline.strftime('%d-%m-%Y')}"
        )
        deadline_lines.append(line)
        
    if deadline_lines:
        deadline_text = "\n".join(deadline_lines)
    else:
        deadline_text = "- No placements available for today."
        
    
    for student in students:
        email = student.user.email
        name = student.name
    
        send_email(
            subject="Daily Reminder",
            recipients=[email],
            body=(
                f"Hi {name},\n\n"
                "These are today's placement application deadlines:\n\n"
                f"{deadline_text}\n\n"
                "Regards,\n"
                "Placement Cell"
            )
        )