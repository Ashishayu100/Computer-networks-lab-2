# smtp_client.py
import smtplib
from email.mime.text import MIMEText

def main():
    sender = "ashishayu100@gmail.com"       # replace with your Gmail
    recipient = "ashraj2024@gmail.com"  # replace with a friend's email
    app_password = "vfax fztc fhrj rjtv"    # generate from Google account

    msg = MIMEText("Hello! This is a test email from Ashish (SMTP Lab).")
    msg["Subject"] = "SMTP Lab Test"
    msg["From"] = sender
    msg["To"] = recipient

    try:
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            print("Connecting to SMTP server...")
            server.login(sender, app_password)
            print("Logged in, sending email...")
            server.sendmail(sender, [recipient], msg.as_string())
            print("Email sent successfully!")
    except Exception as e:
        print("SMTP Error:", e)

if __name__ == "__main__":
    main()
