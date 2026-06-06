from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import sqlite3
import os
from datetime import datetime
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import logging
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)
CORS(app)  # Enable CORS for frontend communication

# Configuration
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'your-secret-key-here')
app.config['DATABASE'] = os.getenv('DATABASE', 'construction.db')

# Email configuration
SMTP_SERVER = 'smtp.gmail.com'
SMTP_PORT = 587
EMAIL_ADDRESS = os.getenv('EMAIL_ADDRESS', 'asconstructiondeveloper2020@gmail.com')
EMAIL_PASSWORD = os.getenv('EMAIL_PASSWORD')  # Use app password for Gmail

# For testing purposes, we'll use a simple print notification
# In production, replace with actual SMTP credentials

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def init_db():
    """Initialize the database with required tables"""
    conn = sqlite3.connect(app.config['DATABASE'])
    cursor = conn.cursor()
    
    # Create contacts table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS contacts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT,
            service TEXT NOT NULL,
            message TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            status TEXT DEFAULT 'new'
        )
    ''')
    
    # Create projects table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT NOT NULL,
            image_url TEXT,
            tags TEXT,
            status TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Create services table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS services (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT NOT NULL,
            icon TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Insert sample data if tables are empty
    cursor.execute('SELECT COUNT(*) FROM projects')
    if cursor.fetchone()[0] == 0:
        sample_projects = [
            ('Modern Residential Complex', 'A contemporary residential development featuring 50 luxury apartments with modern amenities and sustainable design.', 'fas fa-building', 'Residential,Luxury,Modern', 'Completed'),
            ('Commercial Office Building', 'A 15-story commercial complex with state-of-the-art facilities, designed for maximum efficiency and employee comfort.', 'fas fa-city', 'Commercial,Office,High-rise', 'In Progress'),
            ('Heritage Renovation Project', 'Restoration and modernization of a historic building while preserving its architectural heritage and cultural significance.', 'fas fa-monument', 'Renovation,Heritage,Restoration', 'Completed'),
            ('Eco-Friendly Housing', 'Sustainable residential project featuring green building technologies, solar panels, and rainwater harvesting systems.', 'fas fa-leaf', 'Eco-friendly,Sustainable,Green', 'Planning'),
            ('Shopping Mall Development', 'A modern shopping complex with retail spaces, entertainment zones, and parking facilities for 500+ vehicles.', 'fas fa-store', 'Commercial,Retail,Entertainment', 'In Progress'),
            ('Industrial Warehouse', 'Large-scale industrial facility designed for manufacturing and storage with advanced logistics infrastructure.', 'fas fa-warehouse', 'Industrial,Manufacturing,Logistics', 'Completed')
        ]
        
        cursor.executemany('''
            INSERT INTO projects (title, description, image_url, tags, status)
            VALUES (?, ?, ?, ?, ?)
        ''', sample_projects)
    
    cursor.execute('SELECT COUNT(*) FROM services')
    if cursor.fetchone()[0] == 0:
        sample_services = [
            ('Residential Construction', 'Custom homes, renovations, and residential developments with attention to detail and quality craftsmanship.', 'fas fa-home'),
            ('Commercial Construction', 'Office buildings, retail spaces, and commercial complexes designed for functionality and efficiency.', 'fas fa-building'),
            ('Renovation & Remodeling', 'Transform existing spaces with our expert renovation services and modern design solutions.', 'fas fa-tools'),
            ('Design & Planning', 'Comprehensive architectural design and project planning services for all construction needs.', 'fas fa-drafting-compass')
        ]
        
        cursor.executemany('''
            INSERT INTO services (name, description, icon)
            VALUES (?, ?, ?)
        ''', sample_services)
    
    conn.commit()
    conn.close()

def get_db_connection():
    """Get database connection"""
    conn = sqlite3.connect(app.config['DATABASE'])
    conn.row_factory = sqlite3.Row
    return conn

def send_email_notification(contact_data):
    """Send email notification for new contact form submission"""
    try:
        # For demonstration purposes, we'll print the notification
        # In production, uncomment the SMTP code below
        
        notification_message = f"""
        📧 NEW CONTACT FORM SUBMISSION RECEIVED! 📧
        
        ============================================
        Name: {contact_data['name']}
        Email: {contact_data['email']}
        Phone: {contact_data.get('phone', 'Not provided')}
        Service: {contact_data['service']}
        Message: {contact_data['message']}
        
        Submitted at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
        ============================================
        
        This notification would be sent to: {EMAIL_ADDRESS}
        """
        
        print(notification_message)
        logger.info(f"📧 Contact form notification logged: {contact_data['name']}")
        
        # Actual email sending
        if EMAIL_PASSWORD:
            msg = MIMEMultipart()
            msg['From'] = EMAIL_ADDRESS
            msg['To'] = EMAIL_ADDRESS
            msg['Subject'] = f"New Contact Form Submission - {contact_data['name']}"
            
            body = f"""New contact form submission received:
            
            Name: {contact_data['name']}
            Email: {contact_data['email']}
            Phone: {contact_data.get('phone', 'Not provided')}
            Service: {contact_data['service']}
            Message: {contact_data['message']}
            
            Submitted at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"""
            
            msg.attach(MIMEText(body, 'plain'))
            
            server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
            server.starttls()
            server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            text = msg.as_string()
            server.sendmail(EMAIL_ADDRESS, EMAIL_ADDRESS, text)
            server.quit()
            logger.info(f"✅ Email notification sent to {EMAIL_ADDRESS}")
        else:
            logger.warning("⚠️ EMAIL_PASSWORD not set in .env. Skipping actual email sending.")
        
        return True
    except Exception as e:
        logger.error(f"Failed to send email notification: {str(e)}")
        return False

# Routes
@app.route('/')
def index():
    """Serve the main website"""
    return render_template('index.html')

@app.route('/styles.css')
def styles():
    """Serve CSS file"""
    return app.send_static_file('styles.css')

@app.route('/script.js')
def script():
    """Serve JavaScript file"""
    return app.send_static_file('script.js')

@app.route('/admin')
def admin():
    """Serve the admin dashboard"""
    return render_template('admin.html')

@app.route('/admin.css')
def admin_styles():
    """Serve Admin CSS"""
    return app.send_static_file('admin.css')

@app.route('/admin.js')
def admin_script():
    """Serve Admin JS"""
    return app.send_static_file('admin.js')

@app.route('/api/contact', methods=['POST'])
def submit_contact():
    """Handle contact form submissions"""
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['name', 'email', 'service', 'message']
        for field in required_fields:
            if not data.get(field):
                return jsonify({'error': f'{field} is required'}), 400
        
        # Save to database
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO contacts (name, email, phone, service, message)
            VALUES (?, ?, ?, ?, ?)
        ''', (
            data['name'],
            data['email'],
            data.get('phone', ''),
            data['service'],
            data['message']
        ))
        
        conn.commit()
        contact_id = cursor.lastrowid
        conn.close()
        
        # Send email notification
        send_email_notification(data)
        
        logger.info(f"Contact form submitted successfully: ID {contact_id}")
        
        return jsonify({
            'message': 'Contact form submitted successfully',
            'id': contact_id
        }), 201
        
    except Exception as e:
        logger.error(f"Error processing contact form: {str(e)}")
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/api/projects', methods=['GET'])
def get_projects():
    """Get all projects"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id, title, description, image_url, tags, status, created_at, updated_at
            FROM projects
            ORDER BY created_at DESC
        ''')
        
        projects = []
        for row in cursor.fetchall():
            project = {
                'id': row['id'],
                'title': row['title'],
                'description': row['description'],
                'image_url': row['image_url'],
                'tags': row['tags'].split(',') if row['tags'] else [],
                'status': row['status'],
                'created_at': row['created_at'],
                'updated_at': row['updated_at']
            }
            projects.append(project)
        
        conn.close()
        
        return jsonify(projects), 200
        
    except Exception as e:
        logger.error(f"Error fetching projects: {str(e)}")
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/api/projects/<int:project_id>', methods=['GET'])
def get_project(project_id):
    """Get a specific project by ID"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id, title, description, image_url, tags, status, created_at, updated_at
            FROM projects
            WHERE id = ?
        ''', (project_id,))
        
        row = cursor.fetchone()
        conn.close()
        
        if not row:
            return jsonify({'error': 'Project not found'}), 404
        
        project = {
            'id': row['id'],
            'title': row['title'],
            'description': row['description'],
            'image_url': row['image_url'],
            'tags': row['tags'].split(',') if row['tags'] else [],
            'status': row['status'],
            'created_at': row['created_at'],
            'updated_at': row['updated_at']
        }
        
        return jsonify(project), 200
        
    except Exception as e:
        logger.error(f"Error fetching project {project_id}: {str(e)}")
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/api/services', methods=['GET'])
def get_services():
    """Get all services"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id, name, description, icon, created_at
            FROM services
            ORDER BY id
        ''')
        
        services = []
        for row in cursor.fetchall():
            service = {
                'id': row['id'],
                'name': row['name'],
                'description': row['description'],
                'icon': row['icon'],
                'created_at': row['created_at']
            }
            services.append(service)
        
        conn.close()
        
        return jsonify(services), 200
        
    except Exception as e:
        logger.error(f"Error fetching services: {str(e)}")
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/api/contacts', methods=['GET'])
def get_contacts():
    """Get all contact submissions (admin only)"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id, name, email, phone, service, message, created_at, status
            FROM contacts
            ORDER BY created_at DESC
        ''')
        
        contacts = []
        for row in cursor.fetchall():
            contact = {
                'id': row['id'],
                'name': row['name'],
                'email': row['email'],
                'phone': row['phone'],
                'service': row['service'],
                'message': row['message'],
                'created_at': row['created_at'],
                'status': row['status']
            }
            contacts.append(contact)
        
        conn.close()
        
        return jsonify(contacts), 200
        
    except Exception as e:
        logger.error(f"Error fetching contacts: {str(e)}")
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/api/contacts/<int:contact_id>/status', methods=['PUT'])
def update_contact_status(contact_id):
    """Update contact status (admin only)"""
    try:
        data = request.get_json()
        new_status = data.get('status')
        
        if not new_status:
            return jsonify({'error': 'Status is required'}), 400
        
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            UPDATE contacts
            SET status = ?, updated_at = CURRENT_TIMESTAMP
            WHERE id = ?
        ''', (new_status, contact_id))
        
        if cursor.rowcount == 0:
            conn.close()
            return jsonify({'error': 'Contact not found'}), 404
        
        conn.commit()
        conn.close()
        
        return jsonify({'message': 'Contact status updated successfully'}), 200
        
    except Exception as e:
        logger.error(f"Error updating contact status: {str(e)}")
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/api/contacts/<int:contact_id>', methods=['DELETE'])
def delete_contact(contact_id):
    """Delete a contact submission (admin only)"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('DELETE FROM contacts WHERE id = ?', (contact_id,))
        
        if cursor.rowcount == 0:
            conn.close()
            return jsonify({'error': 'Contact not found'}), 404
            
        conn.commit()
        conn.close()
        
        return jsonify({'message': 'Contact deleted successfully'}), 200
        
    except Exception as e:
        logger.error(f"Error deleting contact {contact_id}: {str(e)}")
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get website statistics"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Get project count by status
        cursor.execute('''
            SELECT status, COUNT(*) as count
            FROM projects
            GROUP BY status
        ''')
        project_stats = {row['status']: row['count'] for row in cursor.fetchall()}
        
        # Get total contacts
        cursor.execute('SELECT COUNT(*) as count FROM contacts')
        total_contacts = cursor.fetchone()['count']
        
        # Get contacts by service
        cursor.execute('''
            SELECT service, COUNT(*) as count
            FROM contacts
            GROUP BY service
        ''')
        service_stats = {row['service']: row['count'] for row in cursor.fetchall()}
        
        conn.close()
        
        stats = {
            'projects': project_stats,
            'total_contacts': total_contacts,
            'contacts_by_service': service_stats
        }
        
        return jsonify(stats), 200
        
    except Exception as e:
        logger.error(f"Error fetching stats: {str(e)}")
        return jsonify({'error': 'Internal server error'}), 500

# Error handlers
@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error'}), 500

# Initialize database on startup
if __name__ == '__main__':
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5000)
