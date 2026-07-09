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

}