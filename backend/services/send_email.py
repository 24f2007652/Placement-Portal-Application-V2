from flask_mail import Message
from extensions import mail


def send_email(subject, recipients, body= None, html=None):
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

    mail.send(msg)