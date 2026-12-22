"""
Email Configuration for A & S Vertex Construction Website
===============================================

To enable actual email notifications, follow these steps:

1. Gmail Setup:
   - Go to your Google Account settings
   - Enable 2-Factor Authentication
   - Generate an App Password for this application
   - Use the App Password (not your regular password)

2. Update the settings below:
"""

# Email Configuration
EMAIL_SETTINGS = {
    'smtp_server': 'smtp.gmail.com',
    'smtp_port': 587,
    'email_address': 'asconstructiondeveloper2020@gmail.com',
    'email_password': 'YOUR_APP_PASSWORD_HERE',  # Replace with your Gmail App Password
    'use_tls': True
}

# Alternative email providers (uncomment to use):
"""
# Outlook/Hotmail
EMAIL_SETTINGS = {
    'smtp_server': 'smtp-mail.outlook.com',
    'smtp_port': 587,
    'email_address': 'your-email@outlook.com',
    'email_password': 'your-password',
    'use_tls': True
}

# Yahoo Mail
EMAIL_SETTINGS = {
    'smtp_server': 'smtp.mail.yahoo.com',
    'smtp_port': 587,
    'email_address': 'your-email@yahoo.com',
    'email_password': 'your-app-password',
    'use_tls': True
}
"""

def get_email_settings():
    """Get email configuration settings"""
    return EMAIL_SETTINGS

def is_email_configured():
    """Check if email is properly configured"""
    return EMAIL_SETTINGS['email_password'] != 'YOUR_APP_PASSWORD_HERE'

# Instructions for Gmail App Password:
GMAIL_INSTRUCTIONS = """
Gmail App Password Setup:
========================

1. Go to https://myaccount.google.com/
2. Click on "Security" in the left sidebar
3. Under "Signing in to Google", click "2-Step Verification"
4. If not enabled, enable 2-Step Verification first
5. After enabling 2-Step Verification, go back to Security
6. Under "Signing in to Google", click "App passwords"
7. Select "Mail" and "Other (custom name)"
8. Enter "A & S Vertex Construction Website" as the name
9. Click "Generate"
10. Copy the 16-character password (no spaces)
11. Replace 'YOUR_APP_PASSWORD_HERE' in this file with that password

Note: Use the App Password, NOT your regular Gmail password!
"""

if __name__ == "__main__":
    print("A & S Vertex Construction - Email Configuration")
    print("=" * 40)
    print(f"Email Address: {EMAIL_SETTINGS['email_address']}")
    print(f"SMTP Server: {EMAIL_SETTINGS['smtp_server']}")
    print(f"SMTP Port: {EMAIL_SETTINGS['smtp_port']}")
    print(f"Configured: {'Yes' if is_email_configured() else 'No'}")
    
    if not is_email_configured():
        print("\n" + GMAIL_INSTRUCTIONS)
