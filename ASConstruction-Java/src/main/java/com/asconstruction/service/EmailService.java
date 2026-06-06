package com.asconstruction.service;

import com.asconstruction.model.Contact;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.mail.SimpleMailMessage;
import org.springframework.mail.javamail.JavaMailSender;
import org.springframework.stereotype.Service;

@Service
public class EmailService {
    
    @Autowired
    private JavaMailSender mailSender;
    
    @Value("${app.email.from:asconstructiondeveloper2020@gmail.com}")
    private String fromEmail;
    
    @Value("${app.email.to:asconstructiondeveloper2020@gmail.com}")
    private String toEmail;
    
    public void sendContactNotification(Contact contact) {
        try {
            SimpleMailMessage message = new SimpleMailMessage();
            message.setFrom(fromEmail);
            message.setTo(toEmail);
            message.setSubject("New Contact Form Submission - " + contact.getName());
            
            String body = String.format("""
                New contact form submission received:
                
                Name: %s
                Email: %s
                Phone: %s
                Service: %s
                Message: %s
                
                Submitted at: %s
                """, 
                contact.getName(),
                contact.getEmail(),
                contact.getPhone() != null ? contact.getPhone() : "Not provided",
                contact.getService(),
                contact.getMessage(),
                contact.getCreatedAt()
            );
            
            message.setText(body);
            mailSender.send(message);
        } catch (Exception e) {
            // Log error but don't throw exception to avoid breaking the main flow
            System.err.println("Failed to send email notification: " + e.getMessage());
        }
    }
}
