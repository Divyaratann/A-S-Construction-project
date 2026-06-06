# A&S Construction Database

This directory contains the database schema and sample data for the A&S Construction & Developer Associates website.

## Files

- `schema.sql` - Complete database schema with tables, indexes, views, and stored procedures
- `sample_data.sql` - Sample data to populate the database for testing and development
- `README.md` - This documentation file

## Database Structure

### Core Tables

1. **contacts** - Stores contact form submissions
2. **projects** - Stores project information and details
3. **services** - Stores service offerings
4. **users** - Admin user management (optional)

### Extended Tables

5. **project_images** - Multiple images per project
6. **testimonials** - Customer reviews and testimonials
7. **blog_posts** - Company news and updates
8. **newsletter_subscribers** - Newsletter subscription management
9. **site_settings** - Website configuration settings

### Views

- `project_summary` - Aggregated project information
- `contact_summary` - Daily contact statistics

### Stored Procedures

- `GetProjectStats()` - Returns project statistics
- `GetContactStats()` - Returns contact statistics

## Setup Instructions

### MySQL/MariaDB

1. Create a new database:
   ```sql
   CREATE DATABASE as_construction;
   USE as_construction;
   ```

2. Run the schema file:
   ```bash
   mysql -u username -p as_construction < schema.sql
   ```

3. (Optional) Load sample data:
   ```bash
   mysql -u username -p as_construction < sample_data.sql
   ```

### PostgreSQL

1. Create a new database:
   ```sql
   CREATE DATABASE as_construction;
   ```

2. Run the schema file (may need minor adjustments for PostgreSQL syntax):
   ```bash
   psql -U username -d as_construction -f schema.sql
   ```

3. (Optional) Load sample data:
   ```bash
   psql -U username -d as_construction -f sample_data.sql
   ```

### SQLite

1. Create the database:
   ```bash
   sqlite3 construction.db < schema.sql
   ```

2. (Optional) Load sample data:
   ```bash
   sqlite3 construction.db < sample_data.sql
   ```

## Configuration

Update your application configuration files with the appropriate database connection details:

### Python Flask (app.py)
```python
app.config['DATABASE'] = 'construction.db'  # For SQLite
# Or for MySQL/PostgreSQL:
# app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://user:pass@localhost/as_construction'
```

### C# .NET Core (appsettings.json)
```json
{
  "ConnectionStrings": {
    "DefaultConnection": "Data Source=construction.db"
  }
}
```

### Java Spring Boot (application.properties)
```properties
spring.datasource.url=jdbc:mysql://localhost:3306/as_construction
spring.datasource.username=your_username
spring.datasource.password=your_password
```

## Default Data

The database includes default data for:

- **Services**: 4 core services (Residential, Commercial, Renovation, Design)
- **Projects**: 6 sample projects with different statuses
- **Site Settings**: Basic company information and configuration
- **Sample Contacts**: 5 sample contact form submissions
- **Testimonials**: 5 customer reviews
- **Blog Posts**: 3 sample blog posts
- **Newsletter Subscribers**: 5 sample subscribers

## Security Considerations

1. **Change default passwords** for any admin users
2. **Update email credentials** in site settings
3. **Configure proper database permissions**
4. **Enable SSL/TLS** for database connections in production
5. **Regular backups** of the database
6. **Input validation** on all user inputs

## Maintenance

### Regular Tasks

1. **Backup database** regularly
2. **Monitor performance** and optimize queries
3. **Update indexes** as needed
4. **Clean up old data** (contacts, logs, etc.)
5. **Review and update** site settings

### Performance Optimization

- Indexes are created on frequently queried columns
- Views provide optimized data access
- Stored procedures reduce query complexity
- Consider partitioning for large tables

## Support

For database-related issues or questions, please refer to the main project documentation or contact the development team.
