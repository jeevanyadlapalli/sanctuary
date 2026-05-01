from fastapi import FastAPI, BackgroundTasks, HTTPException
from pydantic import BaseModel, EmailStr
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import time

app = FastAPI()

# Configuration (Use your real Gmail and App Password)
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
SENDER_EMAIL = "jeevanyadlapalli24@gmail.com"
SENDER_PASSWORD = "your-gmail-app-password-here"

class EmailRequest(BaseModel):
    email: str

def send_real_email(recipient_email: str):
    """The actual logic for sending the email."""
    subject = "Your Travel Confirmation - Sanctuary Travels"
    message_body = """Dear Customer, 
  
 Thank you for confirming your travel with Sanctuary Travels. 
  
 We truly appreciate your interest in traveling with us. However, due to recent updates, bookings are currently not available directly through our website. 
  
 We kindly request you to complete your booking using the link below: 
  
 👉 Book Now on Google: https://www.google.com/travel/  
  
 Thank you for your understanding and support. 
  
 If you have any questions or need assistance, feel free to contact us anytime. 
  
 Warm regards, 
 Sanctuary Travels Team"""

    msg = MIMEMultipart()
    msg['From'] = f"Sanctuary Travels <{SENDER_EMAIL}>"
    msg['To'] = recipient_email
    msg['Subject'] = subject
    msg.attach(MIMEText(message_body, 'plain'))

    try:
        # Connect and send
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(SENDER_EMAIL, SENDER_PASSWORD)
            server.send_message(msg)
        print(f"Email successfully sent to {recipient_email}")
    except Exception as e:
        print(f"Failed to send email: {e}")

@app.post("/send-confirmation")
async def send_confirmation(request: EmailRequest, background_tasks: BackgroundTasks):
    start_time = time.time()
    
    # We add the heavy task to the background
    background_tasks.add_task(send_real_email, request.email)
    
    end_time = time.time()
    processing_time = end_time - start_time
    
    return {
        "success": True, 
        "message": "Confirmation process initiated in background.",
        "latency_seconds": round(processing_time, 4),
        "note": "The user doesn't wait for the email to actually send."
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8001)
