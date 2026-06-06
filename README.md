# A&S Construction & Developer Associates Website

A comprehensive website for A&S Construction & Developer Associates, featuring both frontend and backend components with multiple technology stack options.

## 🏗️ Project Overview

This project provides a complete website solution for a construction company with:
- Modern, responsive frontend design
- Multiple backend API options (Python Flask, C# .NET Core, Java Spring Boot)
- SQL database with comprehensive schema
- Contact form functionality
- Project showcase
- Service listings
- Mobile-optimized design

## 🎨 Design Features

### Color Scheme
- **Primary Blue**: #4285f4
- **Halftone Blue**: #57caff
- **Pastel Blue**: #c3ecf6
- **Off White**: #f0f0f0
- **Halftone Green**: #5cdb6d
- **Pastel Green**: #ccf6c5
- **Pastel Yellow**: #ffe7a5
- **Pastel Red**: #f8d8d8

### Key Features
- Responsive design for all devices
- Smooth scrolling navigation
- Interactive contact form
- Project gallery with filtering
- Service showcase
- Company statistics
- Mobile-first approach

## 🚀 Quick Start

### Frontend Only
1. Open `index.html` in your web browser
2. All styles and scripts are included

### With Backend (Choose one)

#### Python Flask Backend
```bash
# Install dependencies
pip install -r requirements.txt

# Run the application
python app.py
```

#### C# .NET Core Backend
```bash
# Navigate to the API directory
cd ASConstruction.API

# Restore packages
dotnet restore

# Run the application
dotnet run
```

#### Java Spring Boot Backend
```bash
# Navigate to the Java directory
cd ASConstruction-Java

# Build and run
mvn spring-boot:run
```

## 📁 Project Structure

```
A&S/
├── index.html              # Main website file
├── styles.css              # CSS styling
├── script.js               # JavaScript functionality
├── app.py                  # Python Flask backend
├── requirements.txt        # Python dependencies
├── ASConstruction.API/     # C# .NET Core backend
│   ├── Program.cs
│   ├── Models/
│   ├── Controllers/
│   ├── Services/
│   └── Data/
├── ASConstruction-Java/    # Java Spring Boot backend
│   ├── src/main/java/
│   ├── pom.xml
│   └── src/main/resources/
├── database/               # Database files
│   ├── schema.sql
│   ├── sample_data.sql
│   └── README.md
└── README.md              # This file
```

## 🛠️ Technology Stack

### Frontend
- **HTML5** - Semantic markup
- **CSS3** - Modern styling with CSS Grid and Flexbox
- **JavaScript (ES6+)** - Interactive functionality
- **Font Awesome** - Icons
- **Google Fonts** - Typography

### Backend Options
- **Python Flask** - Lightweight web framework
- **C# .NET Core** - Microsoft's cross-platform framework
- **Java Spring Boot** - Enterprise-grade framework

### Database
- **SQL** - Relational database with comprehensive schema
- **SQLite** - Default for development
- **MySQL/PostgreSQL** - Production options

## 📱 Responsive Design

The website is fully responsive and optimized for:
- Desktop computers (1200px+)
- Tablets (768px - 1199px)
- Mobile phones (320px - 767px)

## 🔧 Configuration

### Email Settings
Update email configuration in your chosen backend:

**Python Flask (app.py)**:
```python
EMAIL_ADDRESS = 'asconstructiondeveloper2020@gmail.com'
EMAIL_PASSWORD = 'your-app-password-here'
```

**C# .NET Core (appsettings.json)**:
```json
{
  "EmailSettings": {
    "EmailAddress": "asconstructiondeveloper2020@gmail.com",
    "EmailPassword": "your-app-password-here"
  }
}
```

**Java Spring Boot (application.properties)**:
```properties
spring.mail.username=asconstructiondeveloper2020@gmail.com
spring.mail.password=your-app-password-here
```

### Database Configuration
See `database/README.md` for detailed database setup instructions.

## 📊 Features

### Frontend Features
- ✅ Responsive navigation with mobile hamburger menu
- ✅ Hero section with call-to-action buttons
- ✅ About section with company statistics
- ✅ Services showcase with icons
- ✅ Project gallery with dynamic loading
- ✅ Contact form with validation
- ✅ Smooth scrolling and animations
- ✅ Mobile-optimized design

### Backend Features
- ✅ RESTful API endpoints
- ✅ Contact form processing
- ✅ Email notifications
- ✅ Project management
- ✅ Service management
- ✅ Database integration
- ✅ Error handling
- ✅ CORS support

### Database Features
- ✅ Complete schema with relationships
- ✅ Sample data for testing
- ✅ Views and stored procedures
- ✅ Indexes for performance
- ✅ Triggers for automation

## 🚀 Deployment

### Frontend Deployment
- Upload `index.html`, `styles.css`, and `script.js` to your web server
- Configure your backend API endpoints in `script.js`

### Backend Deployment

#### Python Flask
```bash
# Install dependencies
pip install -r requirements.txt

# Run with Gunicorn (production)
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

#### C# .NET Core
```bash
# Publish for production
dotnet publish -c Release

# Deploy to your server
```

#### Java Spring Boot
```bash
# Build JAR file
mvn clean package

# Run JAR file
java -jar target/asconstruction-api-0.0.1-SNAPSHOT.jar
```

## 📞 Contact Information

**Company**: A&S Construction & Developer Associates  
**Email**: asconstructiondeveloper2020@gmail.com  
**Phone**: 7089399627, 9999999999  

## 📄 License

This project is created for A&S Construction & Developer Associates. All rights reserved.

## 🤝 Contributing

This is a custom project for A&S Construction & Developer Associates. For modifications or updates, please contact the development team.

## 📝 Notes

- The website uses the specified color scheme throughout
- All backend options provide the same API endpoints
- Database schema is compatible across different SQL databases
- Email functionality requires proper SMTP configuration
- Mobile responsiveness is tested across different devices

## 🔍 Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)
- Mobile browsers (iOS Safari, Chrome Mobile)

---

**Built with ❤️ for A&S Construction & Developer Associates**
