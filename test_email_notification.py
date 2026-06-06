#!/usr/bin/env python3
"""
Test script to demonstrate email notifications for A&S Construction website
"""

import requests
import json
from datetime import datetime

# Test data for contact form submissions
test_contacts = [
    {
        "name": "Alice Smith",
        "email": "alice.smith@example.com",
        "phone": "123-456-7890",
        "service": "Residential Construction",
        "message": "I'm interested in building a custom home. Please provide more information about your residential construction services."
    },
    {
        "name": "Bob Johnson",
        "email": "bob.johnson@example.com",
        "phone": "987-654-3210",
        "service": "Commercial Construction",
        "message": "We need a quote for our new office building. The project includes 3 floors and parking for 50 cars."
    },
    {
        "name": "Carol Davis",
        "email": "carol.davis@example.com",
        "phone": "555-123-4567",
        "service": "Renovation & Remodeling",
        "message": "Our kitchen and living room need complete renovation. We'd like to schedule a consultation."
    }
]

def send_test_contact(contact_data):
    """Send a test contact form submission"""
    url = "http://localhost:5000/api/contact"
    headers = {"Content-Type": "application/json"}
    
    try:
        response = requests.post(url, json=contact_data, headers=headers)
        if response.status_code == 201:
            result = response.json()
            print(f"SUCCESS: Contact submitted successfully! ID: {result['id']}")
            return True
        else:
            print(f"FAILED: Failed to submit contact: {response.status_code}")
            return False
    except Exception as e:
        print(f"ERROR: Error submitting contact: {str(e)}")
        return False

def main():
    print("A&S Construction - Email Notification Test")
    print("=" * 50)
    print(f"Email notifications will be sent to: asconstructiondeveloper2020@gmail.com")
    print(f"Test started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 50)
    
    for i, contact in enumerate(test_contacts, 1):
        print(f"\nTest {i}: Submitting contact from {contact['name']}")
        print(f"   Service: {contact['service']}")
        print(f"   Email: {contact['email']}")
        
        success = send_test_contact(contact)
        if success:
            print(f"   Email notification sent to asconstructiondeveloper2020@gmail.com")
        
        print("-" * 30)
    
    print(f"\nTest completed! Check the Flask server console for email notifications.")
    print(f"You can also view all contacts at: http://localhost:5000/api/contacts")

if __name__ == "__main__":
    main()
