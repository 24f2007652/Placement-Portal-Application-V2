from flask_mail import Mail
from celery import Celery
from celery_config import beat_schedule
from flask_caching import Cache

cache = Cache()




mail = Mail()


celery = Celery()

def init_celery(flask_app):
    celery.conf.update(
        broker_url=flask_app.config['broker_url'],
        result_backend=flask_app.config['result_backend'],
        broker_connection_retry_on_startup=True,
    )
    
    celery.conf.task_track_started = True
    celery.conf.beat_schedule = beat_schedule


    class ContextTask(celery.Task):
        def __call__(self, *args, **kwargs):
            with flask_app.app_context():
                return super().__call__(*args, **kwargs)

    celery.Task = ContextTask
