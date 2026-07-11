from flask_mail import Message
from extensions import mail
import os

def send_email(subject, recipients, body= None, html=None, attachment_path = None):
    msg = Message(subject=subject, 
                  recipients=recipients, 
                  body=body)
    
    # print("Subject :", repr(msg.subject))
    # print("Recipients :", repr(msg.recipients))
    # print("Sender :", repr(msg.sender))
    
    if body:
        msg.body = body

    if html:
        msg.html = html
        
    if attachment_path:
        with open(attachment_path, 'rb') as file:
            msg.attach(
                filename = os.path.basename(attachment_path),
                content_type="text/csv",
                data=file.read()
            )

    mail.send(msg)