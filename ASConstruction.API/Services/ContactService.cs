using ASConstruction.API.Data;
using ASConstruction.API.Models;
using Microsoft.EntityFrameworkCore;

namespace ASConstruction.API.Services
{
    public class ContactService : IContactService
    {
        private readonly ConstructionDbContext _context;

        public ContactService(ConstructionDbContext context)
        {
            _context = context;
        }

        public async Task<Contact> CreateContactAsync(Contact contact)
        {
            contact.CreatedAt = DateTime.UtcNow;
            _context.Contacts.Add(contact);
            await _context.SaveChangesAsync();
            return contact;
        }

        public async Task<Contact?> GetContactByIdAsync(int id)
        {
            return await _context.Contacts.FindAsync(id);
        }

        public async Task<IEnumerable<Contact>> GetAllContactsAsync()
        {
            return await _context.Contacts
                .OrderByDescending(c => c.CreatedAt)
                .ToListAsync();
        }

        public async Task<bool> UpdateContactStatusAsync(int id, string status)
        {
            var contact = await _context.Contacts.FindAsync(id);
            if (contact == null)
            {
                return false;
            }

            contact.Status = status;
            contact.UpdatedAt = DateTime.UtcNow;
            await _context.SaveChangesAsync();
            return true;
        }

        public async Task<object> GetContactStatsAsync()
        {
            var totalContacts = await _context.Contacts.CountAsync();
            
            var contactsByService = await _context.Contacts
                .GroupBy(c => c.Service)
                .Select(g => new { Service = g.Key, Count = g.Count() })
                .ToListAsync();

            var contactsByStatus = await _context.Contacts
                .GroupBy(c => c.Status)
                .Select(g => new { Status = g.Key, Count = g.Count() })
                .ToListAsync();

            return new
            {
                TotalContacts = totalContacts,
                ContactsByService = contactsByService,
                ContactsByStatus = contactsByStatus
            };
        }
    }
}
