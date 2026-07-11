from celery.schedules import crontab

beat_schedule = {

    "daily-student-reminders": {

        "task": "tasks.daily_reminder.send_daily_reminder",

        #"schedule": 30.0 
        "schedule": crontab(hour=9, minute=0),  # Everyday at 9am
        

    },
    
    "interview-reminders": {

        "task": "tasks.interview_reminder.interview_reminder",

        #"schedule": 30.0 

        "schedule": crontab(hour=9, minute=0),  # Everyday at 9am

    },
    
    "monthly-report":{
        "task" : "tasks.monthly_report.send_monthly_report",
        #"schedule" : 30.0
        "schedule": crontab(hour=9, minute=0, day_of_month='1'), 
    },
    

}