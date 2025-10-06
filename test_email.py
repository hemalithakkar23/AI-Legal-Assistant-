# Test Email Script
# Run this to test your Gmail configuration

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

def test_email():
    print("🧪 Testing Gmail SMTP Configuration")
    print("=" * 50)
    
    sender_email = os.getenv("SENDER_EMAIL")
    sender_password = os.getenv("SENDER_PASSWORD")
    
    if not sender_email or not sender_password:
        print("❌ Email credentials not found in .env file")
        print("📝 Add these to your .env file:")
        print("   SENDER_EMAIL=your_gmail@gmail.com")
        print("   SENDER_PASSWORD=your_app_password")
        return
    
    print(f"📧 From: {sender_email}")
    print(f"🔑 Password: {'*' * len(sender_password)}")
    
    # Test email details
    test_email_addr = input("Enter email address to send test email: ")
    subject = "Test Email from Legal Assistant"
    body = """
Hello!

This is a test email from your Legal Assistant System.

If you receive this email, your Gmail SMTP configuration is working correctly!

Best regards,
Legal Assistant System
"""
    
    try:
        print(f"\n📤 Sending test email to: {test_email_addr}")
        
        # Create message
        msg = MIMEMultipart()
        msg['From'] = sender_email
        msg['To'] = test_email_addr
        msg['Subject'] = subject
        msg.attach(MIMEText(body, 'plain'))
        
        # Create SMTP session
        print("🔌 Connecting to Gmail SMTP server...")
        server = smtplib.SMTP("smtp.gmail.com", 587)
        
        print("🔐 Starting TLS encryption...")
        server.starttls()
        
        print("🔑 Logging in to Gmail...")
        server.login(sender_email, sender_password)
        
        print("📤 Sending email...")
        text = msg.as_string()
        server.sendmail(sender_email, test_email_addr, text)
        server.quit()
        
        print(f"✅ Test email sent successfully!")
        print(f"📬 Check {test_email_addr} inbox (and spam folder)")
        print(f"📧 Subject: {subject}")
        
    except smtplib.SMTPAuthenticationError as e:
        print(f"❌ Authentication failed: {e}")
        print("💡 Make sure you're using Gmail App Password, not regular password")
        print("💡 Generate App Password: Google Account → Security → App Passwords")
        
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_email()
