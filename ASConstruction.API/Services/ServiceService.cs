using ASConstruction.API.Data;
using ASConstruction.API.Models;
using Microsoft.EntityFrameworkCore;

namespace ASConstruction.API.Services
{
    public class ServiceService : IServiceService
    {
        private readonly ConstructionDbContext _context;

        public ServiceService(ConstructionDbContext context)
        {
            _context = context;
        }

        public async Task<IEnumerable<Service>> GetAllServicesAsync()
        {
            return await _context.Services
                .OrderBy(s => s.Id)
                .ToListAsync();
        }

        public async Task<Service?> GetServiceByIdAsync(int id)
        {
            return await _context.Services.FindAsync(id);
        }

        public async Task<Service> CreateServiceAsync(Service service)
        {
            service.CreatedAt = DateTime.UtcNow;
            _context.Services.Add(service);
            await _context.SaveChangesAsync();
            return service;
        }

        public async Task<bool> UpdateServiceAsync(Service service)
        {
            var existingService = await _context.Services.FindAsync(service.Id);
            if (existingService == null)
            {
                return false;
            }

            existingService.Name = service.Name;
            existingService.Description = service.Description;
            existingService.Icon = service.Icon;

            await _context.SaveChangesAsync();
            return true;
        }

        public async Task<bool> DeleteServiceAsync(int id)
        {
            var service = await _context.Services.FindAsync(id);
            if (service == null)
            {
                return false;
            }

            _context.Services.Remove(service);
            await _context.SaveChangesAsync();
            return true;
        }
    }
}
