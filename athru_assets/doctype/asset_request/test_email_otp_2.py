from twilio.rest import Client  # Install the twilio library using: pip install twilio
import random

# Function to generate a random 6-digit OTP
def generate_otp():
    return str(random.randint(100000, 999999))

# Function to send OTP via SMS using Twilio
def send_sms_with_otp(account_sid, auth_token, from_number, to_number, otp):
    try:
        client = Client(account_sid, auth_token)

        message = client.messages.create(
            body=f"Your OTP is: {otp}",
            from_=from_number,
            to=to_number
        )

        print(f"SMS with OTP sent to {to_number}. SID: {message.sid}")
    except Exception as e:
        print(f"Error sending SMS: {e}")

# Input and Output with phone number validation and OTP
user_input = input("Enter your name: ")
user_phone_number = input("Enter phone number (with country code, e.g., +1234567890): ")

resend_attempts = 0
max_resend_attempts = 5
max_otp_attempts = 5

# Twilio credentials
account_sid = "YOUR_TWILIO_ACCOUNT_SID"
auth_token = "7af336e2b0c7f8eb5cb57e1632d12f34"
twilio_from_number = "+917978445665"

while resend_attempts < max_resend_attempts:
    # Generate OTP
    otp = generate_otp()

    # Send OTP via SMS
    send_sms_with_otp(account_sid, auth_token, twilio_from_number, user_phone_number, otp)

    # Ask for OTP verification
    otp_attempts = 0
    while otp_attempts < max_otp_attempts:
        entered_otp = input("Enter the OTP received: ")

        # Check if OTP is valid
        if entered_otp == otp:
            print("Phone number verified.")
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
