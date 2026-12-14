# Project 1: Auto Email Sender

# Step 1: import python library
import smtplib # send email
import ssl # create a secure and encrypted connection
from email.message import EmailMessage # create email template
# from main library import sublibrary

# Step 2: create a function to send email
# def function_name(parameter):
def send_email(sender_email, app_password, recipient_email, subject, message):
  # Step 2.1: create an email
  msg = EmailMessage() # activate library to open an empty email template
  msg['From'] = sender_email
  msg['To'] = recipient_email
  msg['Subject'] = subject
  msg.set_content(message)

  # Step 2.2: setup secure connection with email server
  with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
    server.login(sender_email, app_password)
    server.send_message(msg)
    print('Email sent successfully!')

# Step 3: Provide specific information - input()
sender_email = 'example1.codegen@gmail.com'
app_password = 'nbujmcnefkjsafyu'
recipient_email = input('Enter your email address: ')
subject = input('Enter your subject: ')
message = input('Enter your message: ')

# Step 4: Activate send_email()
send_email(sender_email, app_password, recipient_email, subject, message)
