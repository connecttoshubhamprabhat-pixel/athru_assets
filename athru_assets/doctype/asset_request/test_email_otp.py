import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
import random

# Function to generate a random 6-digit OTP
def generate_otp():
    return str(random.randint(100000, 999999))

# Function to create PDF content with user details
def create_pdf_content(user_input, user_email_id):
    return f"User Details:\nName: {user_input}\nEmail ID: {user_email_id}\n\nThis is a sample PDF file."

# Function to send email with PDF attachment
def send_email_with_attachment(sender_email, app_password, user_input, user_email_id, otp, pdf_filename):
    try:
        smtp_server = "smtp.gmail.com"
        smtp_port = 587

        # Create a MIME object for the email
        msg = MIMEMultipart()
        msg["From"] = sender_email
        msg["To"] = user_email_id
        msg["Subject"] = f"Your OTP sent by Shubham for Test Python Code"

        # Attach the OTP message
        msg.attach(MIMEText(f"{user_input}, Your OTP is: {otp}", "plain"))

        # Attach the PDF file with user details
        pdf_content = create_pdf_content(user_input, user_email_id)
        attachment = MIMEBase("application", "octet-stream")
        attachment.set_payload(pdf_content.encode("utf-8"))
        encoders.encode_base64(attachment)
        attachment.add_header("Content-Disposition", f"attachment; filename={pdf_filename}")
        msg.attach(attachment)

        # Connect to the SMTP server and send the email
        with smtplib.SMTP(smtp_server, smtp_port) as server:
            server.starttls()
            server.login(sender_email, app_password)
            server.sendmail(sender_email, user_email_id, msg.as_string())

        print(f"Email with OTP and PDF attachment sent to {user_email_id}.")
    except Exception as e:
        print(f"Error sending email: {e}")

# Input and Output with email ID validation and OTP
user_input = input("Enter your name: ")
user_email_id = input("Enter email ID: ")

resend_attempts = 0
max_resend_attempts = 5
max_otp_attempts = 5

while resend_attempts < max_resend_attempts:
    # Generate OTP
    otp = generate_otp()

    # Generate a sample PDF file with user details
    pdf_filename = "sample.pdf"
    with open(pdf_filename, "w") as pdf_file:
        pdf_file.write(create_pdf_content(user_input, user_email_id))

    # Send OTP email with PDF attachment
    send_email_with_attachment("career4shubh@gmail.com", "hvjq kaay qzqn rvlj", user_input, user_email_id, otp, pdf_filename)

    # Ask for OTP verification
    otp_attempts = 0
    while otp_attempts < max_otp_attempts:
        entered_otp = input("Enter the OTP received: ")

        # Check if OTP is valid
        if entered_otp == otp:
            print("Email ID verified.")
            break
        else:
            print("Invalid OTP. Please try again.")
            otp_attempts += 1

    # Check if the user wants to resend OTP
    if otp_attempts == max_otp_attempts:
        resend_choice = input("Do you want to resend OTP? (Y/N): ").strip().lower()
        if resend_choice == "y":
            resend_attempts += 1
        else:
            break

print("Verification unsuccessful, try again later")
