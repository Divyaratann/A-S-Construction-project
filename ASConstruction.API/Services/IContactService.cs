using ASConstruction.API.Models;

namespace ASConstruction.API.Services
{
    public interface IContactService
    {
        Task<Contact> CreateContactAsync(Contact contact);
        Task<Contact?> GetContactByIdAsync(int id);
        Task<IEnumerable<Contact>> GetAllContactsAsync();
        Task<bool> UpdateContactStatusAsync(int id, string status);
        Task<object> GetContactStatsAsync();
    }
}
