-- Sample data for A&S Construction & Developer Associates
-- This file contains sample data to populate the database

-- Insert additional sample projects
INSERT INTO projects (title, description, image_url, tags, status) VALUES
('Luxury Villa Development', 'Exclusive gated community featuring 20 luxury villas with private gardens, swimming pools, and premium amenities.', 'fas fa-home', 'Luxury,Residential,Villa', 'Completed'),
('Tech Campus Construction', 'Modern technology campus with state-of-the-art facilities, green building certification, and smart building systems.', 'fas fa-laptop', 'Commercial,Tech,Green', 'In Progress'),
('Hospital Renovation', 'Complete renovation of a 200-bed hospital including new ICU, emergency department, and patient care facilities.', 'fas fa-hospital', 'Healthcare,Renovation,Medical', 'Planning'),
('Sports Complex', 'Multi-purpose sports complex with indoor courts, swimming pool, gymnasium, and outdoor fields.', 'fas fa-futbol', 'Sports,Recreation,Public', 'In Progress'),
('Mixed-Use Development', 'Urban mixed-use development combining retail, office, and residential spaces in a sustainable design.', 'fas fa-city', 'Mixed-use,Urban,Sustainable', 'Completed');

-- Insert sample testimonials
INSERT INTO testimonials (customer_name, customer_email, project_id, rating, testimonial, is_approved) VALUES
('John Smith', 'john.smith@email.com', 1, 5, 'A&S Construction delivered our dream home exactly as promised. The quality of work and attention to detail was exceptional. Highly recommended!', TRUE),
('Sarah Johnson', 'sarah.j@email.com', 2, 5, 'Professional team, on-time delivery, and excellent communication throughout the project. Our office building exceeded expectations.', TRUE),
('Michael Brown', 'm.brown@email.com', 3, 4, 'The heritage renovation was handled with great care and respect for the original architecture. Beautiful results!', TRUE),
('Emily Davis', 'emily.davis@email.com', 6, 5, 'Outstanding work on our industrial facility. The team was knowledgeable, efficient, and delivered quality results.', TRUE),
('Robert Wilson', 'r.wilson@email.com', 1, 5, 'From planning to completion, A&S Construction made the entire process smooth and stress-free. Excellent service!', TRUE);

-- Insert sample blog posts
INSERT INTO blog_posts (title, slug, content, excerpt, featured_image, author, is_published, published_at) VALUES
('Sustainable Construction Practices', 'sustainable-construction-practices', 
'<p>At A&S Construction, we are committed to sustainable building practices that benefit both our clients and the environment. Our approach includes:</p>
<ul>
<li>Use of eco-friendly materials</li>
<li>Energy-efficient design principles</li>
<li>Waste reduction strategies</li>
<li>Green building certifications</li>
</ul>
<p>We believe that sustainable construction is not just a trend, but a responsibility towards future generations.</p>',
'Learn about our commitment to sustainable construction practices and how we implement eco-friendly solutions in all our projects.',
'fas fa-leaf', 'A&S Construction Team', TRUE, '2024-01-15 10:00:00'),

('Modern Construction Technologies', 'modern-construction-technologies',
'<p>The construction industry is rapidly evolving with new technologies that improve efficiency, safety, and quality. At A&S Construction, we embrace these innovations:</p>
<ul>
<li>Building Information Modeling (BIM)</li>
<li>3D printing for construction</li>
<li>Drones for site surveying</li>
<li>Smart building systems</li>
</ul>
<p>These technologies allow us to deliver better results faster and more cost-effectively.</p>',
'Discover how modern technologies are revolutionizing the construction industry and how we use them in our projects.',
'fas fa-cogs', 'A&S Construction Team', TRUE, '2024-01-10 14:30:00'),

('Project Spotlight: Modern Residential Complex', 'project-spotlight-modern-residential-complex',
'<p>Our recently completed Modern Residential Complex represents the pinnacle of contemporary living. This 50-apartment development features:</p>
<ul>
<li>Luxury amenities including gym, pool, and rooftop garden</li>
<li>Smart home technology integration</li>
<li>Sustainable design with solar panels and rainwater harvesting</li>
<li>Premium finishes and modern appliances</li>
</ul>
<p>The project was completed on time and within budget, demonstrating our commitment to excellence.</p>',
'Take a closer look at our flagship residential project and the innovative features that make it special.',
'fas fa-building', 'A&S Construction Team', TRUE, '2024-01-05 09:15:00');

-- Insert sample newsletter subscribers
INSERT INTO newsletter_subscribers (email, name, is_active) VALUES
('subscriber1@email.com', 'Alice Johnson', TRUE),
('subscriber2@email.com', 'Bob Smith', TRUE),
('subscriber3@email.com', 'Carol Davis', TRUE),
('subscriber4@email.com', 'David Wilson', TRUE),
('subscriber5@email.com', 'Eva Brown', TRUE);

-- Insert sample project images
INSERT INTO project_images (project_id, image_url, alt_text, is_primary) VALUES
(1, 'fas fa-building', 'Modern Residential Complex - Main Building', TRUE),
(1, 'fas fa-home', 'Modern Residential Complex - Apartment Interior', FALSE),
(1, 'fas fa-tree', 'Modern Residential Complex - Landscaping', FALSE),
(2, 'fas fa-city', 'Commercial Office Building - Exterior View', TRUE),
(2, 'fas fa-building', 'Commercial Office Building - Lobby', FALSE),
(3, 'fas fa-monument', 'Heritage Renovation - Before and After', TRUE),
(4, 'fas fa-leaf', 'Eco-Friendly Housing - Solar Panels', TRUE),
(5, 'fas fa-store', 'Shopping Mall - Main Entrance', TRUE),
(6, 'fas fa-warehouse', 'Industrial Warehouse - Aerial View', TRUE);

-- Insert additional site settings
INSERT INTO site_settings (setting_key, setting_value, description) VALUES
('social_facebook', 'https://facebook.com/asconstruction', 'Facebook page URL'),
('social_twitter', 'https://twitter.com/asconstruction', 'Twitter profile URL'),
('social_linkedin', 'https://linkedin.com/company/asconstruction', 'LinkedIn company page URL'),
('social_instagram', 'https://instagram.com/asconstruction', 'Instagram profile URL'),
('google_analytics_id', 'GA-XXXXXXXXX', 'Google Analytics tracking ID'),
('google_maps_api_key', 'YOUR_GOOGLE_MAPS_API_KEY', 'Google Maps API key for contact page'),
('email_notifications_enabled', 'true', 'Enable email notifications for new contacts'),
('maintenance_mode', 'false', 'Enable maintenance mode'),
('max_file_upload_size', '10485760', 'Maximum file upload size in bytes (10MB)'),
('allowed_file_types', 'jpg,jpeg,png,gif,pdf,doc,docx', 'Allowed file types for uploads');

-- Insert sample contact submissions
INSERT INTO contacts (name, email, phone, service, message, status, created_at) VALUES
('Jennifer Martinez', 'j.martinez@email.com', '555-0101', 'Residential Construction', 'I am interested in building a custom home. Could you please provide more information about your residential construction services?', 'New', '2024-01-20 10:30:00'),
('Thomas Anderson', 't.anderson@email.com', '555-0102', 'Commercial Construction', 'We are planning to construct a new office building. Please send us a quote for commercial construction services.', 'Contacted', '2024-01-19 15:45:00'),
('Lisa Thompson', 'l.thompson@email.com', '555-0103', 'Renovation & Remodeling', 'Our house needs a complete renovation. We would like to schedule a consultation to discuss the project.', 'New', '2024-01-18 09:20:00'),
('Mark Rodriguez', 'm.rodriguez@email.com', '555-0104', 'Design & Planning', 'We need architectural design services for a mixed-use development project. Please contact us for more details.', 'Completed', '2024-01-17 14:15:00'),
('Amanda White', 'a.white@email.com', '555-0105', 'Residential Construction', 'Looking for a reliable construction company to build our dream home. Your portfolio looks impressive!', 'New', '2024-01-16 11:00:00');

-- Update some projects with more detailed information
UPDATE projects SET description = 'A contemporary residential development featuring 50 luxury apartments with modern amenities and sustainable design. Each unit includes smart home technology, premium finishes, and access to shared amenities including a fitness center, swimming pool, and rooftop garden.' WHERE id = 1;

UPDATE projects SET description = 'A 15-story commercial complex with state-of-the-art facilities, designed for maximum efficiency and employee comfort. Features include LEED certification, smart building systems, flexible office spaces, and premium amenities including a cafeteria, conference rooms, and parking for 200+ vehicles.' WHERE id = 2;

-- Create some additional indexes for better performance
CREATE INDEX idx_projects_status_created ON projects(status, created_at);
CREATE INDEX idx_contacts_service_status ON contacts(service, status);
CREATE INDEX idx_testimonials_approved_rating ON testimonials(is_approved, rating);
CREATE INDEX idx_blog_posts_published ON blog_posts(is_published, published_at);
