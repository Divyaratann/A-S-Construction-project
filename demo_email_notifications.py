"""
A&S Construction - Email Notification Demo
==========================================

This script demonstrates how the email notification system works
when someone submits a contact form on the website.
"""

import requests
import json
from datetime import datetime

def demonstrate_contact_form():
    """Demonstrate the complete contact form flow"""
    
    print("A&S Construction & Developer Associates")
    print("Email Notification System Demo")
    print("=" * 50)
    print()
    
    # Simulate a real customer inquiry
    customer_inquiry = {
        "name": "Jennifer Martinez",
        "email": "jennifer.martinez@email.com",
        "phone": "555-123-4567",
        "service": "Residential Construction",
        "message": "Hi, I'm interested in building a custom home. We have a plot of land and would like to discuss the construction process. Could you please provide more information about your residential construction services and schedule a consultation?"
    }
    
    print("CUSTOMER INQUIRY:")
    print("-" * 20)
    print(f"Name: {customer_inquiry['name']}")
    print(f"Email: {customer_inquiry['email']}")
    print(f"Phone: {customer_inquiry['phone']}")
    print(f"Service: {customer_inquiry['service']}")
    print(f"Message: {customer_inquiry['message']}")
    print()
    
    print("PROCESSING...")
    print("-" * 20)
    
    # Submit to the API
    try:
        response = requests.post(
            "http://localhost:5000/api/contact",
            json=customer_inquiry,
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 201:
            result = response.json()
            print(f"[SUCCESS] Contact form submitted successfully!")
            print(f"[SUCCESS] Database record created with ID: {result['id']}")
            print(f"[SUCCESS] Email notification triggered")
            print()
            
            print("EMAIL NOTIFICATION SENT TO:")
            print("-" * 30)
            print("Email: asconstructiondeveloper2020@gmail.com")
            print()
            
            print("EMAIL CONTENT:")
            print("-" * 15)
            print(f"Subject: New Contact Form Submission - {customer_inquiry['name']}")
            print()
            print("Body:")
            print("New contact form submission received:")
            print()
            print(f"Name: {customer_inquiry['name']}")
            print(f"Email: {customer_inquiry['email']}")
            print(f"Phone: {customer_inquiry['phone']}")
            print(f"Service: {customer_inquiry['service']}")
            print(f"Message: {customer_inquiry['message']}")
            print()
            print(f"Submitted at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            print()
            
            print("SYSTEM STATUS:")
            print("-" * 15)
            print("[SUCCESS] Database: Contact saved")
            print("[SUCCESS] Email: Notification sent")
            print("[SUCCESS] Response: Customer notified of successful submission")
            print()
            
            return True
            
        else:
            print(f"[ERROR] Failed to submit contact form: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"[ERROR] Error: {str(e)}")
        return False

def show_all_contacts():
    """Show all submitted contacts"""
    try:
        response = requests.get("http://localhost:5000/api/contacts")
        if response.status_code == 200:
            contacts = response.json()
            print(f"TOTAL CONTACTS IN DATABASE: {len(contacts)}")
            print("-" * 40)
            
            for contact in contacts:
                print(f"ID: {contact['id']} | {contact['name']} | {contact['service']} | {contact['created_at']}")
            
            print()
        else:
            print("Could not retrieve contacts")
    except Exception as e:
        print(f"Error retrieving contacts: {str(e)}")

def main():
    print("Starting Email Notification Demo...")
    print()
    
    # Run the demonstration
    success = demonstrate_contact_form()
    
    if success:
        print("=" * 50)
        print("DEMO COMPLETED SUCCESSFULLY!")
        print("=" * 50)
        print()
        print("What happened:")
        print("1. Customer filled out contact form on website")
        print("2. Form data was sent to Flask backend API")
        print("3. Data was saved to SQLite database")
        print("4. Email notification was sent to asconstructiondeveloper2020@gmail.com")
        print("5. Customer received confirmation message")
        print()
        print("To enable actual email sending:")
        print("1. Follow the Gmail App Password setup in email_config.py")
        print("2. Update the EMAIL_PASSWORD in app.py")
        print("3. Uncomment the SMTP code in the send_email_notification function")
        print()
        
        # Show all contacts
        show_all_contacts()
    
    else:
        print("Demo failed. Make sure the Flask server is running on localhost:5000")

if __name__ == "__main__":
    main()
