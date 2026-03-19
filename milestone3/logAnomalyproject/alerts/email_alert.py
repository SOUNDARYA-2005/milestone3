import smtplib
from email.mime.text import MIMEText

def send_alert():

    sender = "your_email@gmail.com"
    password = "your_password"
    receiver = "receiver@gmail.com"

    message = MIMEText("⚠ Anomaly detected in system logs")

    message['Subject'] = "Log Alert"
    message['From'] = sender
    message['To'] = receiver

    server = smtplib.SMTP_SSL("smtp.gmail.com",465)

    server.login(sender,password)

    server.sendmail(sender,receiver,message.as_string())

    server.quit()

    print("Alert Sent Successfully")