-- A&S Construction & Developer Associates Database Schema
-- This file contains the complete database schema for the construction website

-- Create database (uncomment if needed)
-- CREATE DATABASE as_construction;
-- USE as_construction;

-- Contacts table for storing contact form submissions
CREATE TABLE IF NOT EXISTS contacts (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL,
    phone VARCHAR(20),
    service VARCHAR(50) NOT NULL,
    message TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    status VARCHAR(20) DEFAULT 'New',
    INDEX idx_email (email),
    INDEX idx_created_at (created_at),
    INDEX idx_status (status)
);

-- Projects table for storing project information
CREATE TABLE IF NOT EXISTS projects (
    id INT PRIMARY KEY AUTO_INCREMENT,
    title VARCHAR(200) NOT NULL,
    description TEXT NOT NULL,
    image_url VARCHAR(500),
    tags VARCHAR(200),
    status VARCHAR(50) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_status (status),
    INDEX idx_created_at (created_at)
);

-- Services table for storing service information
CREATE TABLE IF NOT EXISTS services (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    description TEXT NOT NULL,
    icon VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_name (name)
);

-- Users table for admin access (optional)
CREATE TABLE IF NOT EXISTS users (
    id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role VARCHAR(20) DEFAULT 'admin',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_username (username),
    INDEX idx_email (email)
);

-- Project images table for storing multiple images per project
CREATE TABLE IF NOT EXISTS project_images (
    id INT PRIMARY KEY AUTO_INCREMENT,
    project_id INT NOT NULL,
    image_url VARCHAR(500) NOT NULL,
    alt_text VARCHAR(200),
    is_primary BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE,
    INDEX idx_project_id (project_id)
);

-- Testimonials table for customer reviews
CREATE TABLE IF NOT EXISTS testimonials (
    id INT PRIMARY KEY AUTO_INCREMENT,
    customer_name VARCHAR(100) NOT NULL,
    customer_email VARCHAR(100),
    project_id INT,
    rating INT CHECK (rating >= 1 AND rating <= 5),
    testimonial TEXT NOT NULL,
    is_approved BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE SET NULL,
    INDEX idx_approved (is_approved),
    INDEX idx_rating (rating)
);

-- Blog posts table for company news and updates
CREATE TABLE IF NOT EXISTS blog_posts (
    id INT PRIMARY KEY AUTO_INCREMENT,
    title VARCHAR(200) NOT NULL,
    slug VARCHAR(200) UNIQUE NOT NULL,
    content TEXT NOT NULL,
    excerpt TEXT,
    featured_image VARCHAR(500),
    author VARCHAR(100) NOT NULL,
    is_published BOOLEAN DEFAULT FALSE,
    published_at TIMESTAMP NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_slug (slug),
    INDEX idx_published (is_published),
    INDEX idx_published_at (published_at)
);

-- Newsletter subscribers table
CREATE TABLE IF NOT EXISTS newsletter_subscribers (
    id INT PRIMARY KEY AUTO_INCREMENT,
    email VARCHAR(100) UNIQUE NOT NULL,
    name VARCHAR(100),
    is_active BOOLEAN DEFAULT TRUE,
    subscribed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    unsubscribed_at TIMESTAMP NULL,
    INDEX idx_email (email),
    INDEX idx_active (is_active)
);

-- Site settings table for configuration
CREATE TABLE IF NOT EXISTS site_settings (
    id INT PRIMARY KEY AUTO_INCREMENT,
    setting_key VARCHAR(100) UNIQUE NOT NULL,
    setting_value TEXT,
    description TEXT,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_setting_key (setting_key)
);

-- Insert default services
INSERT INTO services (name, description, icon) VALUES
('Residential Construction', 'Custom homes, renovations, and residential developments with attention to detail and quality craftsmanship.', 'fas fa-home'),
('Commercial Construction', 'Office buildings, retail spaces, and commercial complexes designed for functionality and efficiency.', 'fas fa-building'),
('Renovation & Remodeling', 'Transform existing spaces with our expert renovation services and modern design solutions.', 'fas fa-tools'),
('Design & Planning', 'Comprehensive architectural design and project planning services for all construction needs.', 'fas fa-drafting-compass');

-- Insert sample projects
INSERT INTO projects (title, description, image_url, tags, status) VALUES
('Modern Residential Complex', 'A contemporary residential development featuring 50 luxury apartments with modern amenities and sustainable design.', 'fas fa-building', 'Residential,Luxury,Modern', 'Completed'),
('Commercial Office Building', 'A 15-story commercial complex with state-of-the-art facilities, designed for maximum efficiency and employee comfort.', 'fas fa-city', 'Commercial,Office,High-rise', 'In Progress'),
('Heritage Renovation Project', 'Restoration and modernization of a historic building while preserving its architectural heritage and cultural significance.', 'fas fa-monument', 'Renovation,Heritage,Restoration', 'Completed'),
('Eco-Friendly Housing', 'Sustainable residential project featuring green building technologies, solar panels, and rainwater harvesting systems.', 'fas fa-leaf', 'Eco-friendly,Sustainable,Green', 'Planning'),
('Shopping Mall Development', 'A modern shopping complex with retail spaces, entertainment zones, and parking facilities for 500+ vehicles.', 'fas fa-store', 'Commercial,Retail,Entertainment', 'In Progress'),
('Industrial Warehouse', 'Large-scale industrial facility designed for manufacturing and storage with advanced logistics infrastructure.', 'fas fa-warehouse', 'Industrial,Manufacturing,Logistics', 'Completed');

-- Insert default site settings
INSERT INTO site_settings (setting_key, setting_value, description) VALUES
('company_name', 'A&S Construction & Developer Associates', 'Company name'),
('company_email', 'asconstructiondeveloper2020@gmail.com', 'Primary company email'),
('company_phone_1', '7089399627', 'Primary phone number'),
('company_phone_2', '9999999999', 'Secondary phone number'),
('company_address', 'Your City, State', 'Company address'),
('site_title', 'A&S Construction & Developer Associates', 'Website title'),
('site_description', 'Building Dreams, Creating Excellence', 'Website description'),
('contact_form_enabled', 'true', 'Enable contact form'),
('newsletter_enabled', 'true', 'Enable newsletter subscription');

-- Create views for easier data access
CREATE VIEW project_summary AS
SELECT 
    p.id,
    p.title,
    p.description,
    p.status,
    p.created_at,
    COUNT(pi.id) as image_count,
    COUNT(t.id) as testimonial_count
FROM projects p
LEFT JOIN project_images pi ON p.id = pi.project_id
LEFT JOIN testimonials t ON p.id = t.project_id AND t.is_approved = TRUE
GROUP BY p.id, p.title, p.description, p.status, p.created_at;

CREATE VIEW contact_summary AS
SELECT 
    DATE(created_at) as date,
    COUNT(*) as total_contacts,
    COUNT(CASE WHEN status = 'New' THEN 1 END) as new_contacts,
    COUNT(CASE WHEN status = 'Contacted' THEN 1 END) as contacted,
    COUNT(CASE WHEN status = 'Completed' THEN 1 END) as completed
FROM contacts
GROUP BY DATE(created_at)
ORDER BY date DESC;

-- Create stored procedures for common operations
DELIMITER //

CREATE PROCEDURE GetProjectStats()
BEGIN
    SELECT 
        COUNT(*) as total_projects,
        COUNT(CASE WHEN status = 'Completed' THEN 1 END) as completed_projects,
        COUNT(CASE WHEN status = 'In Progress' THEN 1 END) as in_progress_projects,
        COUNT(CASE WHEN status = 'Planning' THEN 1 END) as planning_projects
    FROM projects;
END //

CREATE PROCEDURE GetContactStats()
BEGIN
    SELECT 
        COUNT(*) as total_contacts,
        COUNT(CASE WHEN status = 'New' THEN 1 END) as new_contacts,
        COUNT(CASE WHEN status = 'Contacted' THEN 1 END) as contacted,
        COUNT(CASE WHEN status = 'Completed' THEN 1 END) as completed
    FROM contacts;
END //

DELIMITER ;

-- Create triggers for automatic updates
DELIMITER //

CREATE TRIGGER update_project_updated_at
    BEFORE UPDATE ON projects
    FOR EACH ROW
BEGIN
    SET NEW.updated_at = CURRENT_TIMESTAMP;
END //

CREATE TRIGGER update_contact_updated_at
    BEFORE UPDATE ON contacts
    FOR EACH ROW
BEGIN
    SET NEW.updated_at = CURRENT_TIMESTAMP;
END //

DELIMITER ;
