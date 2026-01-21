import csv
import os
from datetime import datetime, timedelta
import random

def create_input_directory():
    """Create input_data directory if it doesn't exist"""
    os.makedirs('input_data', exist_ok=True)

def create_app_store_reviews():
    """Create mock app store reviews CSV"""
    reviews = [
        {
            'review_id': 'R001',
            'platform': 'Google Play',
            'rating': 1,
            'review_text': 'App crashes every time I try to save my work. Lost all my data twice now! This is unacceptable. Using Android 13 on Samsung Galaxy S22.',
            'user_name': 'John D.',
            'date': '2025-01-09',
            'app_version': '2.1.3'
        },
        {
            'review_id': 'R002',
            'platform': 'App Store',
            'rating': 5,
            'review_text': 'Amazing app! Love the new dark mode feature. The interface is clean and intuitive. Works perfectly on my iPhone 15.',
            'user_name': 'Sarah M.',
            'date': '2025-01-09',
            'app_version': '2.2.0'
        },
        {
            'review_id': 'R003',
            'platform': 'Google Play',
            'rating': 4,
            'review_text': 'Would love to see a cloud backup feature. Please add automatic sync across devices! Otherwise great app.',
            'user_name': 'Mike T.',
            'date': '2025-01-08',
            'app_version': '2.1.3'
        },
        {
            'review_id': 'R004',
            'platform': 'App Store',
            'rating': 2,
            'review_text': 'Login not working since last update. I enter my credentials and it just spins forever. Tried reinstalling but no luck. iPhone 14 Pro, iOS 17.2.',
            'user_name': 'Emma W.',
            'date': '2025-01-08',
            'app_version': '2.2.0'
        },
        {
            'review_id': 'R005',
            'platform': 'Google Play',
            'rating': 3,
            'review_text': 'App is too expensive for what it offers. The premium features should be included in the basic plan. Poor value compared to competitors.',
            'user_name': 'Alex K.',
            'date': '2025-01-07',
            'app_version': '2.1.3'
        },
        {
            'review_id': 'R006',
            'platform': 'App Store',
            'rating': 1,
            'review_text': 'Data sync is completely broken. My notes are not syncing between my iPad and iPhone. This defeats the whole purpose of the app!',
            'user_name': 'Lisa P.',
            'date': '2025-01-07',
            'app_version': '2.2.0'
        },
        {
            'review_id': 'R007',
            'platform': 'Google Play',
            'rating': 5,
            'review_text': 'Best productivity app I have ever used! The offline mode is fantastic and the widgets are super helpful.',
            'user_name': 'David R.',
            'date': '2025-01-06',
            'app_version': '2.1.3'
        },
        {
            'review_id': 'R008',
            'platform': 'App Store',
            'rating': 4,
            'review_text': 'Please add support for Apple Pencil pressure sensitivity. Would make this app perfect for note-taking on iPad!',
            'user_name': 'Rachel B.',
            'date': '2025-01-06',
            'app_version': '2.2.0'
        },
        {
            'review_id': 'R009',
            'platform': 'Google Play',
            'rating': 1,
            'review_text': 'Cannot export my data. The export button just shows an error "Failed to generate file". Need this fixed ASAP!',
            'user_name': 'Tom H.',
            'date': '2025-01-05',
            'app_version': '2.1.3'
        },
        {
            'review_id': 'R010',
            'platform': 'App Store',
            'rating': 2,
            'review_text': 'Battery drain is insane. App uses 40% battery in just 2 hours of use. Something is wrong with background sync.',
            'user_name': 'Nina S.',
            'date': '2025-01-05',
            'app_version': '2.2.0'
        },
        {
            'review_id': 'R011',
            'platform': 'Google Play',
            'rating': 5,
            'review_text': 'Excellent app with great customer support. They responded to my question within hours. Highly recommended!',
            'user_name': 'Chris L.',
            'date': '2025-01-04',
            'app_version': '2.1.3'
        },
        {
            'review_id': 'R012',
            'platform': 'App Store',
            'rating': 3,
            'review_text': 'Good app but missing collaboration features. Would like to share notes with team members and have real-time editing.',
            'user_name': 'James K.',
            'date': '2025-01-04',
            'app_version': '2.2.0'
        },
        {
            'review_id': 'R013',
            'platform': 'Google Play',
            'rating': 1,
            'review_text': 'CHECK OUT MY WEBSITE FOR CHEAP DEALS!!! www.spam-site.com BUY NOW!!!',
            'user_name': 'SpamBot123',
            'date': '2025-01-03',
            'app_version': '2.1.0'
        },
        {
            'review_id': 'R014',
            'platform': 'App Store',
            'rating': 4,
            'review_text': 'Really good app. Only complaint is that search is slow when you have lots of notes. Please optimize search performance.',
            'user_name': 'Sophie M.',
            'date': '2025-01-03',
            'app_version': '2.2.0'
        },
        {
            'review_id': 'R015',
            'platform': 'Google Play',
            'rating': 2,
            'review_text': 'Keep getting notification spam even though I turned them off in settings. Very annoying! Please fix this bug.',
            'user_name': 'Mark J.',
            'date': '2025-01-02',
            'app_version': '2.1.3'
        }
    ]

    filename = 'input_data/app_store_reviews.csv'
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['review_id', 'platform', 'rating', 'review_text', 'user_name', 'date', 'app_version'])
        writer.writeheader()
        writer.writerows(reviews)

    print(f"✓ Created {filename} with {len(reviews)} reviews")

def create_support_emails():
    """Create mock support emails CSV"""
    emails = [
        {
            'email_id': 'E001',
            'subject': 'Critical: Data Loss After Update',
            'body': 'Hello, I updated to version 2.2.0 yesterday and now all my notes from the past month are missing. I had over 100 important work notes. This is a critical issue. I am using iPhone 14 Pro with iOS 17.2. Please help recover my data urgently!',
            'sender_email': 'user1@example.com',
            'timestamp': '2025-01-09 10:30:00',
            'priority': 'High'
        },
        {
            'email_id': 'E002',
            'subject': 'Feature Request: Export to PDF',
            'body': 'Hi team, I love your app and use it daily. Would it be possible to add PDF export functionality? This would be incredibly helpful for sharing notes with colleagues who do not have the app. Thanks!',
            'sender_email': 'user2@example.com',
            'timestamp': '2025-01-09 14:15:00',
            'priority': ''
        },
        {
            'email_id': 'E003',
            'subject': 'App Freeze When Attaching Images',
            'body': 'Whenever I try to attach an image larger than 5MB, the app freezes completely and I have to force close it. This happens every single time. Device: Samsung Galaxy S23 Ultra, Android 14, App version 2.1.3. Steps to reproduce: 1) Open a note 2) Tap attach image 3) Select any image over 5MB 4) App freezes.',
            'sender_email': 'user3@example.com',
            'timestamp': '2025-01-08 09:45:00',
            'priority': ''
        },
        {
            'email_id': 'E004',
            'subject': 'Thank You!',
            'body': 'Just wanted to send a quick email to say thank you for creating such an amazing app. It has completely transformed how I organize my work. The recent updates have been fantastic. Keep up the great work!',
            'sender_email': 'user4@example.com',
            'timestamp': '2025-01-08 16:20:00',
            'priority': 'Low'
        },
        {
            'email_id': 'E005',
            'subject': 'Cannot Login - Urgent',
            'body': 'I cannot login to my account. I enter the correct email and password but get error "Authentication failed". I tried resetting my password but I am not receiving the reset email. I have important client notes in my account that I need access to immediately. Please help!',
            'sender_email': 'user5@example.com',
            'timestamp': '2025-01-07 11:00:00',
            'priority': 'High'
        },
        {
            'email_id': 'E006',
            'subject': 'Suggestion: Dark Mode Improvements',
            'body': 'Love the new dark mode but the contrast on some UI elements is too low. Specifically, the placeholder text in search bars is hard to read. Could you increase the contrast? Also, would be great to have an auto dark mode that switches based on time of day.',
            'sender_email': 'user6@example.com',
            'timestamp': '2025-01-07 15:30:00',
            'priority': ''
        },
        {
            'email_id': 'E007',
            'subject': 'Billing Issue - Double Charged',
            'body': 'I was charged twice for my monthly subscription on January 5th. Please refund one of the charges. My credit card shows two charges of $9.99 each. This is very frustrating and I expect better from your company.',
            'sender_email': 'user7@example.com',
            'timestamp': '2025-01-06 13:10:00',
            'priority': 'Medium'
        },
        {
            'email_id': 'E008',
            'subject': 'Feature Request: Voice Notes',
            'body': 'Would love to see voice note recording feature added to the app. It would be perfect for quick note-taking when typing is not convenient. Integration with speech-to-text would be even better!',
            'sender_email': 'user8@example.com',
            'timestamp': '2025-01-06 10:05:00',
            'priority': ''
        },
        {
            'email_id': 'E009',
            'subject': 'Sync Error - Notes Not Updating',
            'body': 'My notes are not syncing properly between devices. I make changes on my phone but they do not appear on my tablet. Sometimes it works, sometimes it does not. Using iPad Pro 2024 and iPhone 15 Pro Max, both on latest app version 2.2.0.',
            'sender_email': 'user9@example.com',
            'timestamp': '2025-01-05 14:50:00',
            'priority': ''
        },
        {
            'email_id': 'E010',
            'subject': 'Spam Report',
            'body': 'I keep receiving spam notifications from your app about premium features even though I already have a premium subscription. Please stop sending these!',
            'sender_email': 'user10@example.com',
            'timestamp': '2025-01-05 09:30:00',
            'priority': ''
        }
    ]

    filename = 'input_data/support_emails.csv'
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['email_id', 'subject', 'body', 'sender_email', 'timestamp', 'priority'])
        writer.writeheader()
        writer.writerows(emails)

    print(f"✓ Created {filename} with {len(emails)} emails")

def create_expected_classifications():
    """Create expected classifications for validation"""
    classifications = [
        {'source_id': 'R001', 'source_type': 'Review', 'category': 'Bug', 'priority': 'Critical', 'technical_details': 'Android 13, Samsung Galaxy S22, data loss, crashes on save', 'suggested_title': '[BUG] App crashes when saving - data loss'},
        {'source_id': 'R002', 'source_type': 'Review', 'category': 'Praise', 'priority': 'Low', 'technical_details': 'iPhone 15, positive feedback', 'suggested_title': '[PRAISE] Positive feedback on dark mode'},
        {'source_id': 'R003', 'source_type': 'Review', 'category': 'Feature Request', 'priority': 'Medium', 'technical_details': 'Cloud backup, cross-device sync', 'suggested_title': '[FEATURE] Add cloud backup and sync'},
        {'source_id': 'R004', 'source_type': 'Review', 'category': 'Bug', 'priority': 'High', 'technical_details': 'iPhone 14 Pro, iOS 17.2, login infinite spinner', 'suggested_title': '[BUG] Login not working after update'},
        {'source_id': 'R005', 'source_type': 'Review', 'category': 'Complaint', 'priority': 'Medium', 'technical_details': 'Pricing concern', 'suggested_title': '[COMPLAINT] Pricing too high'},
        {'source_id': 'R006', 'source_type': 'Review', 'category': 'Bug', 'priority': 'High', 'technical_details': 'iPad and iPhone sync broken', 'suggested_title': '[BUG] Data sync not working between devices'},
        {'source_id': 'R013', 'source_type': 'Review', 'category': 'Spam', 'priority': 'Low', 'technical_details': 'Promotional spam', 'suggested_title': '[SPAM] Promotional content'},
        {'source_id': 'E001', 'source_type': 'Email', 'category': 'Bug', 'priority': 'Critical', 'technical_details': 'Data loss after update, version 2.2.0, iPhone 14 Pro', 'suggested_title': '[BUG] Data loss after v2.2.0 update'},
        {'source_id': 'E002', 'source_type': 'Email', 'category': 'Feature Request', 'priority': 'Medium', 'technical_details': 'PDF export functionality', 'suggested_title': '[FEATURE] Add PDF export'},
        {'source_id': 'E003', 'source_type': 'Email', 'category': 'Bug', 'priority': 'High', 'technical_details': 'App freeze with images >5MB, Samsung S23 Ultra, Android 14', 'suggested_title': '[BUG] App freezes when attaching large images'},
    ]

    filename = 'input_data/expected_classifications.csv'
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['source_id', 'source_type', 'category', 'priority', 'technical_details', 'suggested_title'])
        writer.writeheader()
        writer.writerows(classifications)

    print(f"✓ Created {filename} with {len(classifications)} expected classifications")

if __name__ == "__main__":
    print("Creating mock CSV data files...\n")
    create_input_directory()
    create_app_store_reviews()
    create_support_emails()
    create_expected_classifications()
    print("\n✓ All mock data files created successfully!")
    print("\nFiles created:")
    print("  - input_data/app_store_reviews.csv")
    print("  - input_data/support_emails.csv")
    print("  - input_data/expected_classifications.csv")