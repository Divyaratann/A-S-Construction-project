using ASConstruction.API.Models;
using System.Net;
using System.Net.Mail;

namespace ASConstruction.API.Services
{
    public class EmailService : IEmailService
    {
        private readonly IConfiguration _configuration;
        private readonly ILogger<EmailService> _logger;

        public EmailService(IConfiguration configuration, ILogger<EmailService> logger)
        {
            _configuration = configuration;
            _logger = logger;
        }

        public async Task SendContactNotificationAsync(Contact contact)
        {
            try
            {
                var smtpServer = _configuration["EmailSettings:SmtpServer"] ?? "smtp.gmail.com";
                var smtpPort = int.Parse(_configuration["EmailSettings:SmtpPort"] ?? "587");
                var emailAddress = _configuration["EmailSettings:EmailAddress"] ?? "asconstructiondeveloper2020@gmail.com";
                var emailPassword = _configuration["EmailSettings:EmailPassword"] ?? "";

                using var client = new SmtpClient(smtpServer, smtpPort);
                client.EnableSsl = true;
                client.Credentials = new NetworkCredential(emailAddress, emailPassword);

                var message = new MailMessage();
                message.From = new MailAddress(emailAddress);
                message.To.Add(emailAddress);
                message.Subject = $"New Contact Form Submission - {contact.Name}";
                message.Body = $@"
New contact form submission received:

Name: {contact.Name}
Email: {contact.Email}
Phone: {contact.Phone ?? "Not provided"}
Service: {contact.Service}
Message: {contact.Message}

Submitted at: {contact.CreatedAt:yyyy-MM-dd HH:mm:ss}
                ";

                await client.SendMailAsync(message);
                _logger.LogInformation("Email notification sent for contact: {ContactName}", contact.Name);
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Failed to send email notification for contact: {ContactName}", contact.Name);
                // Don't throw exception to avoid breaking the main flow
            }
        }
    }
}
