# Email Setup Script for Legal Assistant
# Run this script to set up email sending

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import getpass

def setup_email():
    print("📧 Legal Assistant Email Setup")
    print("=" * 40)
    
    # Get email credentials from user
    sender_email = input("Enter your Gmail address: ")
    sender_password = getpass.getpass("Enter your Gmail App Password: ")
    
    # Test email configuration
    print(f"\n🧪 Testing email configuration...")
    
    try:
        # Create SMTP session
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender_email, sender_password)
        
        # Send test email to yourself
        test_email = input("Enter test email address to send test email: ")
        
        msg = MIMEMultipart()
        msg['From'] = sender_email
        msg['To'] = test_email
        msg['Subject'] = "Test Email from Legal Assistant"
        
        body = "This is a test email from Legal Assistant System. If you receive this, email configuration is working!"
        msg.attach(MIMEText(body, 'plain'))
        
        text = msg.as_string()
        server.sendmail(sender_email, test_email, text)
        server.quit()
        
        print(f"✅ Test email sent successfully to {test_email}")
        print(f"✅ Email configuration is working!")
        
        # Save credentials to .env file
        with open(".env", "a") as f:
            f.write(f"\nSENDER_EMAIL={sender_email}\n")
            f.write(f"SENDER_PASSWORD={sender_password}\n")
        
        print(f"✅ Credentials saved to .env file")
        print(f"✅ Your Legal Assistant can now send real emails!")
        
    except Exception as e:
        print(f"❌ Email setup failed: {str(e)}")
        print(f"📝 Make sure you have:")
        print(f"   1. Enabled 2-Factor Authentication on Gmail")
        print(f"   2. Generated an App Password")
        print(f"   3. Used the App Password (not your regular password)")

if __name__ == "__main__":
    setup_email()
