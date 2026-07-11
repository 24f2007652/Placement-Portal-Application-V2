from extensions import celery
from services.send_email import send_email
from models import Application, Placement,Admin
from datetime import date , timedelta


@celery.task(name="tasks.monthly_report.send_monthly_report")

def send_monthly_report():
    ''' Send monthly report to admin about the number of placements conducted and the number of students placed and shortlisted.'''
    
    admin = Admin.query.first()
    
    today = date.today()
    
    first_day_current_month = today.replace(day=1)
    
    last_day_previous_month =  first_day_current_month - timedelta(days=1) #today
    
    first_day_previous_month = last_day_previous_month.replace(day=1) #today.replace(day=1) 
    
    print(first_day_previous_month)
    print(last_day_previous_month)
    
    
    no_students_applied = Application.query.filter(
        Application.date >= first_day_previous_month,
        Application.date <= last_day_previous_month
    ).count()

    no_students_shortlisted = Application.query.filter(
        Application.status == 'shortlisted',
        Application.date >= first_day_previous_month,
        Application.date <= last_day_previous_month
    ).count()
    
    no_placements_conducted = Placement.query.filter(
        Placement.created_at >= first_day_previous_month,
        Placement.created_at <= last_day_previous_month,
    ).count()
    
    
    no_students_pending = Application.query.filter(
        Application.status == 'pending',
        Application.date >= first_day_previous_month,
        Application.date <= last_day_previous_month
    ).count()
    
    
    no_students_rejected = Application.query.filter(
        Application.status == 'rejected',
        Application.date >= first_day_previous_month,
        Application.date <= last_day_previous_month
    ).count()
    
    print(no_placements_conducted)
    
    send_email(
        recipients=[admin.user.email],
        subject="Monthly Report",
        html=f"""
        <h2>Monthly Report</h2>
        <table border="1">
            <tr>
                <th>Metric</th>
                <th>Count</th>
            </tr>
            <tr>
                <td>Number of Placements Conducted</td>
                <td>{no_placements_conducted}</td>
            </tr>
            <tr>
                <td>Number of Students Applied</td>
                <td>{no_students_applied}</td>
            </tr>
            <tr>
                <td>Number of Students Shortlisted</td>
                <td>{no_students_shortlisted}</td>
            </tr>
            <tr>
                <td>Number of Students Pending</td>
                <td>{no_students_pending}</td>
            </tr>
            <tr>
                <td>Number of Students Rejected</td>
                <td>{no_students_rejected}</td>
            </tr>
        </table>

        
        """
        
    )