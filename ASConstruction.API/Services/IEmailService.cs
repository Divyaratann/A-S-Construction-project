using ASConstruction.API.Models;

namespace ASConstruction.API.Services
{
    public interface IEmailService
    {
        Task SendContactNotificationAsync(Contact contact);
    }
}
